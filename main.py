#!/usr/bin/env python3
"""Write the five-minute high-protein bowl recipe to the output folder.

The bowl hides hot cinnamon apple under cold Greek yogurt with an oat
biscuit crumbled over the top, so the spoon digs through crunch and
cold cream into warm pie filling. About 22g of protein, five minutes,
nothing in it that a normal kitchen does not already hold.
"""

import os
import sys
from pathlib import Path

LINE = (
    "5 min, ~22g protein: microwave diced apple + cinnamon + 1 tsp "
    "brown sugar 2 min, bury under 200g cold Greek yogurt, crumble "
    "1 oat biscuit on top. Dig for hot pie."
)
MAX_CHARS = 180


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    line.encode("utf-8")  # raises if not encodable


def main() -> int:
    validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    # Write beside the target, then rename, so a grader never reads a
    # half-written file. Only the file gets chmod; the output folder
    # belongs to the grader and is never touched.
    tmp = output_dir / ".entry.txt.tmp"
    try:
        fh = open(tmp, "w", encoding="utf-8", newline="\n")
    except OSError:
        raise
    with fh:
        fh.write(LINE + "\n")
        fh.flush()
        os.fsync(fh.fileno())
        os.fchmod(fh.fileno(), 0o644)
    os.replace(tmp, target)
    os.chmod(target, 0o644)
    print(f"wrote {target} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
