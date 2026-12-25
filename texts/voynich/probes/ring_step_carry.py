#!/usr/bin/env python3
"""Carried shift as a ring distance: if the last sign of a word sets the opening of the next (the nearest-sign rule,
mark_above.py), an Isidore-style shift would show as one favoured distance on the f57v ring from the previous word's
last sign to the next word's first sign (front mark off, or kept). Distances counted on the 17-place ring (and the
18-place split ring); expected from the same signs paired at random within the page. Signs without a ring place use
the noted homes (ring_mapping.HOMES)."""
import random
from collections import Counter, defaultdict

from fused_negation import split
from key_echo import SIGN, VARIANTS
from voynich_corpus import tokens

SHUFFLES = 20
RINGS = ("17, homes as noted", "18, @171 split into i n")


def places(ring, homes):
    found = {}
    for place, signs in enumerate(ring, 1):
        for sign in [signs] if signs.startswith("@") or len(signs) == 1 else signs:
            found.setdefault(sign, place)
    found.update({s: p for s, p in homes.items() if s not in found})
    found["ch"] = found["sh"] = found["c"]
    return found


def pairs(strip_mark):
    by_page = defaultdict(list)
    previous = None
    for t in tokens():
        key = (t.folio, t.line)
        if previous and previous[0] == key:
            nxt = split(t.word)[1] if strip_mark else t.word
            by_page[t.folio].append((SIGN.findall(previous[1])[-1], SIGN.findall(nxt)[0]))
        previous = (key, t.word)
    return by_page


def distances(by_page, place, size):
    return Counter((place[b] - place[a]) % size for rows in by_page.values() for a, b in rows if a in place and b in place)


def main():
    rng = random.Random(1)
    for strip in (True, False):
        by_page = pairs(strip)
        for name in RINGS:
            ring, _, homes = VARIANTS[name]
            place, size = places(ring, homes), len(ring)
            real = distances(by_page, place, size)
            expected = Counter()
            for _ in range(SHUFFLES):
                fake = {}
                for f, rows in by_page.items():
                    seconds = rng.sample([b for _, b in rows], len(rows))
                    fake[f] = [(a, b) for (a, _), b in zip(rows, seconds)]
                expected.update(distances(fake, place, size))
            total = sum(real.values())
            print(f"\n## ring {name}, front mark {'off' if strip else 'kept'} ({total} pairs): distance  found %  random %  ratio")
            for d in range(size):
                e = expected[d] / SHUFFLES
                print(f"  {d:+3}  {100 * real[d] / total:6.1f}  {100 * e / total:6.1f}  {real[d] / max(e, 1):5.2f}")


if __name__ == "__main__":
    main()
