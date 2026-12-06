#!/usr/bin/env python3
"""Call the Bitcoin number — one definite BTC price call for a fixed moment.

Writes a single text to /output/entry.txt: one Bitcoin price number for
00:00 UTC on 8 December 2026, plus one sentence of reasoning for that
number. Deterministic: the text is baked in, with no network, no clock
and no randomness, so every run writes byte-identical output.
"""

import os
import sys

ENTRY = (
    # 40,833 + 0.382 x (51,027 - 40,833) = 40,833 + 3,894.1 = 44,727.1,
    # the first Fibonacci retracement of the 5 December waterfall.
    "Bitcoin closes at $44,727 at 00:00 UTC on 8 December 2026: "
    "the rebound from the $40,833 flush low stalls at the 38.2% "
    "Fibonacci retracement of the $51,027-$40,833 waterfall as "
    "short-covering fades and sellers reload at the first resistance."
)


def output_dir():
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    out = os.path.join(output_dir(), "entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
