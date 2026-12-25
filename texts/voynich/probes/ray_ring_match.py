#!/usr/bin/env python3
"""f67v1: does the first word of ray n carry the ring sign n of f57v at its start or end, under any turn and direction?
Chance 1: the same 17 words dealt again. Chance 2: 17 words drawn from the first words of all other wheels' radial texts.
strict = the sign itself; loose = signs missing from the ring take the user's homes, ch/sh, eee, iin count as one sign."""
import random
import re

from ring_mapping import GLYPH, HOMES, PEN_GROUPS, RING
from voynich_corpus import tokens

RAYS = "f67v1"
RING_PAGE = "f57v"
DEALS = 5000
SEED = 17
PLACES = {"first sign": lambda s: s[:1], "last sign": lambda s: s[-1:], "first or last": lambda s: s[:1] + s[-1:]}
SLOTS = [{signs} if signs.startswith("@") else set(signs) for signs in RING]
LOOSE_SLOTS = [slot | {s for s, home in HOMES.items() if home == i} for i, slot in enumerate(SLOTS, 1)]


def signs(word, loose):
    if loose:
        for group, sign in PEN_GROUPS:
            word = re.sub(group, sign, word)
    return GLYPH.findall(word)


def best(rows, slots):
    """Most rays that carry their ring sign, over all turns and both directions"""
    n = len(slots)
    fits = [[bool(slot & set(row)) for slot in slots] for row in rows]
    return max((sum(fits[i][(d * i + turn) % n] for i in range(n)), turn + 1, d) for d in (1, -1) for turn in range(n))


def main():
    first_words = {}
    for t in tokens():
        if t.locus == "R":
            first_words.setdefault((t.folio, t.line), t.word)
    rays = [w for (folio, _), w in first_words.items() if folio == RAYS]
    others = [w for (folio, _), w in first_words.items() if folio not in (RAYS, RING_PAGE)]
    assert len(rays) == len(RING), rays
    print(f"rays: {' '.join(rays)}\nother wheels: {len(others)} radial texts")
    for loose, slots in ((False, SLOTS), (True, LOOSE_SLOTS)):
        for place, pick in PLACES.items():
            rows, pool = [[pick(signs(w, loose)) for w in words] for words in (rays, others)]
            found = best(rows, slots)
            dealer = random.Random(SEED)
            dealt = sum(best(dealer.sample(rows, len(rows)), slots)[0] >= found[0] for _ in range(DEALS)) / DEALS
            drawn = sum(best(dealer.sample(pool, len(rows)), slots)[0] >= found[0] for _ in range(DEALS)) / DEALS
            print(f"{'loose' if loose else 'strict':7}{place:14} best {found[0]:2} of 17, ray 1 on ring place {found[1]:2}, "
                  f"{'same way' if found[2] == 1 else 'backwards':9}  as good: dealt {dealt:4.0%}, other wheels {drawn:4.0%}")


if __name__ == "__main__":
    main()
