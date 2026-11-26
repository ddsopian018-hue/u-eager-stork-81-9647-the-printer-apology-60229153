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


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
