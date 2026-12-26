#!/usr/bin/env python3
"""How far does each sign sit from its place on the f57v ring in the order the text itself would like? (user 2026-12-26: count the gaps)
The text's order is exact (ring_turns.best_wheel). Counted four ways, each beside random orders:
  places   how many places all signs together are away from the default
  swaps    how many swaps of two neighbours lead back to the default
  lifted   how many signs have to be lifted out so that the rest stands in the default order
  laps     how often one goes round the default when reading the text's order once round (1 = the same order; needs no starting point)
Default = the ring, and the ring's letters in the other orders of ring_recovered.py. Then the same with signs hidden, and with the pages drawn again.
usage: PYTHONPATH=. python3 ring_moves.py > ring_moves.out"""
import random
from bisect import bisect_left

from alphabet_orders import READING, SIGNS, steps_of
from letter_per_word import LANGUAGE
from ring_recovered import ORDERS
from ring_turns import READINGS, best_wheel, places
from spell_key_without_x import LINES

RANDOM_ORDERS, REDRAWN, SEED = 20000, 60, 1
HIDDEN = ((), ("o",), ("d",), ("q",), ("q", "s"), ("o", "d"))


def in_order(row):
    tails = []
    for x in row:
        at = bisect_left(tails, x)
        tails[at:at + 1] = [x]
    return len(tails)


def gaps_from_start(row):
    n = len(row)
    return {"places": sum(abs(x - i) for i, x in enumerate(row)), "swaps": sum(row[i] > row[j] for i in range(n) for j in range(i + 1, n)),
            "lifted": n - in_order(row)}


def gaps(row, turnable):
    """row = the default place of each sign, in the text's order; turnable = no common starting point, so the best one is taken"""
    n = len(row)
    starts = [[(x - shift) % n for x in row[at:] + row[:at]] for at in range(n) for shift in (row[at],)] if turnable else [row]
    # a common start at any sign: both orders are turned so that they begin with it
    counted = [gaps_from_start(start) for start in starts]
    return {name: min(c[name] for c in counted) for name in counted[0]} | {"laps": sum((b - a) % n for a, b in zip(row, row[1:] + row[:1])) // n}


def random_gaps(n, turnable, rng, known={}):
    if (n, turnable) not in known:
        known[n, turnable] = [gaps(rng.sample(range(n), n) if turnable else [0] + rng.sample(range(1, n), n - 1), turnable) for _ in range(RANDOM_ORDERS)]
    return known[n, turnable]


def judged(wheel, default, rng):
    turnable = wheel[0] != "o"
    here = gaps([default.index(sign) for sign in wheel], turnable)
    dealt = random_gaps(len(wheel), turnable, rng)
    return {name: (x, sum(d[name] for d in dealt) / len(dealt), sum(d[name] <= x for d in dealt) / len(dealt)) for name, x in here.items()}


def main():
    rng = random.Random(SEED)
    defaults = {name: ["o", *order.split()] for name, order in ORDERS.items()}
    ring = defaults["ring, Latin ABC"]
    for currier in "AB":
        pages = {}
        for (folio, _), line in LINES.items():
            if LANGUAGE[folio] == currier:
                pages.setdefault(folio, []).append([places(w, READINGS[READING]) for w in line])

        def wheel_of(folios, hidden=()):
            used = [i - 1 for i, sign in SIGNS.items() if sign not in hidden]
            return [SIGNS[i + 1] for i in best_wheel(steps_of([line for f in folios for line in pages[f]]), used)]

        own = wheel_of(pages)
        print(f"\n## Currier {currier}\n  ring        {'   '.join(ring)}\n  text's own  {'   '.join(own)}")
        print("  moved by   " + " ".join(f"{own.index(sign) - ring.index(sign):+3}" for sign in ring) + "   (under the ring's signs)")
        print("  gap to next" + " ".join(f"{(ring.index(b) - ring.index(a)):+3}" for a, b in zip(own, own[1:] + own[:1])) + "   (under the text's signs, counted on the ring)")
        for hidden in HIDDEN:
            wheel = wheel_of(pages, hidden)
            print(f"  hidden: {' '.join(hidden) or '-':4} {' '.join(wheel)}")
            for name, default in defaults.items():
                result = judged(wheel, [sign for sign in default if sign not in hidden], rng)
                print(f"    {name:20} " + "   ".join(f"{k} {x} (random {mean:.1f}, as few {chance:.2%})" for k, (x, mean, chance) in result.items()))
        drawn = [judged(wheel_of(rng.choices(list(pages), k=len(pages))), ring, rng) for _ in range(REDRAWN)]
        print("  pages drawn again, share of random orders as near to the ring, middle and worst tenth: " + "   ".join(
            f"{k} {sorted(d[k][2] for d in drawn)[REDRAWN // 2]:.2%}, {sorted(d[k][2] for d in drawn)[REDRAWN * 9 // 10]:.2%}" for k in drawn[0]))


if __name__ == "__main__":
    main()
