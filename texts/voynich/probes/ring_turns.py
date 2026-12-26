#!/usr/bin/env python3
"""Is a word written by a wheel that always turns the same way? (night shift 2026-12-26) If the scribe goes on round the f57v ring from sign to
sign, through the word and over the gap into the next word, each sign costs only a small part of a turn, and signs get their fixed places by
themselves. Measured: the part of a turn a step costs (half a turn = no direction). Beside it the same with the ring places dealt again, and the
best order the text itself would like. usage: PYTHONPATH=. python3 ring_turns.py > ring_turns.out"""
import random
import re
from collections import Counter

import numpy as np

from letter_per_word import LANGUAGE
from spell_key_without_x import LINES

RING = {"o": 1, "a": 1, "l": 2, "d": 3, "r": 4, "v": 5, "x": 6, "k": 7, "m": 8, "f": 9, "p": 9, "t": 11, "s": 12, "y": 15, "c": 16, "q": 17}
PLACES, DEALS, CLIMBS, SEED = 17, 4000, 8, 1
UNIT = re.compile(r"c([ktpf])h|[cs]h|i*n|.")
# how the signs without a ring place are taken: (e, stroke endings -in -iin)
READINGS = {"e left out, -iin at 14": {"n": 14}, "e = c 16, -iin at 14": {"n": 14, "e": 16}, "e left out, -iin at 13": {"n": 13}, "e and -iin left out": {}}


def places(word, extra):
    out = []
    for m in UNIT.finditer(word):
        unit = m.group(0)
        signs = ["c", m.group(1)] if m.group(1) else [unit[0]] if unit in ("ch", "sh") else ["n"] if unit.endswith("n") else [unit]
        out += [(RING | extra)[s] for s in signs if s in RING | extra]
    return out


def table(pairs):
    out = np.zeros((PLACES, PLACES))
    for (a, b), n in Counter(pairs).items():
        if a != b:
            out[a - 1, b - 1] = n
    return out


def cost(steps, order):
    """order[i] = where place i sits"""
    return (steps * ((order[None, :] - order[:, None]) % PLACES)).sum() / steps.sum() / PLACES


def best_order(steps, rng):
    found = None
    for _ in range(CLIMBS):
        order = np.array(rng.sample(range(PLACES), PLACES))
        now, better = cost(steps, order), True
        while better:
            better = False
            for i in range(PLACES):
                for j in range(i):
                    order[[i, j]] = order[[j, i]]
                    if (new := cost(steps, order)) < now - 1e-12:
                        now, better = new, True
                    else:
                        order[[i, j]] = order[[j, i]]
        if found is None or now < found[0]:
            found = now, order.copy()
    return found


def best_wheel(steps, used):
    """the cheapest order of the used places on a wheel with just so many places, exact; it starts with the first of them"""
    first, *rest = used
    n = len(used)
    pull = steps[:, used].sum(1) - steps[used].sum(0)  # going out minus coming in
    back_to_first = steps[:, first]
    best = {0: (0, ())}
    for spot in range(1, n):
        longer = {}
        for done, (so_far, order) in best.items():
            for bit, sign in enumerate(rest):
                if not done >> bit & 1:
                    new = so_far - spot * pull[sign] + n * (back_to_first[sign] + sum(steps[sign, i] for i in order))
                    key = done | 1 << bit
                    if key not in longer or new < longer[key][0]:
                        longer[key] = new, order + (sign,)
        best = longer
    return [first, *next(iter(best.values()))[1]]


def share_as_low(steps, rng, skipped=()):
    """(cost on the ring, share of dealt rings as cheap), with the steps from and to some places left out"""
    steps = steps.copy()
    steps[list(skipped)] = 0
    steps[:, list(skipped)] = 0
    used = [i for i in range(PLACES) if steps[i].sum() + steps[:, i].sum()]
    here, low = cost(steps, np.arange(PLACES)), 0
    for _ in range(DEALS):
        order = np.arange(PLACES)
        order[used] = rng.sample(used, len(used))
        low += cost(steps, order) <= here
    return here, low / DEALS


def main():
    rng = random.Random(SEED)
    names = {}
    for sign, place in RING.items():
        names[place] = names.get(place, "") + sign
    for reading, extra in READINGS.items():
        print(f"\n## {reading}")
        for currier in "AB":
            lines = [[places(w, extra) for w in line] for p, line in LINES.items() if LANGUAGE[p[0]] == currier]
            inside = table(p for line in lines for w in line for p in zip(w, w[1:]))
            across = table((a[-1], b[0]) for line in lines for a, b in zip(line, line[1:]) if a and b)
            used = [i for i in range(PLACES) if (inside + across)[i].sum() + (inside + across)[:, i].sum()]
            for name, steps in (("inside words", inside), ("over the gap", across), ("both", inside + across)):
                here, low = share_as_low(steps, rng)
                print(f"  {currier} {name:13} {here:.3f} of a turn a step (no direction: .5)   dealt rings as cheap {low:.1%}   best possible {min(best_order(steps, rng)[0], here):.3f}")
            left_out = [(names[i + 1], share_as_low(inside + across, rng, [i])) for i in used if i + 1 in names]
            print(f"  {currier} both, one sign left out: " + "   ".join(f"{sign} {here:.3f} {low:.1%}" for sign, (here, low) in left_out))
            here, low = share_as_low(inside + across, rng, [RING["q"] - 1, RING["o"] - 1])
            print(f"  {currier} both, without q and o/a: {here:.3f} {low:.1%}")
            low, order = best_order(inside + across, rng)
            wheel = sorted(used, key=lambda i: order[i])
            start = wheel.index(0)
            print(f"  {currier} the text's own wheel: " + " ".join((names.get(i + 1, "") + ("n" if extra.get("n") == i + 1 else "") + ("e" if extra.get("e") == i + 1 else "")) for i in wheel[start:] + wheel[:start]))


if __name__ == "__main__":
    main()
