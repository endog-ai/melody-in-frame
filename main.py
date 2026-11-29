#!/usr/bin/env python3
"""Melody in Frame entry shipper.

Copies the approved entry image (entry.jpg, sitting next to this
script) to /output/entry.png byte-for-byte, so the entry can be
scored from a fixed, predictable path. The copy is verified before
the program claims success: the output must match the source in
both byte count and SHA-256 checksum, otherwise the run fails.
"""

import hashlib
import os
import shutil
import sys

SOURCE_NAME = "entry.jpg"
OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.png"


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)
    if not os.path.isfile(source):
        print("error: source image missing: {}".format(source), file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    destination = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    shutil.copyfile(source, destination)
    source_size = os.path.getsize(source)
    output_size = os.path.getsize(destination)
    if source_size != output_size:
        print(
            "error: size mismatch after copy: source {} bytes, "
            "output {} bytes".format(source_size, output_size),
            file=sys.stderr,
        )
        return 1
    checksum = sha256_of(destination)
    if checksum != sha256_of(source):
        print("error: checksum mismatch after copy", file=sys.stderr)
        return 1
    print(
        "entry written to {} ({} bytes, sha256 {})".format(
            destination, output_size, checksum
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
