#!/usr/bin/env python3
"""Does the text give back the f57v ring? (user 2026-12-26) The order with the least turning (ring_turns.py) is computed from the text alone, then
laid beside the ring. Likeness = share of all threes of signs that go round in the same sense (half = chance). Beside it random orders, and the
same with signs hidden from the computer, and with only the steps inside words or only those over the gap.
usage: PYTHONPATH=. python3 ring_recovered.py > ring_recovered.out"""
import random
from itertools import combinations

import numpy as np

from alphabet_orders import READING, SIGNS, wheel_from
from letter_per_word import LANGUAGE
from ring_turns import READINGS, best_order, places, table
from spell_key_without_x import LINES

RANDOM_ORDERS, SEED = 4000, 1
HIDDEN = ((), ("o",), ("q",), ("o", "q"), ("d",), ("l",), ("y",))
KEEP = {"all steps": (True, True), "inside words": (True, False), "over the gap": (False, True)}


def likeness(order, ring):
    at = {sign: i for i, sign in enumerate(order)}
    threes = list(combinations([s for s in ring if s in at], 3))
    return sum((at[a] < at[b]) + (at[b] < at[c]) + (at[c] < at[a]) == 2 for a, b, c in threes) / len(threes)


def main():
    rng = random.Random(SEED)
    for currier in "AB":
        lines = [[places(w, READINGS[READING]) for w in line] for p, line in LINES.items() if LANGUAGE[p[0]] == currier]
        inside = table(p for line in lines for w in line for p in zip(w, w[1:]))
        across = table((a[-1], b[0]) for line in lines for a, b in zip(line, line[1:]) if a and b)
        print(f"\n## Currier {currier}")
        both = inside + across
        print("  steps with o/a: share where the sign comes after it, in ring order: " + "  ".join(
            f"{sign} {both[0, i - 1] / (both[0, i - 1] + both[i - 1, 0]):.0%}" for i, sign in SIGNS.items() if sign != "o"))
        for name, (use_inside, use_across) in KEEP.items():
            for hidden in HIDDEN:
                ring = [s for s in SIGNS.values() if s not in hidden]
                used = [i - 1 for i, s in SIGNS.items() if s in ring]
                shown = np.zeros(len(inside), bool)
                shown[used] = True
                steps = (inside * use_inside + across * use_across) * shown[:, None] * shown[None, :]
                order = best_order(steps, rng)[1]
                wheel = wheel_from(order, used) if "o" in ring else [SIGNS[i + 1] for i in sorted(used, key=lambda i: order[i])]
                if "o" not in ring:
                    at = wheel.index(ring[0])
                    wheel = wheel[at:] + wheel[:at]
                here = likeness(wheel, ring)
                chance = sum(likeness(rng.sample(ring, len(ring)), ring) >= here for _ in range(RANDOM_ORDERS)) / RANDOM_ORDERS
                print(f"  {name:13} hidden: {' '.join(hidden) or '-':4} {' '.join(wheel):24} like the ring {here:.0%}   random orders as like {chance:.1%}")


if __name__ == "__main__":
    main()
