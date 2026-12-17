#!/usr/bin/env python3
"""The pillow's alibi: one funny line, in the pillow's own voice."""

import os
from pathlib import Path

LINE = (
    "Your Honor, I let him go at 7:00 - he flipped me to the cold side, "
    "drooled on my corner, and renewed 'five more minutes' four times."
)


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
