"""Bitcoin Price Tomorrow: One Number, One Reason.

Call: $44,850 for the Binance BTC/USDT daily close at 00:00 UTC on 7 Dec 2026.

Live facts behind the call (6 Dec ~03:20 UTC): BTC traded near $44,175 on
CoinGecko (+0.62% over 24h) and $44,153.60 on Kraken, whose 24h range ran from
$42,886.80 to $44,281.00 around a $43,027.80 open and a $43,514.41 VWAP. The
5 Dec sweep to $40,702.60 flushed late longs and trapped shorts; the ensuing
+8.8% bounce reclaimed $44,000 and has held above it since. With shorts still
covering into strength, that flow carries the close past the $44,281 high, so
the close lands at $44,850.
"""

import os

ENTRY = (
    "$44,850. BTC reclaimed $44,000 and held above it, and short-covering off "
    "the $40,702 low carries the close past the $44,281 high."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
