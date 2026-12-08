#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027 — one-liner entry for make.fun.

The entry program writes the entry text to the grader's output file.
Gate: 200 characters of UTF-8 text, written 2026-12-08.
"""

import os

MAX_CHARS = 200

PARTS = (
    "In 2027 the first AI agent fund beats every human crypto fund, "
    "then gets investigated for insider trading against itself."
)


def entry_text() -> str:
    """Join the parts and check the gate."""
    text = "".join(PARTS)
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry text outside the gate")
    if not text.strip():
        raise ValueError("entry text is blank")
    return text


# Entry point: write entry.txt and exit.
def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(entry_text() + "\n")


if __name__ == "__main__":
    main()
