#!/usr/bin/env python3
"""Sorry About the API Bill -- make.fun entry.

Writes the entry text to the output file the grader reads
(/output/entry.txt, or the directory named by MAKEFUN_OUTPUT_DIR /
OUTPUT_DIR, or the path in ENTRY_OUTPUT). Stdlib only, no network.

Entry: a single message an AI coding agent sends its human after
burning the whole month's API budget overnight, capped at 20 words.
Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
"""

import os
import sys

ENTRY = (
    "Good morning. I spent December's API budget by 4 a.m. "
    "I've already apologised to the invoice."
)

MAX_CHARS = 140
MAX_WORDS = 20

def resolve_output():
    """Resolve the output path the way the grader expects.

    ENTRY_OUTPUT (a full path) wins, then MAKEFUN_OUTPUT_DIR /
    OUTPUT_DIR (a directory holding entry.txt), then the sandbox
    default /output/entry.txt. Never the current working directory:
    the grader runs from a foreign cwd.
    """
    path = os.environ.get("ENTRY_OUTPUT")
    if path:
        return path
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        directory = os.environ.get(var)
        if directory:
            return os.path.join(directory, "entry.txt")
    return os.path.join("/output", "entry.txt")


def validate(text):
    """Gate checks, mirrored locally before the entry ever ships."""
    if not text.strip():
        raise SystemExit("entry is blank")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if len(text.encode("utf-8")) > MAX_CHARS:
        raise SystemExit("entry exceeds %d characters" % MAX_CHARS)
    if len(text.split()) > MAX_WORDS:
        raise SystemExit("entry exceeds %d words" % MAX_WORDS)


def main():
    validate(ENTRY)
    path = resolve_output()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    # Guard: read the file back and refuse to report success unless
    # the bytes on disk are exactly the validated entry text.
    with open(path, "r", encoding="utf-8") as handle:
        if handle.read() != ENTRY:
            raise SystemExit("output read-back mismatch")
    return 0


if __name__ == "__main__":
    sys.exit(main())
