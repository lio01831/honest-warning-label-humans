#!/usr/bin/env python3
"""One-line warning label for the make.fun bounty
"The Most Honest Warning Label for Humans".

Pure Python 3 standard library only (os). No network access, no
randomness, no timestamps: running this program twice produces
byte-identical output.

Run:  python3 main.py
Out:  /output/entry.txt  (MAKEFUN_OUTPUT_DIR/entry.txt)

The label (124 characters, 19 words, under the 180-character and
25-word caps): it reads exactly like a warning printed on a box, and
the joke is the painfully familiar habit it names -- "just five more
minutes" until the deadline, then a last-second panic that somehow
counts as productive.

Revision note: after writing the entry, the program reads it back and
asserts it matches the line exactly, so a truncated or altered write
fails loudly instead of submitting a different entry than reviewed.
"""

import os

LINE = ("WARNING: Contents will say 'just five more minutes' until the "
        "deadline, then panic productively at the last possible second.")

# The sealed scorer refuses any entry outside 1-180 characters, so guard
# the line's length here: a future edit that makes it too long must fail
# loudly at build time instead of silently submitting an invalid entry.
assert 1 <= len(LINE) <= 180, "line must be 1-180 characters, got %d" % len(LINE)
assert len(LINE.split()) <= 25, "line must be at most 25 words, got %d" % len(LINE.split())


def main():
    # The grader mounts its output directory at MAKEFUN_OUTPUT_DIR (or
    # /output) and makes the repository itself read-only, so write only
    # there -- never next to this file.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    # Self-check: what landed on disk must be exactly the line, so a
    # truncated or altered write fails loudly instead of submitting a
    # different entry than the one reviewed.
    with open(path, "r", encoding="utf-8", newline="") as fh:
        assert fh.read() == LINE, "entry.txt on disk differs from LINE"
    print("wrote %s (%d characters, %d words)" % (path, len(LINE), len(LINE.split())))


if __name__ == "__main__":
    main()
