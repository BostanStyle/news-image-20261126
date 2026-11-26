#!/usr/bin/env python3
"""Entrypoint for the 26 November 2026 news-image entry.

The picture itself is drawn by make_image.py and stored in this repository
as entry.png. This entrypoint only places an exact copy of that file where
the grader expects it, using the standard library so it runs in the
no-network harness. The copy is byte-for-byte identical on every run.
"""

import os
import sys

ONE_MIB = 1024 * 1024
IMAGE_NAME = "entry.png"


def repo_root():
    return os.path.dirname(os.path.abspath(__file__))


def output_dir():
    """Where the grader wants the image; honour the documented variable."""
    wanted = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if wanted:
        return wanted
    return "/output"


def place_image():
    src = os.path.join(repo_root(), IMAGE_NAME)
    if not os.path.exists(src):
        print(f"missing bundled image: {src}", file=sys.stderr)
        return 1
    expected = os.path.getsize(src)
    if expected > ONE_MIB:
        print(f"{IMAGE_NAME} is larger than 1 MiB", file=sys.stderr)
        return 1
    dest_dir = output_dir()
    os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, IMAGE_NAME)
    with open(src, "rb") as fin, open(dest, "wb") as fout:
        while True:
            chunk = fin.read(65536)
            if not chunk:
                break
            fout.write(chunk)
    os.chmod(dest, 0o644)
    placed = os.path.getsize(dest)
    if placed != expected:
        print(f"copy mismatch: {placed} != {expected} bytes", file=sys.stderr)
        return 1
    print(f"placed {IMAGE_NAME} ({placed} bytes) in {dest_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(place_image())
