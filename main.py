"""5 December 2026 in one image — make.fun entry.

The newspaper front page for Saturday 5 December 2026 (entry.png,
1024 by 1024) was drawn at build time with PIL: riots in Papua,
Bolton's prison sentence, the Reko Diq hostage seizure, the Fujian
tunnel fire, and the Abu Dhabi talks ending without a deal. This
program only moves the finished picture into the output folder.
It relies on the standard library alone, so it runs in the grading
sandbox with no network and nothing extra installed. Two runs
produce identical bytes.

Usage:
    python3 main.py
    MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import struct
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
PICTURE = BASE / "entry.png"
TARGET_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
TARGET = TARGET_DIR / "entry.png"

EDGE = 1024
LIMIT = 1048576


def inspect_image(path):
    """Note on stderr when the picture would fail the entry gate."""
    blob = path.read_bytes()
    if len(blob) > LIMIT:
        print("entry.png is larger than the 1 MiB cap: %d bytes"
              % len(blob), file=sys.stderr)
    elif blob[:8] != b"\x89PNG\r\n\x1a\n":
        print("entry.png does not start with the PNG signature",
              file=sys.stderr)
    elif len(blob) < 24 or blob[12:16] != b"IHDR":
        print("entry.png has no IHDR block", file=sys.stderr)
    else:
        wide, tall = struct.unpack(">II", blob[16:24])
        if (wide, tall) != (EDGE, EDGE):
            print("entry.png is %dx%d, not 1024x1024"
                  % (wide, tall), file=sys.stderr)


def run():
    blob = PICTURE.read_bytes()
    TARGET_DIR.mkdir(parents=True, exist_ok=True)
    TARGET.write_bytes(blob)
    # The grader reads the output folder as another user, so the
    # file has to be world-readable whatever the umask here is.
    os.chmod(TARGET, 0o644)
    inspect_image(TARGET)
    print("Wrote %s (%d bytes)" % (TARGET, TARGET.stat().st_size))


if __name__ == "__main__":
    run()
