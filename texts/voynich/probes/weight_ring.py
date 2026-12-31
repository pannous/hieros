#!/usr/bin/env python3
"""User's weight reading of the f57v innermost ring (line 5): 17 single signs + aiin, read with the outer ring places
(o = 1, s = 12). Doubling row 1 2 4 8 16 and tripling row 1 3 9 appear in order. How often does a shuffle of the same
17 numbers give that, and how often its tighter form (2 4 8 adjacent, 1 first)? Every number 1-15 is a sum of 1 2 4 8,
so only the order can carry evidence.
"rows" (user's wish for more structures of this kind, 2026-12-31): every row of single signs in the book (inner ring, f49v and f66r columns,
f76r edge signs), read with the ring places, against famous number rows, equal steps and rounds; each against the same row stirred.
usage: PYTHONPATH=. python3 weight_ring.py [rows] > weight_ring[_rows].out"""
import random
import sys
from collections import Counter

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

FAMOUS = {"doubling 1 2 4 8 16": DOUBLING, "tripling 1 3 9": TRIPLING, "Fibonacci 1 2 3 5 8 13": (1, 2, 3, 5, 8, 13), "squares 1 4 9 16": (1, 4, 9, 16),
          "triangles 1 3 6 10 15": (1, 3, 6, 10, 15), "odd 1 3 5 7 9": (1, 3, 5, 7, 9), "primes 2 3 5 7 11": (2, 3, 5, 7, 11)}
PLACES = 17
CLOSE = 5  # the first four of a row within this many neighbours
F76R_SIGNS = "s d q o l k r s".split()  # beside the text lines 4 to 37; the ninth and last, s, follows the first eight
ROUND = "p o r y c @140; k s".split()  # the loop read from the f49v column, f and p taken as one sign as at ring place 9


def close(values, row):
    return any(in_order(values[i:i + CLOSE], row[:4]) for i in range(len(values) - CLOSE + 1))


def equal_steps(values):
    """most neighbours that lie the same way apart on the ring"""
    return max(Counter((b - a) % PLACES for a, b in zip(values, values[1:]) if b != a).values())


def repeated_joints(row):
    """neighbours whose pair of signs comes back in the row"""
    pairs = Counter(zip(row, row[1:]))
    return sum(n for n in pairs.values() if n > 1)


def rows():
    from ring_column import COLUMN_SIGNS, F49V_SIGNS, SIGN_RING
    alike = {"p": "f", "sh": "s", "@195;": "r", "@192;": "r"}
    place = {sign: n for n, (sign, _) in enumerate(SIGN_RING[:PLACES], 1)}
    written = {"inner ring": "o v l r m aiin d @170; c f s y l k x l r @171;".split(), "f49v column": F49V_SIGNS,
               "f66r column": [s for s, _ in COLUMN_SIGNS], "f76r edge": [*F76R_SIGNS, "s"]}
    rng = random.Random(SEED)
    for name, row in written.items():
        row = [alike.get(x, x) for x in row]
        values = [place[x] for x in row if x in place]
        tests = {f"{n}, in order": lambda r, v, w=w: in_order(v, w) for n, w in FAMOUS.items()}
        tests |= {f"{n}, first four within {CLOSE}": lambda r, v, w=w: close(v, w) for n, w in FAMOUS.items() if len(w) > 3}
        tests |= {"same step on the ring": lambda r, v: equal_steps(v), "joints that come back": lambda r, v: repeated_joints(r)}
        real = {n: t(row, values) for n, t in tests.items()}
        reached = Counter()
        for _ in range(SHUFFLES // 10):
            r = rng.sample(row, len(row))
            v = [place[x] for x in r if x in place]
            reached.update(n for n, t in tests.items() if t(r, v) >= real[n])
        print(f"\n## {name}: {' '.join(row)}\n   ring places {values}")
        for n in tests:
            if real[n]:
                print(f"   {n:46} {'yes' if real[n] is True else real[n]:>4}   stirred as good {reached[n] / (SHUFFLES // 10):8.3%}")
    column = [alike.get(x, x) for x in F49V_SIGNS]
    loop = [alike.get(x, x) for x in ROUND]
    follows = dict(zip(loop, loop[1:] + loop[:1]))
    kept = [follows.get(a) == b for a, b in zip(column, column[1:])]
    print(f"\nf49v as one loop of eight ({' '.join(loop)}): {sum(kept)} of {len(kept)} steps kept; broken at "
          + ", ".join(f"{a} {b}" for (a, b), k in zip(zip(column, column[1:]), kept) if not k))


def main():
    if "rows" in sys.argv:
        return rows()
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
