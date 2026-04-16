#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
STL/LTL-ish formula parsing + canonicalization for robust equivalence checking.

Motivation:
- Existing canonical eval (0128/stl_canonical_eval.py) only supports a tiny subset:
  - binary ops must be parenthesized
  - no timed operators like "finally [a,b]"
  - no precedence (so "prop_1 until prop_2" fails to parse)
So many "mismatches" are spurious.

We implement:
- tokenizer supporting: (), [a,b], prop_i, infinite, ints
- precedence parser (recursive descent):
  negation/globally/finally (unary, optional interval) > until > and > or > imply > equal
  (Note: "equal" precedence can be adjusted; here it's lowest so "a equal b imply c" parses as
   (a equal (b imply c)) which is probably not used in your dataset. Use parentheses if needed.)
- canonicalization:
  - normalize commutative ops: and/or/equal (sort operands)
  - normalize associative ops: and/or (flatten nested chains)
  - strip redundant parentheses is naturally handled by AST printing
  - normalize interval tokens: [a,b] with ints or "infinite"

Equivalence:
- structural equality after canonicalization
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Iterable, List, Optional, Sequence, Tuple, Union


Interval = Tuple[int, Optional[int]]  # (a, b) where b=None means infinite


@dataclass(frozen=True)
class Node:
    op: str
    args: Tuple[object, ...]

    def __str__(self) -> str:
        if self.op == "prop":
            return str(self.args[0])

        if self.op == "negation":
            return f"negation {self.args[0]}"

        if self.op in {"globally", "finally"}:
            return f"{self.op} {self.args[0]}"

        if self.op in {"globally_t", "finally_t"}:
            a, b, child = self.args
            b_txt = "infinite" if b is None else str(b)
            return f"{self.op[:-2]} [{a},{b_txt}] {child}"

        if self.op in {"and", "or"}:
            # n-ary pretty print for readability
            parts = [str(x) for x in self.args]
            return "(" + f" {self.op} ".join(parts) + ")"

        if self.op in {"equal", "imply", "until"}:
            return f"({self.args[0]} {self.op} {self.args[1]})"

        if self.op == "until_t":
            left, a, b, right = self.args
            b_txt = "infinite" if b is None else str(b)
            return f"({left} until [{a},{b_txt}] {right})"

        raise ValueError(f"Unknown op: {self.op}")


# -----------------------------
# Tokenizer
# -----------------------------

_TOKEN_REGEX = re.compile(
    r"\[.*?\]"  # [a,b]
    r"|"
    r"\("  # (
    r"|\)"  # )
    r"|negation|globally|finally|until|and|or|equal|imply"
    r"|prop_\d+"
    r"|infinite"
    r"|\d+"
    r"|\S+"
)


def tokenize(s: str) -> List[str]:
    return _TOKEN_REGEX.findall(s)


def _parse_interval(tok: str) -> Interval:
    # tok like "[16,64]" or "[489,infinite]"
    if not (tok.startswith("[") and tok.endswith("]")):
        raise ValueError(f"Not an interval token: {tok}")
    inner = tok[1:-1].strip()
    parts = [p.strip() for p in inner.split(",")]
    if len(parts) != 2:
        raise ValueError(f"Bad interval: {tok}")
    a_s, b_s = parts
    a = int(a_s)
    b = None if b_s == "infinite" else int(b_s)
    return (a, b)


class _Parser:
    def __init__(self, tokens: Sequence[str]):
        self.toks = list(tokens)
        self.i = 0

    def _peek(self) -> Optional[str]:
        if self.i >= len(self.toks):
            return None
        return self.toks[self.i]

    def _eat(self, expected: Optional[str] = None) -> str:
        tok = self._peek()
        if tok is None:
            raise ValueError("Unexpected end of input")
        if expected is not None and tok != expected:
            raise ValueError(f"Expected {expected}, got {tok}")
        self.i += 1
        return tok

    # Grammar (lowest to highest):
    #   expr       := equal
    #   equal      := imply ("equal" imply)*
    #   imply      := or_expr ("imply" or_expr)*
    #   or_expr    := and_expr ("or" and_expr)*
    #   and_expr   := until_expr ("and" until_expr)*
    #   until_expr := unary ( "until" (interval)? unary )*
    #   unary      := (negation|globally|finally) (interval)? unary | primary
    #   primary    := prop | "(" expr ")"

    def parse(self) -> Node:
        node = self._parse_equal()
        if self._peek() is not None:
            raise ValueError(f"Unparsed tokens remain at {self.i}: {self.toks[self.i:]}")
        return node

    def _parse_equal(self) -> Node:
        node = self._parse_imply()
        while self._peek() == "equal":
            self._eat("equal")
            rhs = self._parse_imply()
            node = Node("equal", (node, rhs))
        return node

    def _parse_imply(self) -> Node:
        node = self._parse_or()
        while self._peek() == "imply":
            self._eat("imply")
            rhs = self._parse_or()
            node = Node("imply", (node, rhs))
        return node

    def _parse_or(self) -> Node:
        node = self._parse_and()
        nodes = [node]
        while self._peek() == "or":
            self._eat("or")
            nodes.append(self._parse_and())
        if len(nodes) == 1:
            return node
        return Node("or", tuple(nodes))

    def _parse_and(self) -> Node:
        node = self._parse_until()
        nodes = [node]
        while self._peek() == "and":
            self._eat("and")
            nodes.append(self._parse_until())
        if len(nodes) == 1:
            return node
        return Node("and", tuple(nodes))

    def _parse_until(self) -> Node:
        node = self._parse_unary()
        while self._peek() == "until":
            self._eat("until")
            # optional interval token right after until
            if self._peek() and self._peek().startswith("["):
                interval = _parse_interval(self._eat())
                rhs = self._parse_unary()
                a, b = interval
                node = Node("until_t", (node, a, b, rhs))
            else:
                rhs = self._parse_unary()
                node = Node("until", (node, rhs))
        return node

    def _parse_unary(self) -> Node:
        tok = self._peek()
        if tok in {"negation", "globally", "finally"}:
            op = self._eat()
            # optional interval token right after globally/finally
            if self._peek() and self._peek().startswith("["):
                a, b = _parse_interval(self._eat())
                child = self._parse_unary()
                return Node(f"{op}_t", (a, b, child))
            child = self._parse_unary()
            return Node(op, (child,))
        return self._parse_primary()

    def _parse_primary(self) -> Node:
        tok = self._peek()
        if tok is None:
            raise ValueError("Unexpected end of input in primary")
        if tok.startswith("prop_"):
            self._eat()
            return Node("prop", (tok,))
        if tok == "(":
            self._eat("(")
            node = self._parse_equal()
            self._eat(")")
            return node
        raise ValueError(f"Unexpected token in primary: {tok}")


# -----------------------------
# Canonicalization
# -----------------------------

_COMMUTATIVE_BINARY = {"equal"}  # and/or are handled as n-ary


def canonicalize(node: Node) -> Node:
    op = node.op

    if op == "prop":
        return node

    if op in {"negation", "globally", "finally"}:
        child = canonicalize(node.args[0])  # type: ignore[index]
        # double-negation
        if op == "negation" and isinstance(child, Node) and child.op == "negation":
            return canonicalize(child.args[0])  # type: ignore[index]
        return Node(op, (child,))

    if op in {"globally_t", "finally_t"}:
        a, b, child = node.args  # type: ignore[misc]
        child_c = canonicalize(child)  # type: ignore[arg-type]
        return Node(op, (int(a), b if b is None else int(b), child_c))

    if op in {"and", "or"}:
        # flatten associativity
        flat: List[Node] = []
        for arg in node.args:  # type: ignore[assignment]
            c = canonicalize(arg)  # type: ignore[arg-type]
            if isinstance(c, Node) and c.op == op:
                flat.extend(list(c.args))  # type: ignore[arg-type]
            else:
                flat.append(c)
        # sort for commutativity
        flat_sorted = tuple(sorted(flat, key=str))
        # singletons collapse
        if len(flat_sorted) == 1:
            return flat_sorted[0]
        return Node(op, flat_sorted)

    if op in {"imply", "until"}:
        left = canonicalize(node.args[0])  # type: ignore[index]
        right = canonicalize(node.args[1])  # type: ignore[index]
        return Node(op, (left, right))

    if op == "until_t":
        left, a, b, right = node.args  # type: ignore[misc]
        left_c = canonicalize(left)  # type: ignore[arg-type]
        right_c = canonicalize(right)  # type: ignore[arg-type]
        return Node("until_t", (left_c, int(a), b if b is None else int(b), right_c))

    if op in _COMMUTATIVE_BINARY:
        left = canonicalize(node.args[0])  # type: ignore[index]
        right = canonicalize(node.args[1])  # type: ignore[index]
        ordered = tuple(sorted([left, right], key=str))
        return Node(op, ordered)  # type: ignore[arg-type]

    raise ValueError(f"Unknown op: {op}")


# -----------------------------
# Public API
# -----------------------------

_RE_MULTI_SPACE = re.compile(r"\s+")
_RE_THINK_BLOCK = re.compile(r"<think>[\s\S]*?</think>\s*", flags=re.IGNORECASE)


def strip_think(text: str) -> str:
    return _RE_THINK_BLOCK.sub("", text).strip()


def normalize_text(s: str) -> str:
    """
    String-level normalization before parsing:
    - strip <think>...</think>
    - normalize whitespace
    - normalize spacing around (), []
    - fix common bracket comma spacing in [a,b]
    - trim obviously dangling unmatched trailing ')'
      (some labels in mismatches contain an extra ')', see line with "prop_2 until prop_1)")
    """
    t = strip_think(s)
    t = t.replace("\u200b", "")
    t = _RE_MULTI_SPACE.sub(" ", t).strip()
    t = re.sub(r"\(\s+", "(", t)
    t = re.sub(r"\s+\)", ")", t)
    t = re.sub(r"\[\s+", "[", t)
    t = re.sub(r"\s+\]", "]", t)
    t = re.sub(r"\s*,\s*", ",", t)

    # Fix: remove trailing unmatched ')'
    # We do a small, safe heuristic: while more ')' than '(' in the whole string, strip one trailing ')'.
    while t.endswith(")") and t.count("(") < t.count(")"):
        t = t[:-1].rstrip()
    return t


def parse_formula(s: str) -> Node:
    tokens = tokenize(s)
    p = _Parser(tokens)
    return p.parse()


def parse_and_canonicalize(s: str) -> Node:
    t = normalize_text(s)
    ast = parse_formula(t)
    return canonicalize(ast)


def stl_equivalent(s1: str, s2: str) -> bool:
    """
    Conservative equivalence:
    - If both parse, compare canonical AST
    - If parse fails for either side, fall back to normalized string compare
    """
    t1 = normalize_text(s1)
    t2 = normalize_text(s2)
    try:
        c1 = canonicalize(parse_formula(t1))
        c2 = canonicalize(parse_formula(t2))
        return c1 == c2
    except Exception:
        return t1 == t2

