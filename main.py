"""Funniest one-line excuse for being late (make.fun mini, max 200 chars).

Writes the chosen excuse line to /output/entry.txt, verifying it is a
single line of 1-200 UTF-8 characters before writing anything.
"""

import os
import sys


def _entry_text():
    """Return the chosen excuse line (128 characters, one line)."""
    return (
        "I set three alarms. The first one quit. "
        "The second joined a union. "
        "The third is still in negotiations, "
        "and I am its only member."
    )


def _validate(text):
    """Check the gate: one line, 1-200 chars, not only whitespace."""
    if not text or text != text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    return 1 <= len(text) <= 200


def _write_and_verify(text, path):
    """Write text to path, then read it back and confirm it round-trips."""
    # A trailing newline is written so the file ends cleanly for tools that
    # expect one, but it is not part of the entry: verification strips only
    # that newline back off before comparing, so the entry itself stays one
    # line of exactly the validated text.
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    return written.rstrip("\n") == text


def main():
    """Validate the line, write it, verify the write, report the size."""
    text = _entry_text()
    if not _validate(text):
        print("entry failed validation", file=sys.stderr)
        return 1
    if not _write_and_verify(text, "/output/entry.txt"):
        print("entry write verification failed", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} chars to /output/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
