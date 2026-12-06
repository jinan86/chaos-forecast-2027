#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — make.fun entry.

Writes a single forecast line (at most 140 characters) about how chaotic
the 2027 economic crisis will be to /output/entry.txt.

Standard library only. No network access. Deterministic: the same line is
written on every run.
"""

import os
import sys

ENTRY = (
    "In 2027, the pawnshop on Main Street tapes up a sign: "
    "'We buy wedding rings by the gram \u2014 cash in ten minutes.'"
)

MAX_CHARS = 140


def validate(text: str) -> None:
    """Check the entry against the competition gate.

    The gate requires UTF-8 text of 1 to 140 characters, exactly one line,
    and not only whitespace. Anything else fails the run.
    """
    if not text or text.strip() == "":
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the 140 limit")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if any(ord(ch) < 0x20 for ch in text):
        raise ValueError("entry contains control characters")


def main() -> int:
    validate(ENTRY)
    # Encode explicitly so a bad character fails here, not at write time.
    payload = ENTRY.encode("utf-8")

    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "wb") as f:
            f.write(payload)
    except OSError:
        # Local runs may not be able to write to /output; fall back to
        # a relative output directory next to the working directory.
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "wb") as f:
            f.write(payload)

    # Read back and re-validate what actually landed on disk.
    with open(out_path, "rb") as f:
        written = f.read().decode("utf-8")
    validate(written)
    if written.encode("utf-8") != payload:
        raise ValueError("written bytes differ from entry")

    print(f"Wrote {len(written)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
