#!/usr/bin/env python3
"""Writes the entry text for the make.fun one-line food-combo bounty."""

import os
from pathlib import Path

LINE = (
    "An oil-packed sardine on a buttered digestive biscuit with marmalade: "
    "the bitter peel cuts through fish fat like a lemon with a grudge, and "
    "the malt crunch is the toast you never had to make."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
