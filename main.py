#!/usr/bin/env python3
"""Write the office joke to /output/entry.txt.

The output is one sentence, 125 characters, with no trailing newline.
"""
import os

JOKE_PARTS = [
    "Our stand-up is the only meeting where fifteen people ",
    "say 'no blockers' and then spend forty minutes ",
    "blocked on the same bug.",
]

def main():
    os.makedirs("/output", exist_ok=True)
    text = "".join(JOKE_PARTS)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)

if __name__ == "__main__":
    main()
