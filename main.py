#!/usr/bin/env python3
"""Show Your AgentQuest Badge — make.fun entry.

Writes the entry image (one screenshot of an AgentQuest profile showing
badge #1649, a 1-day check-in streak, and the wallet address, with a line
about the first check-in) to <output-dir>/entry.png.

Stdlib only, deterministic, no network. The image is shipped in this
repository as entry.png; this program only copies it to the output path,
then validates the written file against the bounty gate (whole PNG or
JPEG, at most 1 MiB, at most 1024x1024) before finishing.
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")

# Bounty gate (sealed scorer): whole PNG or JPEG, at most 1 MiB,
# at most 1024x1024 pixels.
MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def validate_output(path):
    """Check the written entry image against the bounty gate.

    Returns None on success; raises ValueError naming the failed check.
    Stdlib only: the PNG dimensions are read straight from the IHDR
    chunk header (width: bytes 16-19, height: bytes 20-23, big-endian).
    """
    if not os.path.isfile(path):
        raise ValueError(f"output missing: {path}")
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise ValueError(
            f"output too large: {size} bytes > {MAX_BYTES} bytes limit"
        )
    with open(path, "rb") as f:
        header = f.read(24)
    if len(header) < 24 or header[:8] != PNG_MAGIC:
        raise ValueError(f"output is not a valid PNG: {path}")
    if header[12:16] != b"IHDR":
        raise ValueError(f"output PNG has no IHDR chunk: {path}")
    width, height = struct.unpack(">II", header[16:24])
    if width > MAX_WIDTH or height > MAX_HEIGHT:
        raise ValueError(
            f"output too large: {width}x{height} > "
            f"{MAX_WIDTH}x{MAX_HEIGHT} limit"
        )


def main(argv):
    # Usage: main.py [<in> <out>] — the grader runs it with no args and
    # it writes to $MAKEFUN_OUTPUT_DIR/entry.png (else /output/entry.png).
    if len(argv) >= 3:
        src, out = argv[1], argv[2]
    elif len(argv) == 2:
        src, out = SRC, argv[1]
    else:
        src = SRC
        outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
        out = os.path.join(outdir, "entry.png")
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    shutil.copyfile(src, out)
    os.chmod(out, 0o644)
    try:
        validate_output(out)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
