"""BTC Tomorrow entry: one sharp one-line BTC/USD close call.

Fresh market read, 11 Dec 2026 ~07:43 WIB (00:43 UTC):
- Binance BTC/USDT $47,136.97 (Finnhub); CoinGecko ~$47,112.
- 10 Dec daily: open $50,431.94, high $50,434.99, low $47,505.40,
  close $48,272.56 -- a -5.7% flush from the 9 Dec close of $50,433.05.
- Intraday low so far $46,693; the $50,400 area rejected twice.

Thesis: oversold bounce. Dip buyers defend the $46,700 low and the
close tomorrow recovers part of the flush, to $48,850. The sentence
below is assembled from its named parts so the level, the defended
floor and the catalyst each stay explicit and checkable.
"""

import os

# Tomorrow's close call, in whole dollars.
TARGET_CLOSE_USD = 48850
# Intraday low buyers are defending after the flush.
DEFENDED_LOW_USD = 46700
# Prior high that rejected twice and set off the flush.
REJECTION_HIGH_USD = 50400


def compose_call(target, floor, rejection):
    """Build the single-sentence call from its price parts."""
    return (
        "Bitcoin closes tomorrow at ${target:,} as dip buyers defend "
        "the ${floor:,} low after the flush from the ${rejection:,} "
        "rejection.".format(target=target, floor=floor, rejection=rejection)
    )


def emit_entry(text):
    """Write the call to the grader's output file, nothing else."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


def main():
    emit_entry(compose_call(TARGET_CLOSE_USD, DEFENDED_LOW_USD, REJECTION_HIGH_USD))


if __name__ == "__main__":
    main()
