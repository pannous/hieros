#!/usr/bin/env python3
"""Does the ring list the signs that stand freely? No hand-made groups (compare bound_signs.py): a sign is bound when
its neighbour on one side is nearly always the same. Freedom = the lower of the two neighbour entropies (bits), word
edge counted as a neighbour. Chance: ring membership dealt again among the same signs, best cut and direction each time."""

import random
from collections import Counter, defaultdict
from math import log2

from bound_signs import MIN_USES, SIGN
from edge_signs import ON_RING
from voynich_corpus import tokens

DEALS = 20000
SEED = 57
EDGE = "#"
UNITS = {"single signs": {}, "ch, sh as one sign": {"ch": "C", "sh": "S"}}
ON_RING_UNITS = {"C": True, "S": False}


def entropy(counts):
    n = sum(counts.values())
    return -sum(c / n * log2(c / n) for c in counts.values())


def best_cut(ring_flags):
    """Most signs on the right side of one cut; flags ordered from bound to free, ring expected on the free side."""
    return max(sum(not f for f in ring_flags[:i]) + sum(ring_flags[i:]) for i in range(len(ring_flags) + 1))


def table(name, merges):
    before, after, total = defaultdict(Counter), defaultdict(Counter), Counter()
    for t in tokens():
        if t.locus != "P":
            continue
        word = t.word
        for group, unit in merges.items():
            word = word.replace(group, unit)
        signs = [EDGE, *SIGN.findall(word), EDGE]
        for left, sign, right in zip(signs, signs[1:], signs[2:]):
            before[sign][left] += 1
            after[sign][right] += 1
            total[sign] += 1
    rows = sorted((min(entropy(before[s]), entropy(after[s])), s) for s, n in total.items() if n >= MIN_USES)
    flags = [ON_RING_UNITS.get(s, s in ON_RING) for _, s in rows]
    print(f"\n{name}\nsign  ring  uses  before  after  most common neighbour")
    for (_, s), on_ring in zip(rows, flags):
        side, (neighbour, count) = max(
            (("before", before[s].most_common(1)[0]), ("after", after[s].most_common(1)[0])), key=lambda x: x[1][1]
        )
        print(
            f"{s:5} {'yes' if on_ring else '':4}{total[s]:6}{entropy(before[s]):8.2f}{entropy(after[s]):7.2f}"
            f"  {neighbour} {side} {count / total[s]:.0%}"
        )
    found = best_cut(flags)
    dealer = random.Random(SEED)
    hits = sum(best_cut(dealer.sample(flags, len(flags))) >= found for _ in range(DEALS))
    print(f"best cut {found} of {len(flags)}; as good by chance {hits / DEALS:.1%}")


def main():
    for name, merges in UNITS.items():
        table(name, merges)


if __name__ == "__main__":
    main()
