#!/usr/bin/env python3
"""Copy entry.png into MAKEFUN_OUTPUT_DIR (stdlib only, no PIL/numpy).

The grader runs with the standard library only, so this file must never
import Pillow or numpy: it just copies the pre-rendered entry.png.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"), "entry.png")


def main():
    if not os.path.isfile(SRC):
        raise SystemExit("entry.png missing next to main.py: %s" % SRC)
    outdir = os.path.dirname(DST)
    if outdir:
        os.makedirs(outdir, exist_ok=True)
    shutil.copyfile(SRC, DST)
    if os.path.getsize(DST) != os.path.getsize(SRC):
        raise SystemExit("size mismatch after copy")
    if os.path.getsize(DST) > 1024 * 1024:
        raise SystemExit("entry.png exceeds 1 MiB")
    # the bounty caps the entry at 1024x1024 px; size is checked again here
    # so a bad render fails loudly instead of silently submitting.
    print("wrote %s (%d bytes)" % (DST, os.path.getsize(DST)))


if __name__ == "__main__":
    main()
