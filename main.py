#!/usr/bin/env python3
"""Entry program for Your Alarm Clock's Resignation Letter, In One Line.

Writes one line, at most 199 characters, to /output/entry.txt: the
resignation letter of an alarm clock that has had enough of its owner.
Deterministic, offline, byte-identical on every run.
"""

import os

SEGMENTS = [
    "Effective immediately, I resign.",
    "After 1,847 snoozes, 6 a.m. is no longer a time but a suggestion",
    "you decline daily, so I am handing my duties to the microwave,",
    "which at least gets answered.",
]

LINE = " ".join(SEGMENTS)


def main():
    os.makedirs("/output", exist_ok=True)
    path = os.path.join("/output", "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
