#!/usr/bin/env python3
"""User's idea (2026-12-25): the first 9 ring signs (o l d r v x k m f/p, all ordinary text signs) are the units 1-9,
the ring turns into ligatures from place 10 on, like Greek/Hebrew letter numerals (9 units, then tens). The zodiac
rings carry 15 or 30 nymph labels per sign = days/degrees. If each label carries its number, the units sign should step
+1 (or -1) from one label to the next around the circle. Labels taken in file order inside each ring (runs of label
lines between circle texts); per sign slot (first / second / last sign after the prefix) the step in ring places
between neighbours is counted and compared with the same labels in shuffled order."""
import random
import re
from collections import Counter

from voynich_corpus import CORPUS, LINE, clean
from zodiac_first_signs import PAGES

UNITS = ["o", "l", "d", "r", "v", "x", "k", "m", "f"]
TENS = ["@169;", "t", "r", "@170;", "@171;", "y", "c", "@172;"]
SIGN = re.compile(r"c[ktpf]h|[cs]h|@\d+;|.")
PREFIX = re.compile(r"^(qo|o|y)(?=.)")
SLOTS = {"first sign after prefix": 0, "second sign": 1, "last sign": -1, "first sign, prefix kept": None}
SHUFFLES, SEED, STEPS_SHOWN = 2000, 9, (1, -1, 0)
FOLD = {"p": "f", "ch": "c", "sh": "c", "cth": "t", "ckh": "k", "cph": "f", "cfh": "f", "e": None, "h": None, "a": None,
        "i": None, "n": None, "s": None, "q": None}


def unit_signs(label, slot):
    body = label if slot is None else PREFIX.sub("", label)
    signs = [FOLD.get(s, s) for s in SIGN.findall(body)]
    signs = [s for s in signs if s in UNITS]
    if not signs:
        return None
    index = 0 if slot is None else slot
    return UNITS.index(signs[index]) if -len(signs) <= index < len(signs) else None


def rings():
    for folio, name in PAGES:
        ring = []
        for raw in CORPUS.read_text().splitlines():
            if not (m := LINE.match(raw)) or m.group(1) != folio:
                continue
            if m.group(4) == "z" or m.group(4) == "L":
                words = [w for w in re.split(r"[.,\s]+", clean(m.group(6))) if w.isalpha()]
                if words:
                    ring.append(words[0])
            elif ring:
                yield f"{folio} {name}", ring
                ring = []
        if ring:
            yield f"{folio} {name}", ring


def steps(values):
    return Counter((b - a) % len(UNITS) for a, b in zip(values, values[1:]) if a is not None and b is not None)


def main():
    all_rings = [r for r in rings() if len(r[1]) >= 5]
    print(f"{len(all_rings)} label runs, {sum(len(r) for _, r in all_rings)} labels")
    for name, ring in all_rings:
        print(f"  {name:22} {len(ring):2} {' '.join(ring)}")
    rng = random.Random(SEED)
    for slot_name, slot in SLOTS.items():
        values = [[unit_signs(label, slot) for label in ring] for _, ring in all_rings]
        real = sum((steps(v) for v in values), Counter())
        print(f"\n# {slot_name}: units place per label, step to the next label (mod 9)")
        for name_ring, v in zip(all_rings, values):
            print(f"  {name_ring[0]:22} {' '.join('-' if x is None else str(x + 1) for x in v)}")
        for step in STEPS_SHOWN:
            above = 0
            for _ in range(SHUFFLES):
                shuffled = [rng.sample(v, len(v)) for v in values]
                if sum((steps(s) for s in shuffled), Counter())[step % 9] >= real[step % 9]:
                    above += 1
            print(f"  step {step:+d}: {real[step % 9]} of {sum(real.values())} pairs, shuffled order as many or more: "
                  f"{above / SHUFFLES:.3f}")


if __name__ == "__main__":
    main()
