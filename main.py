#!/usr/bin/env python3
"""Alarm clock's 5 AM wake-up line.

Writes one line in the voice of an alarm clock to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR, then OUTPUT_DIR, then /output).
"""

import os

LINE = (
    "5 AM. I've rung a thousand mornings and you still hit snooze like "
    "it's a slot machine. Get up \u2014 even I'm sick of my own voice."
)


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
