#!/usr/bin/env python3
"""One-Liner Laughs: A Beginner's Joke Bounty entry.

Writes a single funny one-liner (a cat excuse) to entry.txt in the
output directory named by $MAKEFUN_OUTPUT_DIR, falling back to
/output and then to the directory beside this script.
"""

import os
import stat
import sys

ENTRY = (
    "Sorry I'm late \u2014 my cat Miso sat on my keys, then on my shoes, "
    "then looked offended that I owned a door at all."
)


def output_dir() -> str:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output"
    return os.path.dirname(os.path.abspath(__file__))


def main() -> int:
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
