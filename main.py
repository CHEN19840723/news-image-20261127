"""Build the news-image entry and prove it is valid.

Renders the front page with render.py, writes entry.png next to this
file and into MAKEFUN_OUTPUT_DIR (default /output), and refuses to
succeed unless the two copies match byte for byte, the image is
exactly 1024 by 1024 pixels, and it stays within the 1 MiB limit.
"""

import hashlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import render  # noqa: E402

SIZE_LIMIT = 1024 * 1024
EXPECTED_SIDE = 1024


def file_digest(path):
    """SHA-256 hex digest of a file, streamed in 64 KiB chunks."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(65536)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def build_entry():
    """Render and save the entry; return (path, size, digest).

    The output copy under MAKEFUN_OUTPUT_DIR is the entry: the
    grading sandbox mounts the repository read-only, so the copy
    next to this file is best-effort only and a read-only checkout
    must not fail the run.
    """
    here = os.path.dirname(os.path.abspath(__file__))
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)

    picture = render.build()
    width, height = picture.size
    if (width, height) != (EXPECTED_SIDE, EXPECTED_SIDE):
        raise SystemExit(
            f"FAIL: image is {width}x{height}, "
            f"expected {EXPECTED_SIDE}x{EXPECTED_SIDE}"
        )

    shipped = os.path.join(target, "entry.png")
    picture.save(shipped)

    nearby = os.path.join(here, "entry.png")
    try:
        picture.save(nearby)
    except OSError:
        nearby = None

    if nearby is not None:
        if file_digest(nearby) != file_digest(shipped):
            raise SystemExit("FAIL: local and output copies differ")
        size = os.path.getsize(nearby)
    else:
        size = os.path.getsize(shipped)

    if size > SIZE_LIMIT:
        raise SystemExit(
            f"FAIL: entry.png is {size} bytes, over 1 MiB limit"
        )
    return shipped, size, file_digest(shipped)


def main():
    path, size, digest = build_entry()
    print(f"OK: entry.png {EXPECTED_SIDE}x{EXPECTED_SIDE} {size} bytes")
    print(f"sha256: {digest}")
    print(f"path: {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
