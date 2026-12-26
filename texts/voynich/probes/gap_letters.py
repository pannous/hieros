#!/usr/bin/env python3
"""The gap is the letter (user 2026-12-26): not the sign itself but how many places it lies further round the f57v ring than the sign before.
All 17 gaps can occur, so the key has no holes. Cases:
  gap = place minus place before | sum = the signs are the gaps, the letter is where one stands after adding them up
  words apart (each starts again at the ring's o) | joined (the line is one chain)
  o counts as a sign | o resets (no letter, back to the start) | o and a reset;  forwards | backwards;  e left out | e = c
Letters: (1) straight, gaps numbered through a 17-letter alphabet in Latin, Greek or abjad order from any first letter; (2) the best letter for each gap.
Both by the letter pairs of Latin (bits a letter, lower = closer), beside rings whose places are dealt again (o stays). The best are printed to be read by eye.
usage: PYTHONPATH=. python3 gap_letters.py > gap_letters.out
       PYTHONPATH=. python3 gap_letters.py --plain > gap_letters_plain.out   (no language at all: every first letter, to be read by eye)
       PYTHONPATH=. python3 gap_letters.py --sizes > gap_letters_sizes.out   (are the gaps mostly small?)"""
import math
import random
import sys
from collections import Counter
from itertools import product
from multiprocessing import Pool

import numpy as np

from alphabet_orders import ALPHABETS, VALUES
from letter_per_word import LANGUAGE
from own_or_next import LANGUAGES, SHOWN
from ring_turns import PLACES, READINGS, RING, UNIT
from spell_key_without_x import LINES

DEALS, STARTS, STEPS, SEED, PSEUDO = 30, 4, 8000, 1, 3
LETTERS = VALUES["Latin"]
AS_WRITTEN = str.maketrans("ujykqxz", "viiccss", "hw")  # any Latin word in Isidore's 17 letters
ORDERS = {name: [c for c in ALPHABETS[full] if c in LETTERS] for name, full in (("Latin", "Latin"), ("Greek", "Greek"), ("abjad", "Hebrew, Syriac (s = samekh)"))}
LATIN_LINE, WORDS_SHOWN, BEST_SHOWN = 9, 24, 3
E_AS = {"e left out": READINGS["e left out, -iin at 14"], "e = c": READINGS["e = c 16, -iin at 14"]}
CASES = list(product(("gap", "sum"), ("words apart", "joined"), ("", "o", "oa"), ("forwards", "backwards"), E_AS))
NEAR, SIZE_DEALS = (1, 2, 3, 4), 300
PLAIN_WORDS, PLAIN_E, PLAIN_LINES = 26, "e left out", [("f1r", 1), ("f78r", 3), ("f116r", 1)]
END = len(LETTERS)  # word start and end in the pair tables


def name_of(case):
    kind, words, reset, pen, e = case
    return f"{kind}, {words}, {'no reset' if not reset else 'reset by ' + ' and '.join(reset)}, {pen}, {e}"


def signs(word):
    out = []
    for m in UNIT.finditer(word):
        unit = m[0]
        out += ["c", m[1]] if m[1] else [unit[0]] if unit in ("ch", "sh") else ["n"] if unit.endswith("n") else [unit]
    return out


def values(chain, case, ring):
    kind, _, reset, pen, _ = case
    at, out = 0, []
    for sign in chain if pen == "forwards" else chain[::-1]:
        if sign in reset and sign:
            at = 0
        elif sign in ring:
            here = ring[sign] - 1
            out.append((here - at if kind == "gap" else here + at) % PLACES)
            at = here if kind == "gap" else out[-1]
    return out


def chains(line, words):
    apart = [signs(w) for w in line]
    return apart if words == "words apart" else [[s for w in apart for s in w]]


def pair_table(rows):
    out = np.zeros((END + 1, END + 1))
    for (a, b), n in Counter(p for row in rows if row for p in zip([END, *row], [*row, END])).items():
        out[a, b] = n
    return out


def latin_rows(words):
    text = [w for w in (word.lower().translate(AS_WRITTEN) for word in LANGUAGES["Latin"]) if w]
    if words == "joined":
        text = ["".join(text[i:i + LATIN_LINE]) for i in range(0, len(text), LATIN_LINE)]
    return [[LETTERS.index(c) for c in w] for w in text if set(w) <= set(LETTERS)]


def costs(pairs):
    alone = (pairs.sum(0) + .3) / (pairs.sum() + .3 * len(pairs))
    return -np.log2((pairs + PSEUDO * alone) / (pairs.sum(1, keepdims=True) + PSEUDO))


LATIN_PAIRS = {words: pair_table(latin_rows(words)) for words in ("words apart", "joined")}
COSTS = {words: costs(pairs) for words, pairs in LATIN_PAIRS.items()}


def bits(pairs, cost, key):
    row = np.append(key, END)
    return (pairs * cost[row[:, None], row[None, :]]).sum() / pairs.sum()


def straight(pairs, cost):
    """(bits, alphabet, first letter, key) of the closest alphabet counted through without gaps"""
    return min((bits(pairs, cost, key), name, order[first], key) for name, order in ORDERS.items() for first in range(PLACES)
               for key in [[LETTERS.index(order[(gap + first) % PLACES]) for gap in range(PLACES)]])


def fitted(pairs, cost, rng):
    found = []
    for _ in range(STARTS):
        key = np.array(rng.sample(range(PLACES), PLACES))
        now = bits(pairs, cost, key)
        for step in range(STEPS):
            i, j = rng.sample(range(PLACES), 2)
            key[[i, j]] = key[[j, i]]
            new = bits(pairs, cost, key)
            if new <= now or rng.random() < math.exp((now - new) / (.03 * (1 - step / STEPS) + 1e-6)):
                now = new
            else:
                key[[i, j]] = key[[j, i]]
        found.append((now, list(key)))
    return min(found)


def text_pairs(currier, case, ring):
    return pair_table(values(chain, case, ring) for (folio, _), line in LINES.items() if LANGUAGE[folio] == currier for chain in chains(line, case[1]))


def own_bits(pairs):
    """bits for the next gap when the one before is known, no key needed"""
    with np.errstate(divide="ignore", invalid="ignore"):
        return -np.nansum(pairs * np.log2(pairs / pairs.sum(1, keepdims=True))) / pairs.sum()


def measured(job):
    currier, case, seed = job
    ring = RING | E_AS[case[-1]]
    if seed:
        rest = sorted(set(range(2, PLACES + 1)))
        moved = dict(zip(rest, random.Random(seed).sample(rest, len(rest)))) | {1: 1}
        ring = {sign: moved[place] for sign, place in ring.items()}
    pairs, cost = text_pairs(currier, case, ring), COSTS[case[1]]
    return own_bits(pairs), straight(pairs, cost), fitted(pairs, cost, random.Random(SEED))


def show(case, key):
    ring = RING | E_AS[case[-1]]

    def read(chain):
        text = "".join(LETTERS[key[v]] for v in values(chain, case, ring))
        return text or "-"
    for place in SHOWN:
        print(f"      {place[0]}.{place[1]:<3} " + " ".join(read(c) for c in chains(LINES[place], case[1])) + ("   <  " + " ".join(LINES[place])))
    if case[1] == "words apart":
        usual = Counter(w for line in LINES.values() for w in line).most_common(WORDS_SHOWN)
        print("      usual words: " + "  ".join(f"{w}={read(signs(w))}" for w, _ in usual))


def plain():
    usual = [[w] for w, _ in Counter(w for line in LINES.values() for w in line).most_common(PLAIN_WORDS)]
    for case in CASES:
        if case[-1] != PLAIN_E or case[2] == "o":
            continue
        ring = RING | E_AS[case[-1]]
        texts = {"usual words": usual} if case[1] == "words apart" else {}
        texts |= {f"{p[0]}.{p[1]}": [LINES[p]] for p in PLAIN_LINES}
        print(f"\n## {name_of(case)}")
        for title, lines in texts.items():
            rows = [values(chain, case, ring) for line in lines for chain in chains(line, case[1])]
            print(f"  {title}: {' '.join(w for line in lines for w in line)}")
            for first in range(PLACES):
                print(f"    {LETTERS[first]}  " + " ".join("".join(LETTERS[(v + first) % PLACES] for v in row) or "-" for row in rows))


def sizes():
    def gap_counts(ring, currier, words):
        rows = [[ring[s] for s in chain if s in ring] for (folio, _), line in LINES.items() if LANGUAGE[folio] == currier for chain in chains(line, words)]
        return Counter((b - a) % PLACES for row in rows for a, b in zip(row, row[1:]))

    def near(counts, most):
        return sum(n for gap, n in counts.items() if min(gap, PLACES - gap) <= most) / counts.total()
    ring, rng, places = RING | E_AS[PLAIN_E], random.Random(SEED), range(2, PLACES + 1)
    for currier, words in product("AB", ("words apart", "joined")):
        counts = gap_counts(ring, currier, words)
        moves = [dict(zip(places, rng.sample(places, len(places)))) | {1: 1} for _ in range(SIZE_DEALS)]
        dealt = [gap_counts({s: move[place] for s, place in ring.items()}, currier, words) for move in moves]
        print(f"\n{currier}, {words}: " + "  ".join(f"{gap}: {counts[gap] / counts.total():.0%}" for gap in range(PLACES)))
        for most in NEAR:
            here, others = near(counts, most), sorted(near(d, most) for d in dealt)
            print(f"  at most {most} places away, either way round: {here:.0%}   dealt rings {others[SIZE_DEALS // 2]:.0%}, as many or more in {sum(x >= here for x in others) / SIZE_DEALS:.0%}")


def main():
    print("Real Latin, bits a letter: " + ", ".join(f"{words} {bits(p, COSTS[words], list(range(END))):.2f}" for words, p in LATIN_PAIRS.items()))
    jobs = [(currier, case, seed) for currier in "AB" for case in CASES for seed in range(DEALS + 1)]
    with Pool() as pool:
        found = dict(zip(jobs, pool.map(measured, jobs, chunksize=8)))
    for currier in "AB":
        print(f"\n## Currier {currier}: bits a letter; in brackets the middle of {DEALS} dealt rings and how many of them are as close as the real one\n"
              f"  {'case':62} {'own':>5} | {'alphabet straight':32} | {'best letter for each gap'}")
        rows = []
        for case in CASES:
            (own, line, best), *dealt = [found[currier, case, seed] for seed in range(DEALS + 1)]
            as_good = [sum(d[i][0] <= x[0] for d in dealt) for i, x in ((1, line), (2, best))]
            middle = [sorted(d[i][0] for d in dealt)[DEALS // 2] for i in (1, 2)]
            print(f"  {name_of(case):62} {own:5.2f} | {line[0]:.2f} ({middle[0]:.2f}, {as_good[0]:2}) {line[1]:5} from {line[2]}        | {best[0]:.2f} ({middle[1]:.2f}, {as_good[1]:2})")
            rows.append((case, line, best))
        for title, i in (("alphabet straight", 1), ("best letter for each gap", 2)):
            for case, *keys in sorted(rows, key=lambda r: r[i][0])[:BEST_SHOWN]:
                key = keys[i - 1][-1]
                print(f"\n  # {currier}, {title}, {keys[i - 1][0]:.2f}: {name_of(case)}\n    gap 0–16 = {' '.join(LETTERS[k] for k in key)}")
                show(case, key)


if __name__ == "__main__":
    plain() if "--plain" in sys.argv else sizes() if "--sizes" in sys.argv else main()
