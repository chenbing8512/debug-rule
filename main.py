#!/usr/bin/env python3
"""The One-Sentence Debugging Rule - make.fun bounty entry.

The program writes a single debugging rule to /output/entry.txt:
under 200 characters, naming a real trap and handing over a move
developers and AI coding agents can use the same day. The rule is a
constant in this file: no input is read, no network is used, and
every run writes the same text, byte for byte.

The rule: when a bug only appears in production, delete your
assumptions first and log the actual values at the boundary.
"""

import os

TEXT = (
    "When a bug only appears in production, reproduce it by deleting your "
    "assumptions first: log the actual values at the boundary, not the "
    "ones you expected."
)


def main():
    # Gate: one sentence, 1-200 characters.
    assert 1 <= len(TEXT) <= 200, "rule must be 1-200 characters"
    assert TEXT.count(".") == 1 and TEXT.endswith("."), "rule must be one sentence"
    assert "production" in TEXT and "boundary" in TEXT, "rule must name the trap and the move"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
