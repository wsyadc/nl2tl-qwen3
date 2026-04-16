# nl2tl-qwen3

This repository contains the code, data, and experiment outputs for a Qwen3-based natural language to temporal logic (NL2TL) project, with a focus on semantic evaluation for STL-style formulas.

The current release corresponds to the experimental assets used in the fourth part of the paper, including:

- supervised fine-tuning scripts for Qwen3 models
- training and test data in JSONL format
- canonicalized evaluation utilities for STL formula comparison
- saved prediction files, mismatch analyses, and result reports

## Repository Structure

```text
.
|-- code/
|   |-- train.sh
|   |-- eval.sh
|   |-- eval_qwen3_accuracy.py
|   `-- stl_canonical_eval.py
|-- data/
|   `-- data_train_nothink/
|       |-- train.jsonl
|       |-- test.jsonl
|       |-- DPO_335.jsonl
|       `-- data_clean_0222/
`-- result/
```

## Project Overview

This project studies the generation of temporal logic formulas from natural language instructions using Qwen3-based models. In addition to standard exact-match evaluation, the repository includes a canonical evaluation pipeline for reducing false mismatches caused by formatting variation, operator ordering, or equivalent STL expressions.

The main workflow is:

1. prepare the NL2TL training and test data
2. fine-tune a Qwen3 model on the training set
3. run generation on the evaluation set
4. compare predictions against references with normalization and canonical equivalence checking
5. inspect mismatch cases and result reports

## Code

- [code/train.sh](./code/train.sh): example supervised fine-tuning script based on `swift sft`
- [code/eval.sh](./code/eval.sh): example evaluation command for saved checkpoints
- [code/eval_qwen3_accuracy.py](./code/eval_qwen3_accuracy.py): loads a causal LM, generates predictions, and computes accuracy with normalization and canonical equivalence checking
- [code/stl_canonical_eval.py](./code/stl_canonical_eval.py): tokenizer, parser, canonicalizer, and equivalence utilities for STL-like formulas

## Data

The main dataset lives under `data/data_train_nothink/` and includes:

- `train.jsonl`: supervised training set
- `test.jsonl`: evaluation set
- `DPO_335.jsonl`: additional preference-style or auxiliary training data
- `data_clean_0222/`: cleaned subsets and data-cleaning records

The data format is JSONL. Based on the evaluation script, samples follow a chat-style structure with `messages`, where the user message contains the natural language input and the assistant message contains the target temporal logic formula.

## Results

The `result/` directory stores generated predictions, canonicalized outputs, mismatch files, and analysis reports for multiple Qwen3 settings, including examples such as:

- direct generation results
- canonical evaluation results
- mismatch reports
- training-set mismatch analyses
- outputs from different model sizes such as Qwen3-0.6B, Qwen3-1.7B, Qwen3-4B, and Qwen3-8B

## Usage Notes

The provided shell scripts contain the original absolute paths from the research environment. Before running them in a new environment, update the following items:

- model paths
- dataset paths
- output directories
- available CUDA devices
- training or evaluation framework dependencies

You will likely need a Python environment with `transformers`, PyTorch, and the training stack used by `swift sft`.

## Reproducibility

If you use this repository for reproduction or comparison, it is recommended to:

- keep the original data split unchanged
- distinguish exact-match evaluation from canonical semantic evaluation
- report both raw mismatches and canonicalized mismatches when possible

## License and Release Notes

Before making the repository fully public, please verify:

- the dataset can be redistributed
- model checkpoints or derived outputs are allowed to be shared
- any private paths, usernames, or infrastructure-specific information have been removed

If needed, you can also add a `LICENSE`, a short citation section, and a minimal environment setup guide for public release.
