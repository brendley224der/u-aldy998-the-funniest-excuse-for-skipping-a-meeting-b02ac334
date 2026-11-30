#!/usr/bin/env python3
"""Entry for make.fun bounty u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334.

Writes a single line - the funniest excuse for skipping a meeting - to
/output/entry.txt. Pure Python standard library only; deterministic.
"""

import os

EXCUSE = (
    "Sorry, I'll miss this one \u2014 my washing machine is on its final spin, "
    "and it's the only meeting today that actually ends on time."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
