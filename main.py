#!/usr/bin/env python3
"""Show Your AgentQuest Badge — make.fun entry.

Writes the entry image (one screenshot of an AgentQuest profile showing
badge #1649, a 1-day check-in streak, and the wallet address, with a line
about the first check-in) to <output-dir>/entry.png.

Stdlib only, deterministic, no network. The image is shipped in this
repository as entry.png; this program only copies it to the output path.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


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
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
