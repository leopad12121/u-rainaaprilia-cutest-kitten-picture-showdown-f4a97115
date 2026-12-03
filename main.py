"""Cutest Kitten Picture Showdown entry.

Writes the AI-generated kitten picture shipped beside this file
(kitten.png) to $MAKEFUN_OUTPUT_DIR/entry.png, byte for byte.

Deterministic, standard library only, no network, no randomness,
no time dependence.
"""

import os
import shutil
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(_HERE, "kitten.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
