#!/usr/bin/env python3
"""Two ways to use the f57v ring that need more than one sign for a letter (night shift 2026-12-26).
signal    o (or o and a) has no letter: the sign after it becomes the new start of the ring, and the signs after that are counted from there until
          the next signal, across the word gaps. Each line begins at the ring's own start.
two steps the way from sign to sign is short or long, forwards or back, or none: five kinds. Two ways together are one letter (a table of five by five).
Best letter for each value by the letter pairs of Latin, bits a letter, beside rings with their places dealt again. Check: real Latin written the
same way with a made-up key and read back. The closest are printed to be read by eye.
usage: PYTHONPATH=. python3 ring_signal.py > ring_signal.out"""
import math
import random
from collections import Counter
from itertools import product
from multiprocessing import Pool

import numpy as np

from gap_letters import E_AS, chains, costs
from letter_per_word import LANGUAGE
from own_or_next import LANGUAGES, SHOWN
from ring_turns import PLACES, RING
from spell_key_without_x import LINES
from spell_shift import LATIN

DEALS, STARTS, STEPS, SEED, LONG, LATIN_LINE, BEST_SHOWN = 20, 6, 20000, 1, 4, 9, 2
E_LEFT_OUT, KINDS = E_AS["e left out"], 5
SIZE = KINDS * KINDS  # 23 letters and two spare values
END = SIZE
CASES = [("signal", set_by, pen, "joined") for set_by, pen in product(("o", "oa"), (1, -1))] + [
    ("two steps", "", pen, words) for pen, words in product((1, -1), ("words apart", "joined"))]


def kind(step):
    near = (step + PLACES // 2) % PLACES - PLACES // 2
    return 0 if near == 0 else (1 if near > 0 else 3) + (abs(near) > LONG)


def values(chain, case, ring):
    name, set_by, pen, _ = case
    chain = chain[::pen]
    if name == "two steps":
        spots = [1] + [ring[s] for s in chain if s in ring]
        ways = [kind(b - a) for a, b in zip(spots, spots[1:])]
        return [a * KINDS + b for a, b in zip(ways[::2], ways[1::2])]
    start, waiting, out = 1, False, []
    for sign in chain:
        if sign in set_by:
            waiting = True
        elif sign in ring:
            if waiting:
                start, waiting = ring[sign], False
            else:
                out.append((ring[sign] - start) % PLACES)
    return out


def pair_table(rows):
    out = np.zeros((END + 1, END + 1))
    for (a, b), n in Counter(p for row in rows if row for p in zip([END, *row], [*row, END])).items():
        out[a, b] = n
    return out


def latin_rows(words):
    text = [w.lower().replace("u", "v").replace("j", "i").replace("w", "v") for w in LANGUAGES["Latin"]]
    if words == "joined":
        text = ["".join(text[i:i + LATIN_LINE]) for i in range(0, len(text), LATIN_LINE)]
    return [[LATIN.index(c) for c in w] for w in text if w and set(w) <= set(LATIN)]


ROWS = {words: latin_rows(words) for words in ("words apart", "joined")}
COSTS = {words: costs(pair_table(rows[::2])) for words, rows in ROWS.items()}  # the other half is the check


def fitted(pairs, cost, rng):
    def bits(key):
        row = np.append(key, END)
        return (pairs * cost[row[:, None], row[None, :]]).sum() / pairs.sum()
    found = []
    for _ in range(STARTS):
        key = np.array(rng.sample(range(SIZE), SIZE))
        now = bits(key)
        for step in range(STEPS):
            i, j = rng.sample(range(SIZE), 2)
            key[[i, j]] = key[[j, i]]
            new = bits(key)
            if new <= now or rng.random() < math.exp((now - new) / (.05 * (1 - step / STEPS) + 1e-6)):
                now = new
            else:
                key[[i, j]] = key[[j, i]]
        found.append((now, list(key)))
    return min(found)


def measured(job):
    currier, case, seed = job
    rng = random.Random(SEED)
    if currier == "Latin":
        hidden = rng.sample(range(SIZE), SIZE)
        rows = ROWS[case[-1]][1::2]
        pairs = pair_table([[hidden[c] for c in row] for row in rows])
        bits, key = fitted(pairs, COSTS[case[-1]], rng)
        letters = Counter(c for row in rows for c in row)
        return bits, sum(n for c, n in letters.items() if key[hidden[c]] == c) / letters.total()
    ring = RING | E_LEFT_OUT
    if seed:
        rest = range(2, PLACES + 1)
        moved = dict(zip(rest, random.Random(seed).sample(rest, len(rest)))) | {1: 1}
        ring = {sign: moved[place] for sign, place in ring.items()}
    pairs = pair_table([values(chain, case, ring) for (folio, _), line in LINES.items() if LANGUAGE[folio] == currier for chain in chains(line, case[-1])])
    return fitted(pairs, COSTS[case[-1]], rng)


def name_of(case):
    name, set_by, pen, words = case
    return f"{name}{' ' + ' and '.join(set_by) if set_by else ''}, {'forwards' if pen == 1 else 'backwards'}, {words}"


def main():
    checks = [("Latin", ("check", "", 1, words), 0) for words in ROWS]
    jobs = checks + [(currier, case, seed) for currier in "AB" for case in CASES for seed in range(DEALS + 1)]
    with Pool() as pool:
        found = dict(zip(jobs, pool.map(measured, jobs, chunksize=2)))
    for job in checks:
        print(f"Real Latin, {job[1][-1]}: {found[job][0]:.2f} bits a letter, {found[job][1]:.0%} of the letters found again")
    for currier in "AB":
        print(f"\n## Currier {currier}")
        for case in CASES:
            here, *dealt = [found[currier, case, seed][0] for seed in range(DEALS + 1)]
            print(f"  {name_of(case):40} {here:.2f}   dealt rings {sorted(dealt)[DEALS // 2]:.2f}, as close {sum(d <= here for d in dealt)} of {DEALS}")
        for case in sorted(CASES, key=lambda c: found[currier, c, 0][0])[:BEST_SHOWN]:
            bits, key = found[currier, case, 0]
            print(f"\n  # {currier}, {name_of(case)}, {bits:.2f}")
            for place in SHOWN:
                read = ["".join((LATIN + "..")[key[v]] for v in values(chain, case, RING | E_LEFT_OUT)) or "-" for chain in chains(LINES[place], case[-1])]
                print(f"    {place[0]}.{place[1]:<3} {' '.join(read)}   <  {' '.join(LINES[place])}")


if __name__ == "__main__":
    main()
