#!/usr/bin/env python3
"""Emit the one reply for The One Reply That Ends Any Group-Chat Argument.

The reply works by audience reveal, the one move that stops an argument on
any topic instantly: the chat learns an unexpected witness has been reading
all along. A named person from a named department (Denise from Accounting)
makes the lurker concrete, the deadpan "Reminder:" register plays it as an
official notice, and the final beat -- a silent thumbs-up reaction -- proves
she read everything and passed judgment without typing a word. The program
validates the line against the competition gate (1-280 characters, at most
25 words, one line, plain ASCII) before writing it atomically to the output
directory.
"""

import os
import sys
import tempfile

MAX_CHARS = 280
MAX_WORDS = 25
MIN_CHARS = 1
OUTPUT_FILENAME = "entry.txt"

# The line is built from two beats: the official-sounding reveal of who is
# still in the chat, and the silent reaction that ends the argument. Keeping
# them as separate constants makes the structure explicit and lets render()
# validate the exact joined string submitted.
REVEAL = (
    "Reminder: this chat still includes Denise from Accounting, "
    "who has read everything"
)
REACTION = "and just reacted with a thumbs-up."

ENTRY = REVEAL + " " + REACTION


def validate(text):
    """Return a list of gate violations for a candidate entry line."""
    problems = []

    if not isinstance(text, str):
        return ["entry must be a string"]

    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        problems.append(
            "entry length %d outside gate %d-%d characters"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )

    if len(text.split()) > MAX_WORDS:
        problems.append(
            "entry has %d words, over the %d-word limit"
            % (len(text.split()), MAX_WORDS)
        )

    if text != text.strip():
        problems.append("entry must not have leading or trailing whitespace")

    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")

    if "\t" in text:
        problems.append("entry must not contain tab characters")

    if not text.isascii():
        problems.append("entry must contain only ASCII characters")

    if "  " in text:
        problems.append("entry must not contain double spaces")

    # The reply is a complete notice; a missing final period would read as a
    # draft, and Denise does not react to drafts.
    if text and text[-1] not in ".!?":
        problems.append("entry must end with sentence punctuation")

    return problems


def render():
    """Join the reveal and the reaction, then validate the result.

    Raises ValueError listing every gate violation, so a bad edit to either
    beat fails loudly instead of producing a silent bad entry.
    """
    line = REVEAL + " " + REACTION
    problems = validate(line)
    if problems:
        raise ValueError("; ".join(problems))
    return line


def resolve_output_dir():
    """Honor MAKEFUN_OUTPUT_DIR, falling back to /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return configured
    return "/output"


def write_atomically(directory, filename, content):
    """Write content via a temp file in the same directory, then rename."""
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, filename)

    fd, temp_path = tempfile.mkstemp(
        dir=directory, prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(content)
            handle.flush()
            os.fsync(handle.fileno())
        # mkstemp creates the temp file mode 0600; make it world-readable
        # before the atomic rename so other users (the grader) can read it.
        os.chmod(temp_path, 0o644)
        os.replace(temp_path, target)
    except BaseException:
        try:
            os.unlink(temp_path)
        except OSError:
            pass
        raise

    return target


def main():
    try:
        line = render()
    except ValueError as error:
        print("invalid entry: " + str(error), file=sys.stderr)
        return 1

    output_dir = resolve_output_dir()
    target = write_atomically(output_dir, OUTPUT_FILENAME, line + "\n")
    print(
        "wrote %d characters, %d words to %s"
        % (len(line), len(line.split()), target)
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
