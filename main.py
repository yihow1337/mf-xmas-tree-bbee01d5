#!/usr/bin/env python3
"""Write the Christmas tree's one-line complaint to the competition output.

The line lives in entry.txt beside this script. We read it, trim surrounding
whitespace, and write the exact same bytes to <output>/entry.txt every run, so
the program is fully deterministic. The output dir is $MAKEFUN_OUTPUT_DIR, or
/output as a fallback; it is created if missing.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def load_line():
    """Return the complaint, trimmed of surrounding whitespace."""
    with open(os.path.join(HERE, "entry.txt"), encoding="utf-8") as f:
        return f.read().strip()


def main():
    text = load_line()

    # Self-check the competition gate before writing: UTF-8, 1..200 chars,
    # not whitespace-only. Fail loudly rather than emit an invalid artifact.
    assert text, "entry text is empty or whitespace-only"
    assert len(text) <= 200, "entry text exceeds 200 characters (%d)" % len(text)

    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

    sys.stderr.write("wrote %d chars to %s/entry.txt\n" % (len(text), out))


if __name__ == "__main__":
    main()
