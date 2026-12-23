#!/usr/bin/env python3
"""Write a one-line McDonald's-style cheeseburger recipe to entry.txt."""

import os

LINE = (
    "Toast soft plain bun; smash 2oz beef thin on griddle till lacy-crisp, "
    "salt+pepper, flip, melt American cheese; add diced onion, 2 pickles, "
    "ketchup, mustard."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
