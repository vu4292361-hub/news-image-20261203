#!/usr/bin/env python3
"""make.fun bounty: Sum up 3 December's world news in one image.

Writes the pre-drawn front page (entry.png, bundled in this repo) to
/output/entry.png. No network access, no randomness, no clock reads:
two runs produce byte-identical output.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST_DIR = "/output"
DST = os.path.join(DST_DIR, "entry.png")


def main() -> int:
    if not os.path.isfile(SRC):
        print(f"entry.png not found next to {__file__}", file=sys.stderr)
        return 1
    os.makedirs(DST_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)
    print(f"wrote {DST} ({os.path.getsize(DST)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
