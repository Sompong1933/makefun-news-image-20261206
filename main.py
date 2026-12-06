#!/usr/bin/env python3
"""Copy the bounty image to the make.fun output directory.

The entry image lives beside this script. This program does nothing
fancy: it locates that image, and places an exact copy of it where
the runner expects output to land. No network, no image processing,
no changes to the bytes at all.
"""

import os
import shutil
import sys

IMAGE_NAME = "entry.png"
FALLBACK_OUTPUT_DIR = "/output"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def check_png_copy(source, destination):
    """Confirm the copy is a real PNG of the same size as the source.

    Returns an error string, or None when everything checks out.
    """
    source_size = os.path.getsize(source)
    if not os.path.isfile(destination):
        return f"output file missing after copy: {destination}"
    if os.path.getsize(destination) != source_size:
        return (
            f"output size {os.path.getsize(destination)} does not match "
            f"source size {source_size}"
        )
    with open(destination, "rb") as handle:
        header = handle.read(len(PNG_SIGNATURE))
    if header != PNG_SIGNATURE:
        return "output does not start with the PNG signature"
    return None


def locate_image():
    """Return the path of the image sitting next to this script."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, IMAGE_NAME)


def choose_output_dir():
    """Pick the output directory, honouring the runner's env var."""
    wanted = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if wanted:
        return wanted
    return FALLBACK_OUTPUT_DIR


def main():
    source = locate_image()

    if not os.path.isfile(source):
        print(f"error: {IMAGE_NAME} not found next to this script ({source})", file=sys.stderr)
        return 1

    out_dir = choose_output_dir()
    if os.path.exists(out_dir) and not os.path.isdir(out_dir):
        print(f"error: output path exists and is not a directory: {out_dir}", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)

    destination = os.path.join(out_dir, IMAGE_NAME)
    shutil.copyfile(source, destination)

    problem = check_png_copy(source, destination)
    if problem is not None:
        print(f"error: copied file failed verification: {problem}", file=sys.stderr)
        return 1

    print(f"copied {source} -> {destination} ({os.path.getsize(source)} bytes, PNG verified)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
