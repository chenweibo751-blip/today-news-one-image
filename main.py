#!/usr/bin/env python3
"""Copy the baked front-page image to the output directory.

Reads entry.png next to this file and writes it to
$MAKEFUN_OUTPUT_DIR/entry.png (or /output/entry.png). Deterministic,
no network. Validates the PNG before and after the copy.
"""
import hashlib
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024


def fail(message):
    print("error: " + message, file=sys.stderr)
    sys.exit(1)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    dst = os.path.join(out_dir, "entry.png")

    with open(SRC, "rb") as f:
        data = f.read()

    if len(data) > MAX_BYTES:
        fail("entry.png is %d bytes, over the 1 MiB limit" % len(data))
    if data[:8] != PNG_SIGNATURE:
        fail("entry.png is not a PNG file")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        fail("entry.png is %dx%d, expected 1024x1024" % (width, height))

    os.makedirs(out_dir, exist_ok=True)
    with open(dst, "wb") as f:
        f.write(data)

    with open(dst, "rb") as f:
        copied = f.read()
    if len(copied) != len(data):
        fail("copied entry.png is %d bytes, expected %d"
             % (len(copied), len(data)))
    if hashlib.sha256(copied).hexdigest() != hashlib.sha256(data).hexdigest():
        fail("copied entry.png sha256 does not match the source file")

    print("wrote %s (%d bytes, 1024x1024 PNG)" % (dst, len(data)))


if __name__ == "__main__":
    main()
