#!/usr/bin/env python3
"""One-line product review of being human, hotel-review angle."""

import os
import sys

REVIEW = (
    "Arrived naked, illiterate, and screaming; front desk had no manual, "
    "even water costs extra, and checkout is a surprise: ★★★☆☆"
)


def main() -> None:
    assert 1 <= len(REVIEW) <= 180
    assert len(REVIEW.split()) <= 25
    destination = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(destination))
    os.makedirs(parent, exist_ok=True)
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
