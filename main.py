#!/usr/bin/env python3
"""Write the winning one-line slogan for make.fun to the entry output.

Stdlib only. No network, no reads outside this repo. The output is a
single line: the slogan, terminated by a newline.
"""

import os
import sys

LINE = "Ship code. Win USDC. make.fun."


def resolve_output_path():
    """Resolve the output path from the environment, with a fixed default."""
    explicit = os.environ.get("ENTRY_OUTPUT")
    if explicit:
        return explicit
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        base = os.environ.get(var)
        if base:
            return os.path.join(base, "entry.txt")
    return "/output/entry.txt"


def main():
    # Validation guard: the entry must be exactly one line of 1-140 chars.
    if not LINE or len(LINE) > 140 or "\n" in LINE or "\r" in LINE:
        raise ValueError("slogan must be a single line of 1-140 characters")
    out = resolve_output_path()
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(out, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
