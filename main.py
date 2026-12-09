#!/usr/bin/env python3
"""Prediction: Solana's lowest price in the next 24 hours.

Writes one deterministic line to /output/entry.txt and prints the
exact same line to stdout. No network, no randomness, no clock:
the prediction is fixed at build time so both grading runs are
byte-identical.
"""

import os
import sys

# One exact call, grounded in CoinGecko data read 2026-12-09 ~07:22 WIB:
# SOL $59.93, 24h range $58.63-$61.09, +1.22%.
# $58.20 is a bold, checkable call: a fresh 24h low just under the
# $58.63 floor, with the $61 rejection as the concrete trigger.
PREDICTION = "$58.20 - SOL breaks below the $58.63 24h low as the bounce off $61 fades."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PREDICTION)
    sys.stdout.write(PREDICTION)


if __name__ == "__main__":
    main()
