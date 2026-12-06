#!/usr/bin/env python3
"""Bitcoin closing price on 7 December 2026 — make.fun entry.

One exact price call plus one sentence of reasoning. Deterministic,
standard library only, no network access, no randomness.
"""

import os

ENTRY_LINES = [
    "$46,600",
    "After $3.91B in liquidations flushed leveraged longs off an oversold daily RSI of 11.4, Bitcoin reclaimed the $45,500 December 4 close from the $40,832 low and the bounce extends into Monday for a $46,600 close, just above the $46,063 live price.",
]


def main():
    for line in ENTRY_LINES:
        print(line)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(ENTRY_LINES) + "\n")


if __name__ == "__main__":
    main()
