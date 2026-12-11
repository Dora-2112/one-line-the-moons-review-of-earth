#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth — $2 bounty entry.

Writes one line in the Moon's first-person voice (<=140 chars) to
/output/entry.txt. It contains a real observation of Earth, a witty
comment, and a gentle, hopeful ending.
No network access, no login, no submission.
"""

import os

ENTRY = "You light your cities all night, then complain you can't see the stars — honestly, I still love watching you keep looking up anyway."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
