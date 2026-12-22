#!/usr/bin/env python3
"""Chance test of the f67r1 ring read as the Syriac-Arabic / Hebrew months (months.md): fit of each ring label to its
month (name_search score under our key), mean over the ring, against every rotation/reflection and random orders."""
import random
import statistics

import name_search

SEED, RANDOM_ORDERS = 1, 20000
# ring labels 1..12 (months.md) and the month each is paired with there
RING = ["otaldy", "otoky", "seeaiir", "ykees ary", "sosaiir", "oteey dar", "yto daiir", "sheosam", "ykeeody",
        "okeol sal", "okeey sar", "dalary"]
MONTHS = [("ab", "av"), ("tammuz",), ("haziran", "sivan"), ("ayyar", "iyyar"), ("nisan",), ("adhar", "adar"),
          ("shubat", "shevat"), ("kanun", "tevet"), ("kanun", "kislev"), ("tishrin", "cheshvan"),
          ("tishrin", "tishrei"), ("aylul", "elul")]


def fit_table():
    readings = [name_search.readings(tuple(label.split())) for label in RING]
    return [[max(name_search.score(name_search.spelled_segments(f), r) for f in MONTHS[m] for r in readings[i])
             for m in range(len(MONTHS))] for i in range(len(RING))]


def main():
    table, n = fit_table(), len(RING)
    mean = lambda order: sum(table[i][order[i]] for i in range(n)) / n
    alignments = {(d, s): mean([(s + d * i) % n for i in range(n)]) for d in (1, -1) for s in range(n)}
    own = alignments[(1, 0)]
    print(f"months.md alignment: mean fit {own:.3f}, rank {sorted(alignments.values(), reverse=True).index(own) + 1}"
          f" of {len(alignments)} rotations/reflections")
    for (d, s), v in sorted(alignments.items(), key=lambda x: -x[1])[:5]:
        print(f"  {'clockwise' if d == 1 else 'reversed'} shift {s}: {v:.3f}")
    rng = random.Random(SEED)
    orders = [mean(rng.sample(range(n), n)) for _ in range(RANDOM_ORDERS)]
    print(f"random orders: mean {statistics.mean(orders):.3f}, share ≥ months.md {sum(x >= own for x in orders) / len(orders):.3f}")
    for i in range(n):
        print(f"  {RING[i]} ~ {'/'.join(MONTHS[i])}: {table[i][i]:.2f}")


if __name__ == "__main__":
    main()
