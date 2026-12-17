#!/usr/bin/env python3
"""The pillow's alibi, one funny line, authored fresh for this retry."""

import os
import stat
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LINE = "Your Honor, I never held him hostage. He set three alarms, negotiated with all of them, and chose me as his accomplice."


def main() -> None:
    if "\n" in LINE or not 1 <= len(LINE) <= 160:
        raise ValueError("one line, 1-160 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
