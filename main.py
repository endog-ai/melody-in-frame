#!/usr/bin/env python3
"""Melody in Frame entry shipper.

Copies the approved entry image (entry.jpg, sitting next to this
script) to /output/entry.png byte-for-byte, so the entry can be
scored from a fixed, predictable path.
"""

import os
import shutil
import sys

SOURCE_NAME = "entry.jpg"
OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.png"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    destination = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    shutil.copyfile(source, destination)
    size = os.path.getsize(destination)
    print("entry written to {} ({} bytes)".format(destination, size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
