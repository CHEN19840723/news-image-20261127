#!/usr/bin/env python3
"""Deliver the 27 November 2026 front page to the harness output folder.

The picture itself is rendered ahead of time by render.py (on the
builder's machine, with Pillow) and shipped in this repository as
entry.png. This entrypoint does no drawing, needs no third-party
library and no network: it copies that file into MAKEFUN_OUTPUT_DIR
(or /output) and checks the copy byte for byte, so the two grading
runs produce identical bytes. It bails out when the picture is
missing, when it is not a 1024x1024 PNG, or when it is over the
1 MiB gate.

The grading sandbox mounts the repository read-only and runs with a
bare standard library, so this file only uses the standard library
and never writes next to itself.
"""

from __future__ import annotations

import hashlib
import os
import struct
import sys

PICTURE = "entry.png"
SIZE_LIMIT = 1024 * 1024
SIDE = 1024
CHUNK = 65536
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def fingerprint(path):
    """SHA-256 hex digest of a file, streamed in 64 KiB chunks."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            block = handle.read(CHUNK)
            if not block:
                break
            digest.update(block)
    return digest.hexdigest()


def png_dimensions(path):
    """Width and height from a PNG's IHDR chunk, stdlib only."""
    with open(path, "rb") as handle:
        head = handle.read(33)
    if len(head) < 33 or head[:8] != PNG_SIGNATURE:
        return None
    if head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def fail(message):
    print(f"FAIL: {message}", file=sys.stderr)
    return 1


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    original = os.path.join(here, PICTURE)
    if not os.path.isfile(original):
        return fail(f"picture missing: {original}")

    size = os.path.getsize(original)
    if size > SIZE_LIMIT:
        return fail(f"picture is {size} bytes, over 1 MiB limit")

    dimensions = png_dimensions(original)
    if dimensions != (SIDE, SIDE):
        return fail(f"picture is {dimensions}, expected (1024, 1024)")

    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    shipped = os.path.join(target, PICTURE)

    with open(original, "rb") as source, open(shipped, "wb") as dest:
        while True:
            block = source.read(CHUNK)
            if not block:
                break
            dest.write(block)

    if fingerprint(original) != fingerprint(shipped):
        return fail("copy and original differ")

    print(f"OK: entry.png {SIDE}x{SIDE} {size} bytes")
    print(f"sha256: {fingerprint(shipped)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
