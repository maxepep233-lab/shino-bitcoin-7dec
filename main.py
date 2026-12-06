#!/usr/bin/env python3
"""Bitcoin closing price on 7 December 2026 — make.fun entry.

Prints exactly two lines: the price call and one sentence of reasoning.
Deterministic, standard library only; no network, no randomness.
"""

PRICE = "$43,700"

REASON = "After $3.91B in liquidations flushed leveraged longs, the $40,832 low holds and a bounce off an oversold daily RSI of 11.4 carries Bitcoin to a $43,700 close, still under the $45,500 December 4 close while Monday ETF outflows extend December 3's $715.6M of selling."


def main():
    print(PRICE)
    print(REASON)


if __name__ == "__main__":
    main()
