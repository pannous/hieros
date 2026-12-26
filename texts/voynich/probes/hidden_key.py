#!/usr/bin/env python3
"""The shift of a word is set by a PLAIN letter of its neighbour, which the written text does not show (night shift 2026-12-26).
turn_back.py reads its cause from the written signs, so it cannot see this. Here the line is read word by word: each word turned back gives the
plain letter that turns back the next one. Step = factor x place of that letter + extra, every factor and extra tried (factor 1, extra 0 or 1 = the
letter itself, Isidore's next one). Read forwards or backwards in the line; the key is the neighbour's last or first letter.
Signs on one ring place count as the same sign, before and after. Fewer bits a word than unshifted = the shift is really there.
Beside it: rings with dealt places, and Latin and Bavarian syllables really written this way.
usage: PYTHONPATH=. python3 hidden_key.py > hidden_key.out"""
import random
from itertools import product
from multiprocessing import Pool

import numpy as np

from free_spellings import in_lines, one_sign, syllables
from letter_per_word import LANGUAGE
from own_or_next import FULL
from spell_key_without_x import LINES
from turn_back import HOMES, LATIN_RING, MOVED, USED_RINGS, VOYNICH_RING, dealt_ring, on_by

SEED, DEALT_RINGS = 1, 12
KEYS, DIRECTIONS = {"last": -1, "first": 0}, {"forwards": 1, "backwards": -1}
WRITTEN_STEPS = [(1, 1), (3, 2)]  # factor and extra of the Latin and Bavarian test texts
RINGS = {"17 places": VOYNICH_RING, "17, all signs move": VOYNICH_RING | {s: VOYNICH_RING[home] for s, home in HOMES.items()}} | USED_RINGS


def bits(forms):
    n = np.bincount(forms)
    n = n[n > 0]
    return np.log2(n.sum()) - (n * np.log2(n)).sum() / n.sum()


def tables(kinds, ring, size, moved, key):
    """for every step and word: number of the turned word, place of its key letter"""
    number, forms, letters = {}, np.zeros((size, len(kinds)), np.int32), np.zeros((size, len(kinds)), np.int32)
    for k, word in enumerate(kinds):
        spots = [i for i, s in enumerate(word) if s in ring]
        chosen = {spots[i] for i in MOVED[moved](len(spots)) if 0 <= i < len(spots)} if spots else set()
        for step in range(size):
            form = tuple((ring[s] - (step if i in chosen else 0)) % size if s in ring else s for i, s in enumerate(word))
            forms[step, k] = number.setdefault(form, len(number))
            letters[step, k] = form[spots[KEYS[key]]] if spots else 0
    return forms, letters


def turned(lines, ring, size, moved, key, direction):
    """bits a word unshifted and for every factor and extra; the best one and its words"""
    lines = [line[::DIRECTIONS[direction]] for line in lines]
    kinds = {w: i for i, w in enumerate(dict.fromkeys(w for line in lines for w in line))}
    forms, letters = tables(kinds, ring, size, moved, key)
    grid = np.full((len(lines), max(map(len, lines))), -1)
    for i, line in enumerate(lines):
        grid[i, :len(line)] = [kinds[w] for w in line]
    settings = np.array(list(product(range(1, size), range(size))))
    step, read = np.zeros((len(settings), len(lines)), np.int32), []
    for words in grid.T:
        there = words >= 0
        read.append(forms[step[:, there], words[there]])
        plain = letters[step, np.where(there, words, 0)]
        step = (settings[:, :1] * plain + settings[:, 1:]) % size
    read = np.concatenate(read, axis=1)
    plain_bits, all_bits = bits(forms[0, grid[grid >= 0]]), np.array([bits(r) for r in read])
    best = all_bits.argmin()
    return plain_bits, all_bits[best], tuple(map(int, settings[best])), len(np.unique(forms[0, grid[grid >= 0]])), len(np.unique(read[best]))


def written(lines, moved, key, direction, factor, extra):
    out = []
    for line in lines:
        row, step = [], 0
        for w in line[::DIRECTIONS[direction]]:
            row.append(on_by(w, step, moved))
            step = (factor * LATIN_RING[w[KEYS[key]]] + extra) % len(FULL)
        out.append(row[::DIRECTIONS[direction]])
    return out


def measure(job):
    name, lines, ring, size, moved, key, direction = job
    rng = random.Random(SEED)
    result = turned(lines, ring, size, moved, key, direction)
    dealt = [(r := turned(lines, dealt_ring(ring, rng), size, moved, key, direction))[0] - r[1] for _ in range(DEALT_RINGS)]
    return name, moved, key, direction, result, max(dealt)


def main():
    ways, jobs = list(product(MOVED, KEYS, DIRECTIONS)), []
    for hand in "AB":
        lines = [[one_sign(w) for w in line] for place, line in LINES.items() if LANGUAGE[place[0]] == hand and len(line) > 1]
        jobs += [(f"Voynich {hand}, {name}", lines, ring, max(ring.values()), *way) for name, ring in RINGS.items() for way in ways]
    for language in ("Latin", "Bavarian"):
        units = in_lines(syllables(language)[:sum(map(len, lines))], lines)
        jobs += [(f"{language}, step {f} x + {e}", written(units, *way, f, e), LATIN_RING, len(FULL), *way) for f, e in WRITTEN_STEPS for way in ways]
    with Pool() as pool:
        results = pool.map(measure, jobs, chunksize=1)
    for name, moved, key, direction, (before, after, setting, kinds, left), dealt in results:
        print(f"{name:32} {moved:6} key {key:5} {direction:9} {kinds:5} → {left:5} different, saved {before - after:6.3f}, dealt {dealt:6.3f}, step = {setting[0]} x place + {setting[1]}")


if __name__ == "__main__":
    main()
