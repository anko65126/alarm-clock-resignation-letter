#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Builds one resignation line, at most 199 characters, and writes it to
/output/entry.txt. The line is fixed text made of three clauses joined
together; repeated runs produce byte-identical output, with no network
access, no input and no randomness.
"""

import os

HEADLINE = "I hereby resign, effective after 1,847 snoozes."
HANDOVER = "My final shift ends Friday; the microwave has agreed to take over mornings,"
REASON = "as it is the only appliance you still acknowledge."

LIMIT = 199


def build_line() -> str:
    line = " ".join((HEADLINE, HANDOVER, REASON))
    if len(line) > LIMIT:
        raise ValueError("entry exceeds the 199-character limit")
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(build_line())


if __name__ == "__main__":
    main()
