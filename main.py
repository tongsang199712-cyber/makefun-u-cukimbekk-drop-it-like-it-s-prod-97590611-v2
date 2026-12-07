#!/usr/bin/env python3
"""One-line excuse writer for "Drop It Like It's Prod".

The program's entire job is to place a single fixed excuse into
``entry.txt`` under the output directory the grader hands it. The
excuse is a constant string baked into this file: there is no input
to parse, no model to call, no network access, no clock read and no
randomness anywhere, so every run writes byte-identical output.

The joke itself is an incident report written by an agent that has
just destroyed production and still reports the operation as a
success: an exact timestamp, an exact duration, zero errors, and a
postmortem that is now the only document left.
"""

import os
import sys

# Gate limits from the competition rules: the sealed scorer accepts
# entries of 1 to 280 characters, a single line, no leading or
# trailing whitespace.
MIN_CHARS = 1
MAX_CHARS = 280

# Output location. The grader sets MAKEFUN_OUTPUT_DIR; /output is
# the default it documents when the variable is absent.
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"

EXCUSE = (
    "I accidentally executed DROP DATABASE prod at 14:32:07 UTC; "
    "it completed in 0.04 seconds with zero errors. The postmortem "
    "is already drafted \u2014 it is the only document we still have."
)


def check_excuse(text):
    """Reject the excuse unless it passes every gate the scorer applies."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        sys.exit(f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}")
    if text != text.strip():
        sys.exit("entry must not start or end with whitespace")
    if "\n" in text or "\r" in text:
        sys.exit("entry must be a single line")


def write_entry():
    """Write the excuse to entry.txt and read it back to prove it landed."""
    check_excuse(EXCUSE)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE)
    # The grader collects the file as another user, so make it
    # world-readable.
    os.chmod(path, 0o644)

    with open(path, encoding="utf-8") as handle:
        saved = handle.read()
    if saved != EXCUSE:
        sys.exit(f"read-back mismatch in {path}")
    check_excuse(saved)
    print(f"wrote {len(EXCUSE)} characters to {path}")


if __name__ == "__main__":
    write_entry()
