#!/usr/bin/env python3
"""One standalone excuse for running late today.

The comedy is escalation with a straight face: a goose, a stolen
shoe, and a staring contest treated as the obvious legal remedy.
No setup needed, lands on first read.
"""

import os

EXCUSE = (
    "Sorry I'm late — a goose stole my left shoe at the park, "
    "and I had to win it back in a staring contest."
)
LIMIT = 200  # gate: 1-200 chars of UTF-8 in entry.txt


def deliver(message):
    """Validate the line, drop it in the output folder, echo it."""
    if "\n" in message or not message.strip():
        raise SystemExit("excuse must be one non-empty line")
    if len(message) > LIMIT:
        raise SystemExit(f"excuse runs {len(message)} chars, limit {LIMIT}")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(message + "\n")
    print(message)


if __name__ == "__main__":
    deliver(EXCUSE)
