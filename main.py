#!/usr/bin/env python3
"""Entry for make.fun competition `news-image-20261203`:
"Sum up 3 December's world news in one image" — Version 2, the
3D-photorealistic edition.

The deliverable image (entry.png, shipped in this repository) is copied
byte-for-byte to /output/entry.png. No network, no randomness and
no clock: running this program any number of times yields identical
output bytes.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
OUTPUT_DIR = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
DEST = os.path.join(OUTPUT_DIR, "entry.png")


def main() -> int:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    return 0


if __name__ == "__main__":
    sys.exit(main())
