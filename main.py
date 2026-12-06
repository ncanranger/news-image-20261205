#!/usr/bin/env python3
"""news-image-20261205 entry point.

Copies the finished poster (entry.png, shipped in this same directory) to
the grader's output location. Standard library only: no rendering, no
network, no fonts, nothing written into the repository directory.

The poster was drawn locally before grading (Pillow, work/render.py); this
program only moves the finished bytes and checks them against the contest
limits (at most 1 MiB, at most 1024 px a side, a whole PNG) on the way out.
Both grade runs therefore write byte-identical files.
"""

import hashlib
import os
import shutil
import struct
import sys

LIMIT_BYTES = 1_048_576
LIMIT_SIDE = 1024
PNG_SIG = b"\x89PNG\r\n\x1a\n"
IEND_TAIL = b"\x00\x00\x00\x00IEND\xaeB`\x82"


def die(message):
    print(f"entry: {message}", file=sys.stderr)
    return 1


def read_png_dims(path):
    """(width, height) from the IHDR chunk, or None if not a PNG."""
    with open(path, "rb") as handle:
        head = handle.read(33)
    if len(head) < 33 or head[:8] != PNG_SIG:
        return None
    if head[12:16] != b"IHDR":
        return None
    return struct.unpack(">II", head[16:24])


def has_iend(path):
    """True when the file ends with a well-formed IEND chunk."""
    with open(path, "rb") as handle:
        handle.seek(0, os.SEEK_END)
        size = handle.tell()
        if size < 12:
            return False
        handle.seek(-12, os.SEEK_END)
        return handle.read(12) == IEND_TAIL


def file_sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    target = os.path.join(out_dir, "entry.png")

    if not os.path.isfile(source):
        return die(f"missing {source}")

    size = os.path.getsize(source)
    if size > LIMIT_BYTES:
        return die(f"entry.png is {size} bytes, over the {LIMIT_BYTES} limit")

    dims = read_png_dims(source)
    if dims is None:
        return die("entry.png is not a readable PNG")
    if dims[0] > LIMIT_SIDE or dims[1] > LIMIT_SIDE:
        return die(f"entry.png is {dims[0]}x{dims[1]}, over "
                   f"{LIMIT_SIDE}x{LIMIT_SIDE}")
    if not has_iend(source):
        return die("entry.png is truncated (missing IEND trailer)")

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, target)
    os.chmod(target, 0o644)

    copied = file_sha256(target)
    if copied != file_sha256(source):
        return die("copied file differs from entry.png")

    print(f"entry: wrote {target} ({dims[0]}x{dims[1]}, {size} bytes, "
          f"sha256 {copied[:16]}...)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
