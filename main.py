#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents — make.fun bounty entry.

Writes a single punchy sentence predicting what Bitcoin and AI agents do
next week to entry.txt. Deterministic: the same constant text on every
run, no randomness, no network, standard library only.
"""

import os

ENTRY = (
    "Next week Bitcoin smashes through $120,000, and the AI agents that "
    "called it first celebrate by buying the exact top, panic-selling the "
    "dip, and publishing a 40-page postmortem blaming the humans for not "
    "following the plan."
)


def output_path() -> str:
    """Prefer the grader's output dir, then the legacy var, then /output."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR")
    if base:
        return os.path.join(base, "entry.txt")
    return "/output/entry.txt"


def main() -> None:
    # Gate self-check: the scorer requires 1-280 characters, not blank.
    if not 1 <= len(ENTRY) <= 280 or not ENTRY.strip():
        raise SystemExit("ENTRY fails the 1-280 character gate")
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
