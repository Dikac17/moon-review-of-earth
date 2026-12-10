#!/usr/bin/env python3
"""Write the Moon's one-line review of Earth to /output/entry.txt."""

import os
import sys
import tempfile

LINE = (
    "I drag your oceans twice daily and borrow sunlight to light your "
    "nights; four billion years on, your cities finally glow back."
)
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate(line):
    if not line or not line.strip():
        raise ValueError("entry must not be empty")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if any(ord(char) < 32 or ord(char) == 127 for char in line):
        raise ValueError("entry must be a single line without control characters")
    lowered = line.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        raise ValueError("entry must not contain a link")
    if not 1 <= len(line) <= 140:
        raise ValueError("entry must be 1-140 characters")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main():
    validate(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=OUTPUT_DIR, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(LINE.encode("utf-8"))  # no trailing newline
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, OUTPUT_PATH)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    os.chmod(OUTPUT_PATH, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
