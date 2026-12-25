#!/usr/bin/env python3
"""User's weight reading of the f57v innermost ring (line 5): 17 single signs + aiin, read with the outer ring places
(o = 1, s = 12). Doubling row 1 2 4 8 16 and tripling row 1 3 9 appear in order. How often does a shuffle of the same
17 numbers give that, and how often its tighter form (2 4 8 adjacent, 1 first)? Every number 1-15 is a sum of 1 2 4 8,
so only the order can carry evidence."""
import random

RING = [1, 5, 2, 4, 8, 3, 13, 16, 9, 12, 15, 2, 7, 6, 2, 4, 14]   # aiin left out
DOUBLING, TRIPLING, PARTIAL_SUMS = (1, 2, 4, 8, 16), (1, 3, 9), (1, 3, 7, 15)
SHUFFLES, SEED = 200_000, 17


def in_order(values, row):
    """row appears as a subsequence (first occurrences may be skipped: any matching occurrence counts)"""
    at = 0
    for v in values:
        if at < len(row) and v == row[at]:
            at += 1
    return at == len(row)


def adjacent(values, run):
    return any(tuple(values[i:i + len(run)]) == run for i in range(len(values) - len(run) + 1))


TESTS = {"doubling 1 2 4 8 16 in order": lambda v: in_order(v, DOUBLING),
         "tripling 1 3 9 in order": lambda v: in_order(v, TRIPLING),
         "both rows in order": lambda v: in_order(v, DOUBLING) and in_order(v, TRIPLING),
         "both, and 2 4 8 side by side": lambda v: in_order(v, DOUBLING) and in_order(v, TRIPLING) and adjacent(v, (2, 4, 8)),
         "partial sums 1 3 7 15 in order": lambda v: in_order(v, PARTIAL_SUMS),
         "1 first": lambda v: v[0] == 1}


def main():
    rng = random.Random(SEED)
    counts = dict.fromkeys(TESTS, 0)
    for _ in range(SHUFFLES):
        v = rng.sample(RING, len(RING))
        for name, test in TESTS.items():
            counts[name] += test(v)
    for name, test in TESTS.items():
        share = counts[name] / SHUFFLES
        print(f"{name:34} ring: {'yes' if test(RING) else 'no ':3}  shuffles: {100 * share:6.2f} %  (1 in {1 / share if share else float('inf'):.0f})")


if __name__ == "__main__":
    main()
