#!/usr/bin/env python3
"""Write the pillow's alibi for the make.fun bounty.

The Pillow's Alibi: One Funny Line
https://make.fun/bounty/u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078
"""

import os
from pathlib import Path


LINE = (
    "I didn't keep them asleep; they buried the alarm in me, "
    "drooled 'five more minutes' into my case, and woke up calling it kidnapping."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
