#!/usr/bin/env python3
"""The One-Line Laugh-Off — make.fun entry program.

Writes the one-liner to /output/entry.txt, where the harness reads it.
Deterministic: the same text on every run. No network, no randomness,
no input files — the line is fixed in this file.
"""

import os

ENTRY = "My dog cracked the treat jar, so I hid the treats in the salad drawer — the safest place in the house, because nobody here opens it, not even the salad."

# Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to 200
# characters, not only white space. Fail loudly here rather than ship an
# invalid entry: the line above is 152 characters, 31 words.
assert 1 <= len(ENTRY) <= 200, "entry outside the 1-200 character gate"
assert ENTRY.strip(), "entry must not be only white space"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
