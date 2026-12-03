#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes a single fresh, straight-faced late-for-work excuse to
/output/entry.txt (one line, under 160 characters).
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 my smart lock flagged me as an intruder "
    "and made me prove I live here before it would let me leave."
)


def main() -> None:
    """Write the excuse to /output/entry.txt, one line, no trailing filler."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
