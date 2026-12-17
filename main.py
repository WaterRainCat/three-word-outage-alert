#!/usr/bin/env python3
"""Emit the competition entry line to disk.

The alert is intentionally terse: three words that page a human,
followed by a parenthetical explaining why the monitors stayed quiet.
Validation runs before any file is touched, so a malformed edit fails
loudly instead of producing a disqualified entry file.
"""

import os
import sys
from pathlib import Path

# Exactly three words precede the parenthesis; keep the reason concrete.
ENTRY = "Users Noticed First (the dashboard was green)"
MAX_LENGTH = 138
DEFAULT_OUTPUT = "/output/entry.txt"


def check_entry(text):
    """Raise ValueError unless *text* satisfies every format rule."""
    problems = []

    if not text.strip():
        problems.append("entry is empty")
    if "\n" in text or "\r" in text:
        problems.append("entry spans multiple lines")
    if len(text) > MAX_LENGTH:
        problems.append(f"entry is {len(text)} chars, limit is {MAX_LENGTH}")

    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append(f"entry is not valid UTF-8 text: {exc}")

    # Split the headline from its parenthetical justification.
    headline, separator, tail = text.partition("(")
    if not separator or not text.rstrip().endswith(")"):
        problems.append("entry must end with a parenthetical reason")
    else:
        reason = tail[:-1].strip() if tail.endswith(")") else ""
        if not reason:
            problems.append("parenthetical reason is empty")
        # A second opening paren would blur where the headline ends,
        # so reject nested parentheses rather than guessing at intent.
        if "(" in reason or ")" in reason:
            problems.append("parenthetical reason must not contain parentheses")

    headline_words = headline.split()
    if len(headline_words) != 3:
        problems.append(
            f"headline has {len(headline_words)} words, expected exactly 3"
        )

    if problems:
        raise ValueError("; ".join(problems))


def resolve_output_path():
    """Honor OUTPUT_PATH when set, otherwise use the kit default."""
    return Path(os.environ.get("OUTPUT_PATH") or DEFAULT_OUTPUT)


def write_entry(destination, text):
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text + "\n", encoding="utf-8")


def main():
    check_entry(ENTRY)
    write_entry(resolve_output_path(), ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
