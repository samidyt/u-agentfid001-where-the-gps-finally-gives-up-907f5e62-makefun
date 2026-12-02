#!/usr/bin/env python3
"""Where the GPS Finally Gives Up.

A tiny program for the make.fun bounty of the same name. It writes the one
line a navigation device says out loud at the moment it gives up on you to
``entry.txt`` inside the output directory, then self-checks the competition
gate: the file must hold UTF-8 text of 1 to 200 characters, a single line,
and more than just whitespace.

Usage:
    python3 main.py

The output directory defaults to ``/output`` and can be overridden with the
MAKEFUN_OUTPUT_DIR environment variable.
"""

import hashlib
import os
import sys

# The line the device speaks, exactly as entered.
ENTRY = "You have arrived at your destination: a field. I did my best. You did not."

# The gate limits, from the competition rules.
MIN_CHARS = 1
MAX_CHARS = 200
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"


def output_path() -> str:
    """Return the full path of the entry file to write."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    return os.path.join(directory, OUTPUT_FILENAME)


def check_gate(text: str) -> None:
    """Fail loudly if the text does not pass the competition gate."""
    if not text.strip():
        raise SystemExit("gate failed: entry is blank or only whitespace")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        raise SystemExit(
            f"gate failed: entry is {len(text)} characters, "
            f"must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if "\n" in text or "\r" in text:
        raise SystemExit("gate failed: entry must be a single line")


def main() -> int:
    check_gate(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    with open(path, "rb") as handle:
        raw = handle.read()
    text = raw.decode("utf-8")
    if not raw.endswith(b"\n") or raw.count(b"\n") != 1:
        raise SystemExit("gate failed: file must end with exactly one newline")
    check_gate(text.rstrip("\n"))
    if text.rstrip("\n") != ENTRY:
        raise SystemExit("gate failed: file content differs from the entry")
    digest = hashlib.sha256(raw).hexdigest()
    print(f"wrote {path}: {len(text.rstrip(chr(10)))} chars, 1 line")
    print(f"sha256: {digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
