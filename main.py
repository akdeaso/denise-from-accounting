#!/usr/bin/env python3
"""Write the entry for "The One Reply That Ends Any Group-Chat Argument".

Instead of threatening whoever types next, the reply changes what the
chat already is: a room with a witness in it. Naming Denise, and her
department, turns a vague lurker into someone every reader can picture
sitting through the whole thread. The closing detail carries the turn.
A thumbs-up means she did not merely skim the argument; she reached a
verdict and signalled it without joining in. After that, continuing
means performing for Accounting, so the thread stops on its own.

Running this module checks the line against the competition limits and
then places it, atomically, at ``entry.txt`` inside the directory named
by ``MAKEFUN_OUTPUT_DIR`` (``/output`` when the variable is unset).
"""

from __future__ import annotations

import os
import sys
import tempfile
from pathlib import Path

# The submitted line, kept whole so what is reviewed here is byte for
# byte what lands in entry.txt (plus the trailing newline added below).
LINE = (
    "Reminder: this chat still includes Denise from Accounting, "
    "who has read everything and just reacted with a thumbs-up."
)

CHAR_LIMITS = (1, 280)
WORD_LIMIT = 25
FALLBACK_DIR = Path("/output")
ENTRY_NAME = "entry.txt"


class GateError(ValueError):
    """Raised when the line would fall outside the competition gate."""


def check(line: str) -> None:
    """Reject anything the gate would reject, with a specific reason."""
    low, high = CHAR_LIMITS
    if not low <= len(line) <= high:
        raise GateError(
            f"length {len(line)} is outside {low}-{high} characters"
        )
    words = line.split()
    if len(words) > WORD_LIMIT:
        raise GateError(f"{len(words)} words exceeds the {WORD_LIMIT} cap")
    if line != " ".join(words):
        # One comparison covers stray padding, tabs, line breaks, and
        # doubled spaces: any of them breaks the single-spaced form.
        raise GateError("line must be one line, single-spaced, unpadded")
    if not line.isascii():
        raise GateError("line must be plain ASCII")
    if not line.endswith((".", "!", "?")):
        raise GateError("line must close with sentence punctuation")


def destination() -> Path:
    """Resolve where entry.txt belongs for this run."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    folder = Path(configured) if configured else FALLBACK_DIR
    return folder / ENTRY_NAME


def place(target: Path, payload: str) -> None:
    """Write payload beside the target, then rename it into position.

    The rename is atomic on the same filesystem, so a reader either
    sees the previous entry or the finished one, never a partial file.
    """
    target.parent.mkdir(parents=True, exist_ok=True)
    handle, staging = tempfile.mkstemp(
        dir=target.parent, prefix=".staging-", suffix=".txt"
    )
    try:
        with os.fdopen(handle, "w", encoding="utf-8", newline="\n") as out:
            out.write(payload)
            out.flush()
            os.fsync(out.fileno())
        # mkstemp starts at mode 0600; the grader may run as another
        # user, so widen readability before the file becomes visible.
        os.chmod(staging, 0o644)
        os.replace(staging, target)
    except BaseException:
        Path(staging).unlink(missing_ok=True)
        raise


def main() -> int:
    try:
        check(LINE)
    except GateError as problem:
        print(f"entry rejected: {problem}", file=sys.stderr)
        return 1

    target = destination()
    place(target, LINE + "\n")
    print(f"{len(LINE)} characters, {len(LINE.split())} words -> {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
