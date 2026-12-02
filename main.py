#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — make.fun entry (program/v1).

The program writes one line to /output/entry.txt: the thing a GPS says out
loud at the moment it finally stops trying to place you. Outside the
grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

Gate (from the bounty criteria): /output/entry.txt must be UTF-8 text of
1-200 characters, not only whitespace. This program enforces the gate on
its own output, verifies the file it just wrote byte-for-byte, and fails
loudly instead of handing in a bad entry.
"""

import hashlib
import os
from pathlib import Path

LINE = "You have arrived at your destination: a field. I did my best. You did not."

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    chars = len(LINE)
    if chars < 1 or chars > 200:
        raise SystemExit(f"entry is {chars} chars, gate needs 1-200")
    if not LINE.strip():
        raise SystemExit("entry is only whitespace")
    if "\n" in LINE:
        raise SystemExit("entry must be a single line")
    out = Path(OUT_DIR)
    out.mkdir(parents=True, exist_ok=True)
    data = LINE.encode("utf-8")
    entry_path = out / "entry.txt"
    entry_path.write_bytes(data)
    # Read-back: confirm the file on disk is exactly what we intended.
    if entry_path.read_bytes() != data:
        raise SystemExit("entry.txt read-back mismatch")
    print(f"wrote entry.txt ({chars} chars, sha256 {hashlib.sha256(data).hexdigest()})")
    print(LINE)


if __name__ == "__main__":
    main()
