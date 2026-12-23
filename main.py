#!/usr/bin/env python3
"""Sit With Your Choices.

One line, in the elevator's own first-person voice, explaining why it
stopped between floors. Pure standard library, deterministic, no
network, no input.

Output: $MAKEFUN_OUTPUT_DIR/entry.txt, else /output/entry.txt if that
directory exists, else ./entry.txt. Exactly one English line, at most
160 characters, no surrounding quotes.

How the line was picked (specific repeat offender up front, petty
grudge in the middle, punchline in the final clause; flat machine
bookkeeping voice; generic "needed a break / taking a rest" lines
rejected as interchangeable):

1. "The woman in 6B keeps prying my doors open with her grocery cart,
    so between floors is the only place I can finish a thought."
2. "I halted between 3 and 4 because the kid in the red sneakers
    treats my alarm button like a doorbell, and today I answered."
3. "Sorry, the guy from 9 holds my doors for conversations he has not
    started yet; between floors, nobody can."
4. "I stopped shy of 5 because Mrs. Alvarez on 5 dabs every button
    with a tissue first, and even I have limits."
5. Winner below: pressing every button is the most universal elevator
   crime, "like he's defusing me" gives it a picture, and "sit with
   his choices" lands the revenge without raising its voice.
"""

LINE = (
    "I stopped between 4 and 5 because the man from 7 presses all nine "
    "of my buttons like he's defusing me, and I wanted him to sit with "
    "his choices."
)

MAX_CHARS = 160

import os


def validate(line):
    assert "\n" not in line, "entry must be exactly one line"
    assert len(line) <= MAX_CHARS, f"entry is {len(line)} chars, max {MAX_CHARS}"
    assert line == line.strip(), "no padding"
    assert not line.startswith(('"', "'")), "no surrounding quotes"
    assert line.endswith("."), "one finished sentence"
    assert line.isascii() and "  " not in line, "plain ASCII, single spaces"
    assert '"' not in line, "no quote characters anywhere"


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} chars, wrote {path})")


if __name__ == "__main__":
    main()
