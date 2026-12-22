"""Entry for 'One Line: The Christmas Tree's Complaint on Christmas Morning'.

Writes one line, at most 200 characters, spoken by the Christmas tree
itself on Christmas morning, to $MAKEFUN_OUTPUT_DIR/entry.txt (falling
back to /output/entry.txt, per the bounty rules). Standard library
only, deterministic.
"""

import os
import sys

ENTRY = (
    "My top branch snapped under the star on December 3. You've "
    "straightened the star every morning since, then hung two more "
    "ornaments under it. It isn't leaning. It's unsupported."
)

MAX_CHARS = 200


def validate(text):
    if not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds %d characters" % MAX_CHARS)
    return text


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
