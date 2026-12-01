#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say.

Writes one short first-person line in the washing machine's voice to
/output/entry.txt (the gate requires UTF-8 text of 1-280 characters)
and prints it to stdout.
"""

import os

ENTRY = "I beep three times when I'm done — not because your laundry's ready, but because after an hour with your gym socks I need a witness."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
