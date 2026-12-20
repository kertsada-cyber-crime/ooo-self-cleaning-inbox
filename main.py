#!/usr/bin/env python3
"""The Funniest One-Line Out-of-Office Auto-Reply.

Writes a single original out-of-office auto-reply line (146 characters,
one line, no trailing newline) to /output/entry.txt.
"""

import os
import sys

LINE = (
    "I'm away until Monday. My inbox is now self-cleaning: "
    "it deletes anything marked urgent and keeps only the memes. "
    "I trust its judgment completely."
)


def main() -> None:
    # Self-check the gate the sealed scorer enforces: 1-200 UTF-8 chars,
    # a single line, not only whitespace.
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    assert "\n" not in LINE and LINE.strip(), "line must be one non-blank line"
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
