#!/usr/bin/env python3
"""AI Stocks or Bitcoin: One Line, One Year Out — make.fun bounty entry.

Writes one sharp line (180 characters or fewer) calling the next
12 months to /output/entry.txt, where make.fun's program/v1 judge
reads it. Stdlib only; fully deterministic — every run writes the
same bytes.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "AI stocks beat Bitcoin over the next 12 months: BTC needs a new "
    "buyer, AI collects cash rent on every thought the economy outsources."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, len(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
