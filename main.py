#!/usr/bin/env python3
"""Write the one-liner joke entry to entry.txt.

The output directory is taken from the MAKEFUN_OUTPUT_DIR environment
variable when set, falling back to /output and finally to the directory
containing this script.
"""

import os
import sys

JOKE = (
    "My 4-year-old niece turned one cookie into three cookies, "
    "a juice box, and my chair; I now take her along to buy cars."
)


def candidate_dirs():
    """Yield output directories in priority order."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        yield env_dir
    yield "/output"
    yield os.path.dirname(os.path.abspath(__file__))


def main():
    last_error = None
    for directory in candidate_dirs():
        path = os.path.join(directory, "entry.txt")
        try:
            # Create the output directory if the runner has not made it yet,
            # so a nested MAKEFUN_OUTPUT_DIR still works instead of falling
            # through to a lower-priority location.
            os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(JOKE + "\n")
            os.chmod(path, 0o644)
        except OSError as error:
            last_error = error
            continue
        print(JOKE)
        return 0
    print(f"error: could not write entry.txt: {last_error}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
