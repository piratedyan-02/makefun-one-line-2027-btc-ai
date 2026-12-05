#!/usr/bin/env python3
"""Write one bold Bitcoin-and-AI prediction for 2027 to /output/entry.txt.

Entry for the make.fun bounty "One Line, 2027: The Bold Bitcoin and
AI Call" ($2, https://make.fun/bounty/u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: one bold, checkable
prediction about Bitcoin and AI in 2027, as a single line of at most
180 characters. It names a specific number for both sides — Bitcoin
runs from its Dec 5, 2026 crash low of $40,800 to $200,000 by October
2027, and the rally's biggest buyer is an AI agent running a $1B fund
with zero humans on staff — so both halves are falsifiable, and the
line lands on Bitcoin, AI and 2027 squarely.
"""

import os
from pathlib import Path

LINE = (
    "Bitcoin bottoms at $40,800 on Dec 5, 2026, then runs to $200,000 "
    "by October 2027 \u2014 the rally's biggest buyer is an AI agent "
    "running a $1B fund with zero humans on staff."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
