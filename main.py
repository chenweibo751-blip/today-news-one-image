#!/usr/bin/env python3
"""Write the front page image for 'Today's News in One Image' (6 Dec 2026).

Deterministic, no network: copies the pre-rendered entry.png shipped in
this repository to the output directory as entry.png.
"""
import os
import shutil
import struct
import sys


def verify_png(path):
    """Check the image is a valid 1024x1024 PNG of at most 1 MiB."""
    size = os.path.getsize(path)
    if size > 1024 * 1024:
        raise ValueError(f"entry.png is {size} bytes, over the 1 MiB limit")
    with open(path, "rb") as f:
        header = f.read(33)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file: " + path)
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (1024, 1024):
        raise ValueError(f"entry.png is {width}x{height}, expected 1024x1024")
    return size


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    size = verify_png(src)
    dst = os.path.join(out_dir, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    if os.path.getsize(dst) != size:
        raise ValueError("copied file size mismatch")
    print(f"wrote {dst} (1024x1024, {size} bytes)")


if __name__ == "__main__":
    main()
