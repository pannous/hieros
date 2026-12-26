#!/usr/bin/env python3
"""The shift of a word is set by a PLAIN letter of its neighbour, which the written text does not show (night shift 2026-12-26).
turn_back.py reads its cause from the written signs, so it cannot see this. Here the line is read word by word: each word turned back gives the
plain letter that turns back the next one. Step = factor x place of that letter + extra, every factor and extra tried (factor 1, extra 0 or 1 = the
letter itself, Isidore's next one). Read forwards or backwards in the line; the key is the neighbour's last or first letter.
Signs on one ring place count as the same sign, before and after. Fewer bits a word than unshifted = the shift is really there.
Beside it: rings with dealt places, and Latin and Bavarian syllables really written this way.
usage: PYTHONPATH=. python3 hidden_key.py > hidden_key.out
"pages": the shift runs on over the line ends through the whole page; the test texts start every page with another step nobody knows.
"table": no regular rule, every key letter has a step of its own, found by trying letter by letter from several random tables.
"starts": as "pages", but the unknown first step of every page is searched too. Needed where the key letter itself moves: a wrong start then
spoils the whole page, and "pages" misses real shifts. PYTHONPATH=. python3 hidden_key.py starts > hidden_key_starts.out
PYTHONPATH=. python3 hidden_key.py pages > hidden_key_pages.out; PYTHONPATH=. python3 hidden_key.py table > hidden_key_table.out"""
import random
import sys
from itertools import groupby, product
from multiprocessing import Pool

import numpy as np

from free_spellings import in_lines, one_sign, syllables
from letter_per_word import LANGUAGE
from own_or_next import FULL
from spell_key_without_x import LINES
from turn_back import HOMES, LATIN_RING, MOVED, USED_RINGS, VOYNICH_RING, dealt_ring, on_by

SEED, DEALT_RINGS = 1, 12
RESTARTS, ROUNDS, SLOW_DEALT_RINGS = 24, 6, 3
PAGE_ORDERS, UNSEEN = 2, .1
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
    grid, forms, letters = laid_out(lines, ring, size, moved, key, direction)
    settings = np.array(list(product(range(1, size), range(size))))
    return compared(grid, forms, letters, (settings[:, :1] * np.arange(size) + settings[:, 1:]) % size, settings)


def laid_out(lines, ring, size, moved, key, direction):
    """the text as a table of word numbers, one row a line, with its turned words"""
    lines = [line[::DIRECTIONS[direction]] for line in lines]
    kinds = {w: i for i, w in enumerate(dict.fromkeys(w for line in lines for w in line))}
    forms, letters = tables(kinds, ring, size, moved, key)
    grid = np.full((len(lines), max(map(len, lines))), -1)
    for i, line in enumerate(lines):
        grid[i, :len(line)] = [kinds[w] for w in line]
    return grid, forms, letters


def with_starts(lines, ring, size, moved, key, direction):
    """every page gets the first step that suits the words of the other pages best; an extra is only a common offset, except for factor -1"""
    grid, forms, letters = laid_out(lines, ring, size, moved, key, direction)
    pages, rng, best = [row[row >= 0] for row in grid], np.random.default_rng(SEED), (np.inf, None, 0)
    for factor, extra in [(f, 0) for f in range(1, size)] + [(size - 1, e) for e in range(1, size)]:
        read = []
        for page in pages:
            step, columns = np.arange(size), []
            for word in page:
                columns.append(forms[step, word])
                step = (factor * letters[step, word] + extra) % size
            read.append(np.array(columns).T)
        for _ in range(PAGE_ORDERS):
            count, chosen = np.zeros(forms.max() + 1), {}
            for _ in range(ROUNDS):
                before = dict(chosen)
                for i in rng.permutation(len(pages)):
                    if i in chosen:
                        np.subtract.at(count, read[i][chosen[i]], 1)
                    chosen[i] = int(np.log2(count[read[i]] + UNSEEN).sum(axis=1).argmax())
                    np.add.at(count, read[i][chosen[i]], 1)
                if chosen == before:
                    break
            words = np.concatenate([read[i][s] for i, s in chosen.items()])
            best = min(best, (bits(words), (factor, extra), len(np.unique(words))))
    plain = forms[0, np.concatenate(pages)]
    return bits(plain), *best[:2], len(np.unique(plain)), best[2]


def read_with(grid, forms, letters, steps):
    """the turned words for each table of steps (one row a table, one column a key letter)"""
    step, read, row = np.zeros((len(steps), len(grid)), np.int32), [], np.arange(len(steps))[:, None]
    for words in grid.T:
        there = words >= 0
        read.append(forms[step[:, there], words[there]])
        plain = letters[step, np.where(there, words, 0)]
        step = steps[row, plain]
    return np.concatenate(read, axis=1)


def compared(grid, forms, letters, steps, settings):
    read = read_with(grid, forms, letters, steps)
    plain_bits, all_bits = bits(forms[0, grid[grid >= 0]]), np.array([bits(r) for r in read])
    best = all_bits.argmin()
    return plain_bits, all_bits[best], tuple(map(int, settings[best])), len(np.unique(forms[0, grid[grid >= 0]])), len(np.unique(read[best]))


def free_table(lines, ring, size, moved, key, direction):
    """the best table of steps, letter by letter from random starts"""
    grid, forms, letters = laid_out(lines, ring, size, moved, key, direction)
    rng, best = np.random.default_rng(SEED), (np.inf, None)
    for _ in range(RESTARTS):
        table, now = rng.integers(0, size, size), np.inf
        for _ in range(ROUNDS):
            before = now
            for letter in rng.permutation(size):
                tries = np.tile(table, (size, 1))
                tries[:, letter] = np.arange(size)
                found = [bits(r) for r in read_with(grid, forms, letters, tries)]
                table, now = tries[int(np.argmin(found))], min(found)
            if now == before:
                break
        best = min(best, (now, tuple(map(int, table))))
    return compared(grid, forms, letters, np.array([best[1]]), np.array([best[1]]))


def written(lines, moved, key, direction, steps, starts=None):
    out = []
    for i, line in enumerate(lines):
        row, step = [], starts[i] if starts else 0
        for w in line[::DIRECTIONS[direction]]:
            row.append(on_by(w, step, moved))
            step = steps[LATIN_RING[w[KEYS[key]]]]
        out.append(row[::DIRECTIONS[direction]])
    return out


def measure(job):
    search, name, lines, ring, size, moved, key, direction = job
    rng = random.Random(SEED)
    result = search(lines, ring, size, moved, key, direction)
    dealt = [(r := search(lines, dealt_ring(ring, rng), size, moved, key, direction))[0] - r[1] for _ in range(DEALT_RINGS if search is turned else SLOW_DEALT_RINGS)]
    return name, moved, key, direction, result, max(dealt)


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "lines"
    search, ways, jobs, rng = {"table": free_table, "starts": with_starts}.get(mode, turned), list(product(MOVED, KEYS, DIRECTIONS)), [], random.Random(SEED)
    by_page = mode in ("pages", "starts")
    if mode == "starts":
        ways = [way for way in ways if way[0] in ("all", way[1])]
    for hand in "AB":
        lines = {place: [one_sign(w) for w in line] for place, line in LINES.items() if LANGUAGE[place[0]] == hand and len(line) > 1}
        lines = [[w for place in same for w in lines[place]] for _, same in groupby(lines, key=lambda place: place[0])] if by_page else list(lines.values())
        jobs += [(search, f"Voynich {hand}, {name}", lines, ring, max(ring.values()), *way) for name, ring in RINGS.items() for way in ways]
    for language in ("Latin", "Bavarian"):
        units = in_lines(syllables(language)[:sum(map(len, lines))], lines)
        rules = {f"step {f} x + {e}": [(f * place + e) % len(FULL) for place in range(len(FULL))] for f, e in WRITTEN_STEPS}
        if mode == "table":
            rules = {"free table": [rng.randrange(len(FULL)) for _ in FULL]}
        starts = [rng.randrange(len(FULL)) for _ in units] if by_page else None
        jobs += [(search, f"{language}, {rule}", written(units, *way, steps, starts), LATIN_RING, len(FULL), *way) for rule, steps in rules.items() for way in ways]
    with Pool() as pool:
        results = pool.map(measure, jobs, chunksize=1)
    for name, moved, key, direction, (before, after, setting, kinds, left), dealt in results:
        print(f"{name:32} {moved:6} key {key:5} {direction:9} {kinds:5} → {left:5} different, saved {before - after:6.3f}, dealt {dealt:6.3f}, "
              + (f"steps {' '.join(map(str, setting))}" if mode == "table" else f"step = {setting[0]} x place + {setting[1]}"))


if __name__ == "__main__":
    main()
