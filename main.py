"""Your Pillow Texts You at Midnight.

Writes one short funny line (at most 140 characters, ending
with a period) to /output/entry.txt: the 12 a.m. message from
the thing you sleep on, in the pillow's own long-suffering
voice, with the punchline saved for the end.
"""

import os

# Voice notes: the pillow is intimate, ignored, and keeps
# receipts.  Drafts that lost:
# - "u up? because I am. I am always up. I am a pillow."
# - "Day 412 of being drooled on. We need to talk."
# The winner turns the pillow's one job — holding your head —
# into the complaint, which is the freshest angle of the three,
# and it lands the scrolling jab right at midnight.
LINE = (
    "It's midnight and I've held your head through every bad "
    "decision today, so the least you can do is stop scrolling."
)


def build_entry():
    """Return the pillow's text, newline-terminated."""
    return LINE + "\n"


def main():
    text = build_entry()
    assert 1 <= len(text) <= 140, len(text)
    assert LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
