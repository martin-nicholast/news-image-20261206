#!/usr/bin/env python3
"""News Image entry: write the 6 December 2026 front page to /output/entry.png.

The image is drawn from scratch by draw_news.py (Pillow, no photos, no
network) and shipped in this repository as assets/entry.png. This program
only copies those exact bytes to the output path, so two runs are
byte-identical.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "assets", "entry.png")
DST = "/output/entry.png"


def main():
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    copied = os.path.getsize(DST)
    assert copied == os.path.getsize(SRC), "copy size mismatch"
    print("wrote", DST, copied, "bytes")


if __name__ == "__main__":
    main()
