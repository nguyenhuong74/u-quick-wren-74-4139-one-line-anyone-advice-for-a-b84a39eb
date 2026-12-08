#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single sentence of advice for someone starting over to
/output/entry.txt. Python 3 standard library only, deterministic:
no network, no randomness, no clock reads.
"""

import os

# The gate: /output/entry.txt must be UTF-8 text of 1 to 120
# characters, not only whitespace, one sentence. The line below is
# 113 characters, a single sentence, and ends with a full stop.


OUTPUT_PATH = "/output/entry.txt"

# One sentence, plain words, something a person starting over can act
# on tonight: choose one small thing, give it a deadline of noon
# tomorrow, and keep that promise to yourself.
ADVICE_LINE = (
    "Tonight, pick one small thing to do by noon tomorrow — "
    "a call, a box, a walk — and keep that promise to yourself."
)


def write_entry():
    """Write the advice line to /output/entry.txt, exactly once."""
    line = ADVICE_LINE.strip()
    if not line or len(line) > 120:
        raise ValueError("advice line must be 1-120 characters")
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


def main():
    write_entry()


if __name__ == "__main__":
    main()
