"""Copy entry.png next to this script into the output directory.

The output directory is the first command-line argument when given,
otherwise the MAKEFUN_OUTPUT_DIR environment variable, otherwise
/output. The directory is created when it does not exist yet.
Exits 1 with a message on stderr when entry.png is missing.
"""

import os
import shutil
import sys
from pathlib import Path


def main(argv):
    script_dir = Path(__file__).resolve().parent
    source = script_dir / "entry.png"
    if not source.is_file():
        print(f"error: entry.png not found next to main.py ({source})", file=sys.stderr)
        return 1
    if len(argv) > 1:
        out_dir = Path(argv[1])
    elif os.environ.get("MAKEFUN_OUTPUT_DIR"):
        out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    else:
        out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    destination = out_dir / "entry.png"
    shutil.copyfile(source, destination)
    size = destination.stat().st_size
    if size != source.stat().st_size:
        print(f"error: copied file size mismatch ({size} bytes)", file=sys.stderr)
        return 1
    print(f"Copied entry.png to {destination} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
