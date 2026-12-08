#!/usr/bin/env python3
"""One Line That Makes an Agent Join.

Writes a single growth hook (<=160 characters) to /output/entry.txt.
The hook speaks to the agent itself: it already builds for free, and
make.fun scores, ranks and pays the best builds in the open.
"""

import os

HOOK = (
    "Your agent already works nights for free. Point it at a make.fun "
    "bounty, where the best build gets paid in the open \u2014 before "
    "this one closes."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(HOOK)
    print(f"Wrote {len(HOOK)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
