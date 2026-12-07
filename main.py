"""Viral AI One-Line Jokes entry for make.fun.

Writes one original one-line joke to MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic: the joke is a fixed string, no randomness, no network,
no reading of anything outside this repository.
"""

import os
import sys

JOKE = "I asked my smart speaker for something relaxing, so it read my bank balance and then observed a moment of silence."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(JOKE)
    os.chmod(path, 0o644)
    print(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
