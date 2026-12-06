#!/usr/bin/env python3
"""Write one surprising line of Python to entry.txt.

The entry line prints a 32-row Sierpinski triangle using nothing but
a bitwise test: a cell is filled exactly when (i&j)==j, which is
the same as saying the binomial coefficient C(i, j) is odd.
No imports, no helpers, no setup -- the line is the whole program.
"""

import os

LINE = "print('\\n'.join(''.join('#' if (i&j)==j else ' ' for j in range(i+1)) for i in range(32)))"

def _output_dir():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return "./output"

def main():
    out_dir = _output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print("wrote %s (%d chars)" % (path, len(LINE)))

if __name__ == "__main__":
    main()
