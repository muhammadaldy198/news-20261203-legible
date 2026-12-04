#!/usr/bin/env python3
"""Entry point: copy the rendered news image to the output directory.

Stdlib only. The image itself is drawn by build.py; this script just
publishes entry.png to $MAKEFUN_OUTPUT_DIR (default /output).
"""
import os
import shutil
import sys
from pathlib import Path


def main():
    src = Path(__file__).resolve().parent / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.png"
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({dst.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
