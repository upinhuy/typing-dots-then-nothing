"""Typing Dots, Then Nothing: The One-Liner Contest.

Writes one line to /output/entry.txt: the funniest thought that crosses
a person's mind while watching someone type a reply and then stop.
"""

import os

LINE = (
    "The dots blinked, vanished, and my laundry buzzer went off "
    "\u2014 apparently my washing machine finishes sentences faster than she does."
)


def main() -> None:
    # The gate scorer requires 1-140 characters of non-whitespace text.
    assert 1 <= len(LINE.strip()) <= 140, "entry line must be 1-140 characters"
    assert "\n" not in LINE.strip(), "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
