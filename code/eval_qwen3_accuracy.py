#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Evaluate exact-match accuracy on /data/data_train_nothink/test.jsonl (Qwen messages format).

Each line:
  {"messages":[{"role":"user","content":...},{"role":"assistant","content":"<think>...</think>\\n\\n<target>"}]}

We run transformers generation and compute EM accuracy after normalization.
"""
from __future__ import annotations
from stl_canonical_eval import stl_equivalent
import argparse
import json
import os
import re
from dataclasses import dataclass
from typing import Any, Dict, Iterable, List, Optional, Tuple


_RE_MULTI_SPACE = re.compile(r"\s+")
_RE_THINK_BLOCK = re.compile(r"<think>[\s\S]*?</think>\s*", flags=re.IGNORECASE)


def iter_jsonl(path: str) -> Iterable[Dict[str, Any]]:
    with open(path, "r", encoding="utf-8") as f:
        for line_no, line in enumerate(f, start=1):
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
            except json.JSONDecodeError as e:
                raise ValueError(f"Invalid JSON at {path}:{line_no}: {e}") from e
            if not isinstance(obj, dict):
                raise ValueError(f"Expected JSON object at {path}:{line_no}, got {type(obj)}")
            yield obj


def extract_user_and_label(messages: List[Dict[str, Any]]) -> Tuple[str, str]:
    user = None
    assistant = None
    for m in messages:
        if m.get("role") == "user" and user is None:
            user = m.get("content", "")
        if m.get("role") == "assistant" and assistant is None:
            assistant = m.get("content", "")
    if user is None or assistant is None:
        raise ValueError("messages must contain at least one user and one assistant message")
    return str(user), str(assistant)


def strip_think(text: str) -> str:
    # remove <think>...</think> if present
    t = _RE_THINK_BLOCK.sub("", text)
    return t.strip()


def normalize_stl(text: str) -> str:
    """
    Normalization for EM comparison.
    Keep parentheses/brackets, but normalize whitespace and some trivial artifacts.
    """
    t = strip_think(text)
    t = t.replace("\u200b", "")  # zero-width
    t = t.strip()

    # collapse whitespace
    t = _RE_MULTI_SPACE.sub(" ", t)

    # normalize spaces around punctuation/brackets commonly produced by LLMs
    t = re.sub(r"\s+([,.:;!?])", r"\1", t)
    t = re.sub(r"\(\s+", "(", t)
    t = re.sub(r"\s+\)", ")", t)
    t = re.sub(r"\[\s+", "[", t)
    t = re.sub(r"\s+\]", "]", t)
    t = re.sub(r"\s*,\s*", ",", t)  # inside [a,b]

    return t


@dataclass
class GenCfg:
    max_new_tokens: int = 256
    temperature: float = 0.0
    top_p: float = 1.0
    num_beams: int = 1
    length_penalty: float = 1.0
    early_stopping: bool = True


def build_prompts(
    tokenizer,
    user_texts: List[str],
    enable_thinking: bool,
) -> List[str]:
    prompts: List[str] = []
    for ut in user_texts:
        messages = [{"role": "user", "content": ut}]
        if hasattr(tokenizer, "apply_chat_template") and tokenizer.chat_template:
            # Qwen3 chat_template supports enable_thinking (default True). We keep it configurable.
            try:
                prompt = tokenizer.apply_chat_template(
                    messages,
                    tokenize=False,
                    add_generation_prompt=True,
                    enable_thinking=enable_thinking,
                )
            except TypeError:
                # Older templates/tokenizers may not support enable_thinking.
                prompt = tokenizer.apply_chat_template(
                    messages,
                    tokenize=False,
                    add_generation_prompt=True,
                )
        else:
            # fallback: plain prompt (not ideal, but avoids crashing)
            prompt = ut.rstrip() + "\n"
        prompts.append(prompt)
    return prompts


def generate_batch(
    model,
    tokenizer,
    prompts: List[str],
    gen_cfg: GenCfg,
    device,
    enable_thinking: bool,
) -> List[str]:
    import torch

    # For decoder-only models, left padding is recommended for correct generation.
    # Some environments will warn on right-padding; we fix it proactively.
    tokenizer.padding_side = "left"
    if tokenizer.pad_token_id is None and tokenizer.eos_token_id is not None:
        tokenizer.pad_token_id = tokenizer.eos_token_id

    model_inputs = tokenizer(prompts, return_tensors="pt", padding=True, truncation=True)
    model_inputs = model_inputs.to(device)
    input_len = int(model_inputs["input_ids"].shape[1])

    do_sample = gen_cfg.temperature is not None and gen_cfg.temperature > 1e-6 and gen_cfg.num_beams == 1
    gen_kwargs = dict(
        max_new_tokens=gen_cfg.max_new_tokens,
        do_sample=do_sample,
        temperature=gen_cfg.temperature if do_sample else None,
        top_p=gen_cfg.top_p if do_sample else None,
        num_beams=max(1, int(gen_cfg.num_beams)),
        length_penalty=gen_cfg.length_penalty,
        early_stopping=gen_cfg.early_stopping if gen_cfg.num_beams > 1 else None,
        eos_token_id=tokenizer.eos_token_id,
        pad_token_id=tokenizer.eos_token_id if tokenizer.pad_token_id is None else tokenizer.pad_token_id,
    )
    # remove None values
    gen_kwargs = {k: v for k, v in gen_kwargs.items() if v is not None}

    with torch.no_grad():
        out = model.generate(**model_inputs, **gen_kwargs)

    # Extract only the generated continuation.
    gen_ids = out[:, input_len:]

    # If enable_thinking is on, Qwen-style outputs may contain a <think>...</think> segment.
    # Following Qwen's reference, split by </think> token ids if possible.
    end_think_ids: List[int] = []
    try:
        end_think_ids = tokenizer.encode("</think>", add_special_tokens=False)
    except Exception:
        end_think_ids = []

    results: List[str] = []
    for seq in gen_ids:
        ids = seq.tolist()
        content_ids = ids
        if enable_thinking and end_think_ids:
            # find the last occurrence of end_think_ids
            last = -1
            for i in range(0, len(ids) - len(end_think_ids) + 1):
                if ids[i:i + len(end_think_ids)] == end_think_ids:
                    last = i + len(end_think_ids)
            if last != -1:
                content_ids = ids[last:]
        text = tokenizer.decode(content_ids, skip_special_tokens=True).strip("\n").strip()
        results.append(text)
    return results


def load_tokenizer_compat(model_name_or_path: str, fix_mistral_regex: bool):
    """Load tokenizer with optional mistral regex fix (compatible across transformers versions)."""
    from transformers import AutoTokenizer

    kwargs = {"trust_remote_code": True}
    if fix_mistral_regex:
        # Newer tokenizers accept this flag; older ones will raise TypeError.
        kwargs["fix_mistral_regex"] = True
    try:
        tok = AutoTokenizer.from_pretrained(model_name_or_path, **kwargs)
    except TypeError:
        kwargs.pop("fix_mistral_regex", None)
        tok = AutoTokenizer.from_pretrained(model_name_or_path, **kwargs)

    # Fix right-padding warning for decoder-only models.
    tok.padding_side = "left"
    if tok.pad_token_id is None and tok.eos_token_id is not None:
        tok.pad_token_id = tok.eos_token_id
    return tok


def load_model_compat(model_name_or_path: str, *, dtype, device_map, trust_remote_code: bool):
    """
    transformers is migrating from torch_dtype=... to dtype=...
    Use dtype=... when supported, and fall back to torch_dtype=... for older versions.
    """
    from transformers import AutoModelForCausalLM

    kwargs = {
        "device_map": device_map,
        "trust_remote_code": trust_remote_code,
    }
    # dtype can be "auto" or torch.dtype
    try:
        return AutoModelForCausalLM.from_pretrained(model_name_or_path, dtype=dtype, **kwargs)
    except TypeError:
        return AutoModelForCausalLM.from_pretrained(model_name_or_path, torch_dtype=dtype, **kwargs)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True, help="Model path or HF repo id")
    ap.add_argument(
        "--test_jsonl",
        default="/mnt/pfs/jh/Users/wangshenyang/working_paper/data/data_train_nothink/test.jsonl",
        help="Path to test.jsonl in messages format",
    )
    ap.add_argument("--batch_size", type=int, default=4)
    ap.add_argument("--max_new_tokens", type=int, default=256)
    ap.add_argument("--temperature", type=float, default=0.0)
    ap.add_argument("--top_p", type=float, default=1.0)
    ap.add_argument("--num_beams", type=int, default=1, help="Beam size. >1 enables beam search.")
    ap.add_argument("--length_penalty", type=float, default=1.0, help="Length penalty used in beam search.")
    ap.add_argument(
        "--early_stopping",
        action="store_true",
        help="Enable early stopping for beam search (effective when num_beams>1).",
    )
    ap.add_argument(
        "--no_early_stopping",
        action="store_true",
        help="Disable early stopping for beam search (effective when num_beams>1).",
    )
    ap.add_argument("--limit", type=int, default=0, help="If >0, only evaluate first N examples")
    ap.add_argument("--device", default="cuda", help="cuda/cpu; when using device_map=auto, keep as cuda")
    ap.add_argument("--dtype", default="auto", help="auto|bf16|fp16|fp32")
    ap.add_argument("--save_predictions", default="", help="Optional path to write predictions jsonl")
    ap.add_argument(
        "--save_mismatches",
        default="",
        help="Optional path to write ONLY incorrect samples as jsonl (for analysis).",
    )
    ap.add_argument("--print_samples", type=int, default=5, help="How many mismatches to print")
    ap.add_argument(
        "--enable_thinking",
        action="store_true",
        help="Pass enable_thinking=True to Qwen3 chat_template and parse output by </think> token ids.",
    )
    ap.add_argument(
        "--fix_mistral_regex",
        action="store_true",
        help="If tokenizer warns about mistral regex, set this flag to load tokenizer with fix_mistral_regex=True.",
    )
    args = ap.parse_args()
    if args.num_beams < 1:
        raise ValueError("--num_beams must be >= 1")
    if args.early_stopping and args.no_early_stopping:
        raise ValueError("Cannot set both --early_stopping and --no_early_stopping")
    beam_early_stopping = True
    if args.no_early_stopping:
        beam_early_stopping = False
    elif args.early_stopping:
        beam_early_stopping = True

    import torch
    from transformers import AutoModelForCausalLM

    dtype_map = {
        "auto": "auto",
        "bf16": torch.bfloat16,
        "fp16": torch.float16,
        "fp32": torch.float32,
    }
    if args.dtype not in dtype_map:
        raise ValueError(f"Unsupported --dtype: {args.dtype}, choose from {list(dtype_map.keys())}")

    tokenizer = load_tokenizer_compat(args.model, fix_mistral_regex=args.fix_mistral_regex)
    # Prefer device_map=auto when cuda is available; otherwise fall back to cpu
    use_cuda = args.device.startswith("cuda") and torch.cuda.is_available()
    if use_cuda:
        model = load_model_compat(
            args.model,
            dtype=dtype_map[args.dtype],
            device_map="auto",
            trust_remote_code=True,
        )
    else:
        model = load_model_compat(
            args.model,
            dtype=dtype_map[args.dtype] if dtype_map[args.dtype] != "auto" else None,
            device_map=None,
            trust_remote_code=True,
        )
        model.to("cpu")

    model.eval()
    device = getattr(model, "device", None) or ("cuda" if use_cuda else "cpu")

    rows = []
    for i, obj in enumerate(iter_jsonl(args.test_jsonl)):
        if args.limit and i >= args.limit:
            break
        msgs = obj.get("messages", None)
        if not isinstance(msgs, list):
            raise ValueError("Each record must have a list field: messages")
        user_text, label_text = extract_user_and_label(msgs)
        rows.append((user_text, label_text))

    gen_cfg = GenCfg(
        max_new_tokens=args.max_new_tokens,
        temperature=args.temperature,
        top_p=args.top_p,
        num_beams=args.num_beams,
        length_penalty=args.length_penalty,
        early_stopping=beam_early_stopping,
    )

    total = 0
    correct = 0
    mismatches: List[Dict[str, str]] = []
    pred_rows = []
    mismatch_rows = []

    for start in range(0, len(rows), args.batch_size):
        batch = rows[start : start + args.batch_size]
        user_texts = [x[0] for x in batch]
        labels = [x[1] for x in batch]

        prompts = build_prompts(tokenizer, user_texts, enable_thinking=args.enable_thinking)
        preds = generate_batch(
            model,
            tokenizer,
            prompts,
            gen_cfg,
            device=device,
            enable_thinking=args.enable_thinking,
        )

        for ut, label, pred in zip(user_texts, labels, preds):
            total += 1
            label_n = normalize_stl(label)
            pred_n = normalize_stl(pred)
            is_ok = stl_equivalent(label_n, pred_n)
            if is_ok:
                correct += 1
            else:
                if len(mismatches) < args.print_samples:
                    mismatches.append(
                        {
                            "user": ut,
                            "label": label_n,
                            "pred": pred_n,
                            "raw_pred": pred,
                        }
                    )
                if args.save_mismatches:
                    mismatch_rows.append(
                        {
                            "user": ut,
                            "label": label,
                            "pred": pred,
                            "label_norm": label_n,
                            "pred_norm": pred_n,
                        }
                    )
            if args.save_predictions:
                pred_rows.append(
                    {
                        "user": ut,
                        "label": label,
                        "pred": pred,
                        "label_norm": label_n,
                        "pred_norm": pred_n,
                        "correct": is_ok,
                    }
                )

    acc = correct / total if total else 0.0
    print(f"Total: {total}")
    print(f"Correct (EM): {correct}")
    print(f"Accuracy (EM): {acc:.6f}")

    if mismatches:
        print("\n--- Sample mismatches (normalized) ---")
        for j, m in enumerate(mismatches, start=1):
            print(f"\n[{j}] user: {m['user']}")
            print(f"label: {m['label']}")
            print(f"pred : {m['pred']}")

    if args.save_predictions:
        os.makedirs(os.path.dirname(args.save_predictions), exist_ok=True)
        with open(args.save_predictions, "w", encoding="utf-8") as f:
            for r in pred_rows:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
        print(f"\nSaved predictions to: {args.save_predictions}")

    if args.save_mismatches:
        os.makedirs(os.path.dirname(args.save_mismatches), exist_ok=True)
        with open(args.save_mismatches, "w", encoding="utf-8") as f:
            for r in mismatch_rows:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
        print(f"Saved mismatches to: {args.save_mismatches}")


if __name__ == "__main__":
    main()

