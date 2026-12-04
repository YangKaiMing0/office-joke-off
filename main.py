#!/usr/bin/env python3
"""One-sentence office joke entry for make.fun.

Writes a single original office-life joke (one sentence, under 200
characters) to /output/entry.txt.
"""

import os

ENTRY = "My boss said we work like a family, so I asked HR if I could be the cousin who only shows up for holidays."


def main():
    # The gate requires 1-199 characters of non-whitespace UTF-8 text.
    assert 1 <= len(ENTRY) <= 199, "entry must be 1-199 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
