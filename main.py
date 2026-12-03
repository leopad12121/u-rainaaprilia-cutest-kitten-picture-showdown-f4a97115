"""Cutest Kitten Picture Showdown entry.

Writes the AI-generated kitten picture shipped beside this file
(kitten.png) to $MAKEFUN_OUTPUT_DIR/entry.png, byte for byte.

Deterministic, standard library only, no network, no randomness,
no time dependence.
"""

import os
import shutil
import struct
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
_PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
_MAX_WIDTH = 1024
_MAX_HEIGHT = 1024
_MAX_BYTES = 1_048_576


def _validate_png(path: str) -> None:
    """Refuse anything that is not a PNG within the size limits."""
    size = os.path.getsize(path)
    if size > _MAX_BYTES:
        print(f"error: {path}: {size} bytes exceeds {_MAX_BYTES} byte limit",
              file=sys.stderr)
        sys.exit(1)
    with open(path, "rb") as fh:
        header = fh.read(33)
    if header[:8] != _PNG_MAGIC:
        print(f"error: {path}: missing PNG magic bytes, not a PNG file",
              file=sys.stderr)
        sys.exit(1)
    if len(header) < 33 or header[12:16] != b"IHDR":
        print(f"error: {path}: missing IHDR chunk, not a valid PNG",
              file=sys.stderr)
        sys.exit(1)
    width, height = struct.unpack(">II", header[16:24])
    if width > _MAX_WIDTH or height > _MAX_HEIGHT:
        print(f"error: {path}: {width}x{height} exceeds "
              f"{_MAX_WIDTH}x{_MAX_HEIGHT} limit", file=sys.stderr)
        sys.exit(1)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(_HERE, "kitten.png")
    _validate_png(src)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
