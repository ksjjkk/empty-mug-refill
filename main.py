#!/usr/bin/env python3
"""Empty Mug, 3 PM: The Refill Text.

Writes one text message to /output/entry.txt, in plain English, within
make.fun's 159-character cap. The grader reads /output/entry.txt,
so the file holds exactly the message, with no trailing newline.
The message is a text from an empty coffee mug to its owner at 3 PM,
begging for a refill: funny, clean, with the mug's own personality,
right in the middle of everyday office humor. The line is 114
characters, verified against the 159-character cap.
"""

import os

LINE = "It's 3 PM. I'm empty, you're yawning, and the kettle is right there. One refill and we both survive the afternoon."
# 114 characters, 45 to spare under the 159 cap.

MAX_CHARS = 159


def main() -> None:
    # The grader runs this as: python3 -P -s /bot/main.py (Python 3.13),
    # so this file imports only the standard library.
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"line is {len(LINE)} chars, outside the 1-159 range"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
