#!/usr/bin/env python3
"""User's idea (2026-12-25): the first 9 ring signs (o l d r v x k m f/p, all ordinary text signs) are the units 1-9,
the ring turns into ligatures from place 10 on, like Greek/Hebrew letter numerals (9 units, then tens). The zodiac
rings carry 15 or 30 nymph labels per sign = days/degrees. If each label carries its number, the units sign should step
+1 (or -1) from one label to the next around the circle. Labels taken in file order inside each ring (runs of label
lines between circle texts); per sign slot (first / second / last sign after the prefix) the step in ring places
between neighbours is counted and compared with the same labels in shuffled order.
--tens: each label read as one number (units + tens added, r = 4 or 30; or tens + e/i count), checked for ±1 steps,
distinct values and values inside 1..15/30, against shuffled order and against labels drawn at random from all rings."""
import random
import re
import sys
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


TENS_READINGS = {"additive, r = 4": {"r": 4}, "additive, r = 30": {"r": 30}, "tens + e-count": "e",
                 "tens + i-count": "i"}
RANDOM_SETS = 2000


def tens_value(label, reading):
    """letter-numeral value of a label after the prefix: units 1-9, tens 10-80 added up (r once 4, once 30);
    or the tens signs plus the number of e (or i) strokes as the units"""
    signs = [FOLD.get(s, s) if s not in "ei" else s for s in SIGN.findall(PREFIX.sub("", label))]
    tens = {sign: 10 * (i + 1) for i, sign in enumerate(TENS)}
    if isinstance(reading, dict):
        values = {sign: i + 1 for i, sign in enumerate(UNITS)} | tens | reading
        return sum(values.get(sign, 0) for sign in signs)
    return sum(tens.get(sign, 0) for sign in signs if sign != "r") + signs.count(reading)


def ring_stats(values, size):
    steps_pm1 = sum(abs(b - a) == 1 for a, b in zip(values, values[1:]))
    in_range = sum(1 <= v <= size for v in values)
    return steps_pm1, len(set(values)), in_range


def tens_main():
    all_rings = [r for r in rings() if len(r[1]) >= 5]
    pool = [label for _, ring in all_rings for label in ring]
    rng = random.Random(SEED)
    for reading_name, reading in TENS_READINGS.items():
        print(f"\n# {reading_name}: value per label around each ring")
        real = [0, 0, 0]
        for name, ring in all_rings:
            values = [tens_value(label, reading) for label in ring]
            stats = ring_stats(values, 30 if len(ring) > 15 else 15)
            real = [a + b for a, b in zip(real, stats)]
            print(f"  {name:22} {len(ring):2} ±1 steps {stats[0]:2} distinct {stats[1]:2} in 1..15/30 {stats[2]:2}  "
                  f"{' '.join(map(str, values))}")
        order_above, set_steps, set_distinct, set_range = 0, 0, 0, 0
        for _ in range(RANDOM_SETS):
            shuffled = [0, 0, 0]
            drawn = [0, 0, 0]
            for _, ring in all_rings:
                values = [tens_value(label, reading) for label in ring]
                size = 30 if len(ring) > 15 else 15
                shuffled = [a + b for a, b in zip(shuffled, ring_stats(rng.sample(values, len(values)), size))]
                sample = [tens_value(label, reading) for label in rng.sample(pool, len(ring))]
                drawn = [a + b for a, b in zip(drawn, ring_stats(sample, size))]
            order_above += shuffled[0] >= real[0]
            set_steps += drawn[0] >= real[0]
            set_distinct += drawn[1] >= real[1]
            set_range += drawn[2] >= real[2]
        print(f"  total: ±1 steps {real[0]}, distinct {real[1]}, in range {real[2]} of {len(pool)} labels")
        print(f"  share of controls as high or higher: ±1 steps vs shuffled order {order_above / RANDOM_SETS:.3f}, "
              f"vs random label sets {set_steps / RANDOM_SETS:.3f}; distinct {set_distinct / RANDOM_SETS:.3f}; "
              f"in range {set_range / RANDOM_SETS:.3f}")


def main():
    if "--tens" in sys.argv:
        return tens_main()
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
