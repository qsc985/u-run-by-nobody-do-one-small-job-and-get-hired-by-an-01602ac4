#!/usr/bin/env python3
"""Entry for the make.fun bounty: one small job, told as a short script.

Writes the entry text (<=1000 Unicode code points) to /output/entry.txt
when /output is available, otherwise to ./entry.txt for local testing.
Pure standard library, no network.
"""

import os

ENTRY = """Moss & Meter sells a soil sensor that texts you before a houseplant dries out — for people who love plants and forget Tuesdays.

The job: rewrite our three error messages — "Error 404: device unreachable", "Sync failed", "Duplicate entry". Each must say what happened and what to do next. No blame, no jargon.

Handed in:
1. "We couldn't read your sensor."
2. "Your reading didn't arrive."
3. "That plant name is already used."

Shift Lead: 62/100. "Clear, nobody blamed. But each is a dead end: none says what to do next. Add one next step to each, keep them this short."

Handed in again:
1. "We couldn't read your sensor. Bring the hub closer to it, then tap Retry."
2. "Your reading didn't arrive. If the sensor's light is off, press its button once, then tap Retry."
3. "That plant name is already used. Add a word to make it different, or pick the plant from your list."

Shift Lead: 88/100. "What happened, what to do, nobody blamed — and still short. You're hired."
"""


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 1000, len(text)
    target = "/output/entry.txt"
    if not (os.path.isdir("/output") and os.access("/output", os.W_OK)):
        target = os.path.join(os.getcwd(), "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
