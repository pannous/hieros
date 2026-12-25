#!/usr/bin/env python3
"""Is a known list of 17 names written in an f57v ring? Read without sound values: only the pattern is compared,
which items share their first sign, which share their last sign, and which are longer (rank order of lengths).
Every run of 17 neighbouring words of a ring (going round, both directions) is matched against each list; the best run
is compared with the best run found when the list is shuffled (so the search over runs is paid for)."""
import random
import sys
from itertools import combinations

from f57v_alignments import SIGN, diagram_words

LISTS = {
    "Greek letter names (alpha..rho)": "alpha beta gamma delta epsilon zeta eta theta iota kappa lambda mu nu xi omicron pi rho",
    "Latin letter names (Isidore's 17)": "a be ce de e ef ge i el em en o pe er es te u",
    "works of the flesh, Gal 5:19-21 (Clementine Vulgate)": "fornicatio immunditia impudicitia luxuria idolorum veneficia "
    "inimicitiae contentiones aemulationes irae rixae dissensiones sectae invidiae homicidia ebrietates comessationes",
}
RINGS = (2, 4, 5)
SIZE, SHUFFLES, SEED, SHOWN = 17, 300, 1, 3


def features(units):
    """per pair: same first unit, same last unit, which is longer"""
    out = []
    for a, b in combinations(units, 2):
        out.append((a[0] == b[0], a[-1] == b[-1], (len(a) > len(b)) - (len(a) < len(b))))
    return out


def agreement(f, g):
    first = sum(x[0] == y[0] for x, y in zip(f, g))
    last = sum(x[1] == y[1] for x, y in zip(f, g))
    longer = sum(x[2] * y[2] for x, y in zip(f, g))
    return (first + last + longer) / len(f)


def runs(words):
    doubled = words + words
    for direction in (1, -1):
        seq = doubled if direction == 1 else doubled[::-1]
        for start in range(len(words)):
            yield direction, start, seq[start:start + SIZE]


def best_run(windows, list_features):
    return max(((agreement(f, list_features), d, s, w) for d, s, w, f in windows), key=lambda r: r[0])


def main():
    rng = random.Random(SEED)
    lines = diagram_words()
    for ring in RINGS:
        words = [SIGN.findall(w) for w in lines[ring]]
        windows = [(d, s, w, features(w)) for d, s, w in runs(words)]
        print(f"######## ring line {ring}: {len(words)} words")
        for name, spaced in LISTS.items():
            items = [list(x) for x in spaced.split()]
            real = best_run(windows, features(items))
            chance = sorted(best_run(windows, features(rng.sample(items, SIZE)))[0] for _ in range(SHUFFLES))
            beaten = sum(c >= real[0] for c in chance) / SHUFFLES
            value, direction, start, window = real
            print(f"  {name}: best agreement {value:.3f}, shuffled list as good or better in {beaten:.0%}")
            pairs = [f"{''.join(w)}~{''.join(x)}" for w, x in zip(window, items)]
            print(f"    run from word {start + 1} {'forwards' if direction == 1 else 'backwards'}: {' '.join(pairs)}")
        print()


if __name__ == "__main__":
    sys.exit(main())
