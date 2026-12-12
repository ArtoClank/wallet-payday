#!/usr/bin/env python3
"""Entry for the make.fun bounty "Your Wallet the Day After Payday".

Writes one honest line (at most 200 characters), in the wallet's own
voice, to /output/entry.txt. An optional first argument overrides the
output path for local testing; the line itself never changes.
"""

import os
import sys

LINE = (
    "Payday made me fat for exactly six hours. Then rent took $612, "
    "Marco finally collected his $47, you called $89 DoorDash sushi "
    "'groceries,' and now I'm $3.86 and lint with pockets."
)


def main() -> None:
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    output_dir = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
