#!/usr/bin/env python3
"""Entry generator: The One Reply That Ends Any Group-Chat Argument.

The reply does not threaten the next person who types. It reframes the
room instead: the argument already has a witness, and that witness has
a name, a department, and a reaction on record. Denise from Accounting
has read everything, and her thumbs-up means a verdict exists without
her ever joining the thread. Anyone who keeps arguing is now arguing
in front of Accounting, so the sensible move is to stop.

This module validates the fixed line against the bounty gate
(1-280 characters, at most 25 words, one single-spaced ASCII line) and
writes it atomically to ``entry.txt`` in ``$MAKEFUN_OUTPUT_DIR``,
falling back to ``/output`` when that variable is unset.
"""

import os
import sys
import tempfile
from pathlib import Path

ENTRY = "Reminder: this chat still includes Denise from Accounting, who has read everything and just reacted with a thumbs-up."

MIN_CHARS = 1
MAX_CHARS = 280
MAX_WORDS = 25
DEFAULT_DIR = Path("/output")
FILE_NAME = "entry.txt"


def validate(text):
    """Return a list of gate violations; empty means the line passes."""
    problems = []
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        problems.append(
            "character count %d outside %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    words = text.split()
    if len(words) > MAX_WORDS:
        problems.append("word count %d exceeds %d" % (len(words), MAX_WORDS))
    if text != " ".join(words):
        problems.append("line must be single-spaced with no padding or breaks")
    if not text.isascii():
        problems.append("line must be ASCII only")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        problems.append("line must not contain control characters")
    if text and text[-1] not in ".!?":
        problems.append("line must end with sentence punctuation")
    return problems


def output_path():
    """Resolve the destination file from the environment.

    An unset, empty, or whitespace-only MAKEFUN_OUTPUT_DIR all mean
    "not configured" and fall back to /output, rather than writing
    into a directory literally named after stray spaces. A leading
    ``~`` in a configured path is expanded for local runs.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    directory = Path(configured).expanduser() if configured else DEFAULT_DIR
    return directory / FILE_NAME


def write_atomically(target, text):
    """Stage the payload next to the target, then rename it into place."""
    target.parent.mkdir(parents=True, exist_ok=True)
    fd, staging = tempfile.mkstemp(
        dir=str(target.parent), prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(staging, 0o644)
        os.replace(staging, target)
    except BaseException:
        try:
            os.unlink(staging)
        except OSError:
            pass
        raise


def main():
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print("gate check failed: " + problem, file=sys.stderr)
        return 1
    target = output_path()
    write_atomically(target, ENTRY + "\n")
    print(
        "wrote %s (%d characters, %d words)"
        % (target, len(ENTRY), len(ENTRY.split()))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
