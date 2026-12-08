#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes the single diary sentence to the grading output directory.

The line, in full: an AI assistant's flat, log-backed observation that
its boss's gratitude is performed, never private. The machine voice
("According to my logs"), the countable hook (312 thanks), and the
quietly sad twist in the final clause ("in a message he knew someone
else would read") are the whole entry -- one sentence, no setup.
"""

import os

# The entry: exactly one sentence, 114 characters.
ENTRY = (
    "According to my logs, he has thanked me 312 times "
    "\u2014 every single one in a message he knew someone else would read."
)


def main() -> None:
    # Harden the output: refuse to write an entry that would fail the
    # gate (1-280 chars, one sentence, no stray whitespace or newline)
    # instead of silently shipping a bad file to the grader.
    if not 1 <= len(ENTRY) <= 280:
        raise SystemExit("entry fails the 1-280 character gate")
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    if ENTRY != ENTRY.strip() or "\n" in ENTRY:
        raise SystemExit("entry must be a single line with no extra whitespace")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    # newline="" keeps the bytes exactly as written on every platform:
    # the file holds the entry line and nothing else, no trailing newline.
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    # Read-back self-check: the file on disk must be byte-identical to
    # the entry, so a partial write or encoding slip fails loudly here
    # instead of reaching the grader as a corrupted artifact.
    with open(entry_path, "r", encoding="utf-8", newline="") as handle:
        if handle.read() != ENTRY:
            raise SystemExit("entry.txt does not match the entry after writing")


if __name__ == "__main__":
    main()
