#!/usr/bin/env python3
"""Write the funniest one-line excuse for being late to entry.txt.

make.fun bounty: Funniest One-Line Excuse for Being Late
Slug: u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab
Reward: $2. Entry gate: UTF-8, 1-200 characters, exactly one line.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late \u2014 my alarm went off, I snoozed it, and my bed held me "
    "hostage for \u201cjust five more minutes\u201d that somehow lasted an hour."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = ENTRY.strip()
    # Entry gate guard: 1-200 chars, exactly one line, not only whitespace.
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry is {len(entry)} chars, must be 1-200")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    (out_dir / "entry.txt").write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
