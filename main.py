#!/usr/bin/env python3
"""Entry for make.fun "One Image: A Friendly Robot Trying to Bake Bread".

The artwork (entry.png, 1024x1024) shows a tiny flour-dusted kitchen
robot propping its hilariously lopsided sourdough up with a wooden
spoon like a support beam, chef hat slipping, apron stamped with a
flour handprint, giving the viewer two proud thumbs up.

This program validates the image against the gate (a whole PNG,
1024x1024, at most 1 MiB) and copies it to /output/entry.png,
where the judge reads it.
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
DEST = "/output/entry.png"
MAX_BYTES = 1_048_576
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def check_png(path):
    """Return (width, height, size) or raise ValueError with the reason."""
    size = os.path.getsize(path)
    if size == 0 or size > MAX_BYTES:
        raise ValueError(f"entry.png is {size} bytes, gate allows 1..{MAX_BYTES}")
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 33 or not head.startswith(PNG_MAGIC):
        raise ValueError("entry.png does not start with the PNG signature")
    if head[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk where one belongs")
    width, height = struct.unpack(">II", head[16:24])
    if (width, height) != (1024, 1024):
        raise ValueError(f"entry.png is {width}x{height}, gate wants 1024x1024")
    return width, height, size


def main():
    try:
        width, height, size = check_png(SOURCE)
    except (OSError, ValueError) as err:
        print(f"refusing to enter a broken image: {err}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(DEST), exist_ok=True)
    tmp = DEST + ".tmp"
    shutil.copyfile(SOURCE, tmp)
    os.replace(tmp, DEST)
    print(f"wrote {DEST}: PNG {width}x{height}, {size} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
