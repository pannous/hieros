#!/usr/bin/env python3
"""Fragments of real speech? (night shift 2026-12-27) Hardly any phrase comes back in the Voynich; the few that do are candidates for set formulas.
Listed: every run of LENGTH or more words (inside one line) that comes back elsewhere, runs of one repeated word left out, sorted by how far apart
the places are (other pages first) and how rare their words are. Beside each run: how many runs of the same words dealt inside the line come back
(chance). Only a list to read by eye.
usage: PYTHONPATH=. python3 far_phrases.py > far_phrases.out
"distance" (user's choice): are the extra runs copies from close by or formulas from far away? Every pair of places of a run that comes back, by
distance: same page, leaves within NEAR_LEAVES, farther; beside the same for words dealt inside their line. Today's leaf numbers, not the order of
writing. PYTHONPATH=. python3 far_phrases.py distance > far_phrases_distance.out"""
import random
import re
import sys
from collections import Counter, defaultdict

from letter_per_word import LANGUAGE
from spell_key_without_x import LINES

LENGTH, SEED, DEALS, SHOWN = 3, 1, 20, 60
NEAR_LEAVES = 2
LEAF_OF = {"fRos": 86}  # the rosette foldout, f85–f86


def runs(lines, length):
    found = defaultdict(list)
    for place, line in lines.items():
        for i in range(len(line) - length + 1):
            words = tuple(line[i:i + length])
            if len(set(words)) == length:
                found[words].append(place)
    return {w: p for w, p in found.items() if len(p) > 1}


def main():
    rng = random.Random(SEED)
    count = Counter(w for line in LINES.values() for w in line)
    found = runs(LINES, LENGTH)
    chance = sum(len(runs({k: rng.sample(v, len(v)) for k, v in LINES.items()}, LENGTH)) for _ in range(DEALS)) / DEALS
    longer = runs(LINES, LENGTH + 1)
    print(f"{len(found)} runs of {LENGTH} different words come back (dealt inside the line: {chance:.0f}); of {LENGTH + 1} words: {len(longer)}")
    rarity = lambda words: sum(count[w] for w in words)
    pages = lambda places: len({folio for folio, _ in places})
    for words, places in sorted(found.items(), key=lambda kv: (-pages(kv[1]), rarity(kv[0])))[:SHOWN]:
        where = "  ".join(f"{f}.{n}({LANGUAGE.get(f, '?')})" for f, n in places)
        print(f"{' '.join(words):32} words seen {'/'.join(str(count[w]) for w in words):16} {where}")
    print(f"\nruns of {LENGTH + 1}:")
    for words, places in sorted(longer.items(), key=lambda kv: rarity(kv[0])):
        print(f"{' '.join(words):40} " + "  ".join(f"{f}.{n}" for f, n in places))


def leaf(folio):
    return LEAF_OF.get(folio) or int(re.match(r"f(\d+)", folio).group(1))


def by_distance(found):
    classes = Counter()
    for places in found.values():
        for i, (f, _) in enumerate(places):
            for g, _ in places[i + 1:]:
                classes["same page" if f == g else f"within {NEAR_LEAVES} leaves" if abs(leaf(f) - leaf(g)) <= NEAR_LEAVES else "farther"] += 1
    return classes


def distance():
    rng = random.Random(SEED)
    names = ["same page", f"within {NEAR_LEAVES} leaves", "farther"]
    for length in (2, 3):
        for hand in ("A", "B", None):
            lines = {k: v for k, v in LINES.items() if hand is None or LANGUAGE.get(k[0]) == hand}
            found = by_distance(runs(lines, length))
            chance = Counter()
            for _ in range(DEALS):
                chance.update(by_distance(runs({k: rng.sample(v, len(v)) for k, v in lines.items()}, length)))
            print(f"{length} words, {hand or 'all':3}  " + "   ".join(f"{n}: {found[n]:5} pairs, dealt {chance[n] / DEALS:7.1f} ({found[n] / max(chance[n] / DEALS, .1):4.1f}x)" for n in names))


if __name__ == "__main__":
    distance() if "distance" in sys.argv else main()
