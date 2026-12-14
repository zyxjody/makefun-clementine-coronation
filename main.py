#!/usr/bin/env python3
"""Emit the tiny-holiday entry stored beside this program.

The bounty gate wants /output/entry.txt to be UTF-8 text of 1 to 140
characters, not only white space. This program checks the stored line
against that gate, then writes it out byte for byte, so two runs in the
grader produce identical output.
"""

import os
import sys
from pathlib import Path

ENTRY_LIMIT = 140


def load_entry(source):
    entry = source.read_text(encoding="utf-8")
    if not 1 <= len(entry) <= ENTRY_LIMIT or not entry.strip():
        raise ValueError("entry.txt must hold 1 to 140 characters of text")
    if "\n" in entry.strip():
        raise ValueError("entry.txt must hold one line")
    if entry != entry.strip():
        # Leading or trailing whitespace would pad the judged text and
        # waste characters against the 140-character gate.
        raise ValueError("entry.txt must not pad the line with whitespace")
    return entry


def destination():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        folder = Path(configured)
    elif Path("/output").is_dir():
        folder = Path("/output")
    else:
        folder = Path.cwd() / "output"
    return folder / "entry.txt"


def main():
    source = Path(__file__).resolve().parent / "entry.txt"
    try:
        entry = load_entry(source)
    except (OSError, UnicodeDecodeError, ValueError) as problem:
        print(f"cannot emit entry: {problem}", file=sys.stderr)
        return 1
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(entry, encoding="utf-8", newline="")
    # The grader may read /output as a different user; keep it readable.
    os.chmod(target, 0o644)
    print(entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
