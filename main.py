"""Prediction: Solana's lowest price in the next 24 hours -- make.fun entry.

A program whose output is one short line: a single predicted lowest SOL
price in USD for the next 24 hours, followed by a few words on why.

Method (reproducible, computed from real market data at build time):
    CoinGecko hourly SOL/USD candles, fetched 2026-12-08T14:51Z:
      now         $59.27
      24h low     $58.98
      24h high    $61.37   (24h range $2.39)
      48h high    $62.80
    SOL slid 5.6% from its 48h high and sits a hair above its 24h low, so
    the call is a half-range extension below the 24h low:
      predicted low = 24h low - 0.5 * (24h high - 24h low)
                    = 58.98 - 0.5 * 2.39 = 57.785 -> $57.79
    The program is deterministic: it writes the line below, no network,
    no randomness, no clock reads. The number was fixed at build time from
    the data above; the program just publishes it.

Usage:
    python3 main.py                 # writes to /output/entry.txt
    OUTPUT_DIR=/tmp/out python3 main.py
"""

import os
import sys

# The entry: one exact number, one concrete reason (two real levels).
ENTRY = (
    "$57.79: SOL's lowest in the next 24 hours, breaking the $58.98 "
    "floor as the slide from $62.80 keeps running."
)

MAX_CHARS = 180


def validate(text):
    """Check the entry against the competition gate.

    The gate requires UTF-8 text of 1 to 180 characters, not only white
    space, on a single line.
    """
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds %d characters" % MAX_CHARS)
    text.encode("utf-8")
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = validate(ENTRY)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    print("wrote %s (%d chars)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
