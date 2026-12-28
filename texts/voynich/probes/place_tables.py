#!/usr/bin/env python3
"""Word tables that turn with the word's place in the line (night shift, 2026-12-28).
Idea: the scribe takes the word for each letter from a table, and the table moves on by one with every word, as in Trithemius' Polygraphia
(column after column) or an Isidore shift that steps once per word. After N words the first table comes back. Then the word's first sign, its
ending and the word itself depend on the place in the line counted mod N.
Measure: bits that (place mod N) tells about the first sign, the last sign and the whole word, for the inner words of a line (first and last word
left out, they have their own habits), places counted from the line's start and from its end (backwards writing). Against the same words dealt
inside their line (DEALS copies). A steady drift along the line shows at every N alike; a real cycle peaks at its own N.
Check: the same lines with every inner word turned on the ring by (place mod 3) steps must peak at N = 3.
usage: PYTHONPATH=. python3 place_tables.py > place_tables.out"""
import math
import random
from collections import Counter

from far_phrases import hands
from free_spellings import one_sign
from page_turn import signs, turned

SEED, DEALS = 1, 20
CYCLES = range(2, 9)
PLANTED = 3
FEATURES = {"first sign": lambda w: w[0], "last sign": lambda w: w[-1], "word": lambda w: w}


def bits(pairs):
    joint, left, right = Counter(pairs), Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    n = len(pairs)
    return sum(c / n * math.log2(c * n / (left[a] * right[b])) for (a, b), c in joint.items())


def inner(lines, from_end):
    """(place, word) of the inner words; place 1 = the word after the first (or before the last)"""
    for line in lines:
        middle = line[1:-1]
        for place, word in enumerate(reversed(middle) if from_end else middle, 1):
            yield place, word


def excess(lines, feature, cycle, from_end, rng):
    pairs = lambda ls: [(place % cycle, feature(word)) for place, word in inner(ls, from_end)]
    real = bits(pairs(lines))
    dealt = []
    for _ in range(DEALS):
        shuffled = []
        for line in lines:
            middle = line[1:-1]
            rng.shuffle(middle)
            shuffled.append(line[:1] + middle + line[-1:])
        dealt.append(bits(pairs(shuffled)))
    mean = sum(dealt) / DEALS
    spread = math.sqrt(sum((d - mean) ** 2 for d in dealt) / (DEALS - 1)) or 1e-9
    return 1000 * (real - mean), (real - mean) / spread


def planted(lines):
    out = []
    for line in lines:
        middle = [turned(w, place % PLANTED) for place, w in enumerate(line[1:-1], 1)]
        out.append(line[:1] + middle + line[-1:])
    return out


def report(name, lines, rng):
    print(f"\n## {name}: {sum(max(len(l) - 2, 0) for l in lines)} inner words; millibits above dealt (z) for place mod N = {list(CYCLES)}")
    for from_end in (False, True):
        for label, feature in FEATURES.items():
            cells = [excess(lines, feature, cycle, from_end, rng) for cycle in CYCLES]
            row = "  ".join(f"{m:6.1f} ({z:4.1f})" for m, z in cells)
            print(f"{'from the end' if from_end else 'from the start':15} {label:11} {row}")


def main():
    rng = random.Random(SEED)
    for hand, lines in hands().items():
        words = [[signs(w) for w in line if one_sign(w)] for line in lines.values()]
        words = [line for line in words if len(line) >= 4]
        report(f"Currier {hand}", words, rng)
        report(f"Currier {hand}, check: inner words turned by place mod {PLANTED}", planted(words), rng)


if __name__ == "__main__":
    main()
