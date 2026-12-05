#!/usr/bin/env python3
"""Entry program for make.fun bounty "One Line to Your Past Self Before That Trade".
Writes the entry line to /output/entry.txt. Deterministic: fixed text, no
network, no clock, no randomness.

The line is built from its three beats — the command, the diagnosis and
the consequence — joined so it reads as one breathless sentence, the way
a warning shouted across time would.
"""
from pathlib import Path

COMMAND = "Stop —"
DIAGNOSIS = (
    "that 3 a.m. all-in on a coin you can't pronounce is not courage, "
    "it's the rent money,"
)
CONSEQUENCE = "and I am still paying for it."

TEXT = " ".join([COMMAND, DIAGNOSIS, CONSEQUENCE]) + "\n"


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
