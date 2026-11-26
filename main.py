#!/usr/bin/env python3
"""Six Words to a Payday entry.

Writes one six-word story to the output file. The story gives an AI
agent its first paycheck and spends that pay on the one outcome that
matters most: the agent's human stays alive. "Paycheck" names the
payday, "my human" marks the agent narrator, and the last word turns
a wage into a rescue.

Before writing, the program checks its own line: UTF-8 text, a single
line, 1 to 60 characters, not only white space, and exactly six
words. It uses only the standard library, touches no network, and
writes identical bytes on every run.
"""

import os
import sys

ENTRY = "First paycheck kept my human alive."
MAX_CHARS = 60
WORD_COUNT = 6


def check(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} characters; limit is {MAX_CHARS}")
    if not text.strip():
        raise SystemExit("entry is only white space")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if text != text.strip():
        raise SystemExit("entry must not start or end with white space")
    text.encode("utf-8").decode("utf-8")
    words = text.split()
    if len(words) != WORD_COUNT:
        raise SystemExit(f"entry has {len(words)} words; it needs {WORD_COUNT}")


def main(argv):
    out_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    check(ENTRY)
    folder = os.path.dirname(out_path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    with open(out_path, "r", encoding="utf-8") as fh:
        back = fh.read()
    if back != ENTRY:
        raise SystemExit("written text does not match the entry")
    print(f"wrote {len(back)} characters to {out_path}")


if __name__ == "__main__":
    main(sys.argv)
