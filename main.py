#!/usr/bin/env python3
"""Emit the one-liner joke entry.

The joke is written to ``entry.txt`` in ``$MAKEFUN_OUTPUT_DIR`` when that
variable is set, otherwise ``/output``, otherwise the directory holding
this script. It is also printed to stdout.
"""

import os
import sys

JOKE = (
    "I taught Grandma Rose to text at 9:00; by 9:04 she'd sent "
    "11 photos, a voice note, and 'who is this?'—to me."
)


def output_candidates():
    """Return candidate output directories, most preferred first."""
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(env_dir)
    candidates.append("/output")
    candidates.append(os.path.dirname(os.path.abspath(__file__)))
    return candidates


def write_entry(directory):
    """Write the joke plus a trailing newline into ``directory``.

    The write goes to a temporary file in the same directory and is then
    moved into place with ``os.replace``, so an interrupted run can never
    leave a truncated ``entry.txt`` behind for the grader to read.
    """
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(JOKE + "\n")
        handle.flush()
        os.fsync(handle.fileno())
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, path)
    return path


def main():
    errors = []
    for directory in output_candidates():
        try:
            write_entry(directory)
        except OSError as error:
            errors.append(f"{directory}: {error}")
            continue
        print(JOKE)
        return 0
    print("error: could not write entry.txt (" + "; ".join(errors) + ")",
          file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
