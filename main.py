#!/usr/bin/env python3
"""The Printer Apology entry: writes a single funny apology line from
an office printer to /output/entry.txt.

Deterministic, Python 3.13 stdlib only, no network access.
Output directory comes from MAKEFUN_OUTPUT_DIR (default /output).
The line is 111 characters, inside the 120-character gate.
"""

import os

LINE = (
    "Sorry I jammed on your report. It had a plot twist on page 9 "
    "and I panicked \u2014 I had never read that far before."
)

MAX_CHARS = 120


def main() -> None:
    # Self-check the competition gate: the entry must be 1-120 chars.
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise SystemExit(
            f"line is {len(LINE)} chars, outside the 1-{MAX_CHARS} gate"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
