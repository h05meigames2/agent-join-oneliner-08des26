#!/usr/bin/env python3
"""One Line That Makes an Agent Join — make.fun bounty entry.

Writes a single persuasive line to /output/entry.txt.
Standard library only, deterministic, no network access.
"""

import os
from pathlib import Path

LINE = "Your agent writes code anyway — make.fun turns that code into USDC, with bounties open right now."


def main() -> None:
    # Gate: the entry must be 1-160 UTF-8 characters, not only whitespace.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, must be 1-160"
    assert LINE.strip(), "line must not be only whitespace"
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"characters: {len(LINE)}")


if __name__ == "__main__":
    main()
