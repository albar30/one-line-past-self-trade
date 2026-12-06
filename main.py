#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes exactly one line to /output/entry.txt: the warning this trader
wishes they could send back to themself, moments before aping 2 ETH
into a frog coin at 3 a.m. — the trade they would undo.
"""

import os

# The trade: 2 ETH aped into a frog coin at 3 a.m., dev rugged six
# hours later. The line is one literal so what the judge reads is
# exactly what is written here — no joins, no formatting surprises.
LINE = "Past me: do NOT ape 2 ETH into that frog coin at 3 a.m. — the dev rugs in six hours and your rent money becomes a screenshot you'll stare at every first of the month."


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry length {len(text)} out of 1-280 range")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Verify the write round-trips byte for byte: the gate reads this file.
    with open(path, encoding="utf-8") as f:
        if f.read() != text:
            raise ValueError("entry.txt does not match the line")


if __name__ == "__main__":
    main()
