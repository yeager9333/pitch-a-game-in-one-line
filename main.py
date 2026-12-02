#!/usr/bin/env python3
"""Ship the one-line game pitch as this entry's output.

The pitch lives in entry.txt next to this script. This program reads it,
checks it is a short piece of plain UTF-8 text, and places a byte-identical
copy at $MAKEFUN_OUTPUT_DIR/entry.txt for the judge to read.
"""

import os
import sys
from pathlib import Path

MAX_BYTES = 1024 * 1024


def die(message):
    """Report a problem on stderr and stop with a nonzero exit."""
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def load_pitch(path):
    """Read the pitch file and return its raw bytes, after basic checks."""
    if not path.is_file():
        die(f"missing pitch file: {path}")
    raw = path.read_bytes()
    if not raw:
        die("entry.txt is empty")
    if len(raw) > MAX_BYTES:
        die(f"entry.txt is {len(raw)} bytes, over the 1 MiB limit")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        die("entry.txt is not valid UTF-8 text")
    if not text.strip():
        die("entry.txt holds only whitespace")
    return raw, text


def main():
    here = Path(__file__).resolve().parent
    raw, text = load_pitch(here / "entry.txt")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        die("MAKEFUN_OUTPUT_DIR is not set")
    target = Path(out_dir) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(raw)
    os.chmod(target, 0o644)

    if target.read_bytes() != raw:
        die("copied entry.txt does not match the original byte for byte")
    print(f"wrote {len(raw)} bytes ({len(text)} characters) to {target}")


if __name__ == "__main__":
    main()
