#!/usr/bin/env python3
"""Two questions of notes/theories/ring_to_script.md, scored by how Latin the letter groups look (three letters in a row).
1. Which signs would be E and I? The good shapes keep their letters, the other signs are free; the best table is searched.
2. Does a rule done by hand turn the ring letters into Latin? The ring is turned by fixed steps for each sign, word or line.
3. Does it help to change between the Latin and the Greek row, with every sign, word or line?
All are also run on real Latin written the same way, to show that the method finds a true answer.

usage: ring_to_script_rules.py"""

import itertools
import random
from collections import Counter

import numpy as np

from ring_mapping import HOMES, LATIN, RING
from ring_to_script import latin_text, text_lines, units

ALPHABET = LATIN + " "
SIZE = len(LATIN)
KEPT = {"l": "A", "d": "B", "v": "D", "c": "S", "t": "M"}  # the shapes that fit the line before
MISSING_LETTERS = str.maketrans("KQZXH", "CCSS ")  # Latin letters outside the 17
RESTARTS, STEPS, SHUFFLES, SEED = 12, 6000, 20, 1
RULE_LINES, STEP_RANGE = 120, range(SIZE)
GREEK = "ABGDESICLMNOPRSTF"  # the 17 Greek letters by their sound in Latin letters: Z = S, K = C, Phi = F
CHANGES = ["sign", "word", "line"]


def seventeen(word):
    return word.translate(MISSING_LETTERS).replace(" ", "")


def trigram_table(words):
    text = np.array([ALPHABET.index(c) for c in " " + " ".join(words) + " "])
    counts = np.full((SIZE + 1,) * 3, 0.1)
    np.add.at(counts, (text[:-2], text[1:-1], text[2:]), 1)
    return np.log(counts / counts.sum(axis=2, keepdims=True))


def sign_triples(words):
    """three signs in a row with their count, words separated by a blank"""
    text = [" "] + [s for w in words for s in [*w, " "]]
    signs = sorted(set(text) - {" "})
    number = {s: i for i, s in enumerate(signs)} | {" ": len(signs)}
    counts = Counter(zip(*([number[s] for s in text[i:]] for i in range(3))))
    return signs, np.array(list(counts)), np.array(list(counts.values()))


def solve(words, latin, kept, rng):
    """best one-to-one table by swapping letters; kept signs stay as they are"""
    signs, triples, weights = sign_triples(words)
    free = [i for i, s in enumerate(signs) if s not in kept]
    spare = [LATIN.index(c) for c in LATIN if c not in kept.values()]
    best = (-1e9, None)
    for _ in range(RESTARTS):
        pool = rng.sample(spare, len(spare))
        table = np.array([LATIN.index(kept[s]) if s in kept else -1 for s in signs] + [SIZE])
        table[free] = pool[: len(free)]
        rest = pool[len(free):]

        def score(t):
            return (latin[tuple(t[triples].T)] * weights).sum() / weights.sum()

        now = score(table)
        for _ in range(STEPS):
            trial, left = table.copy(), rest[:]
            i = rng.choice(free)
            j = rng.randrange(len(free) + len(left))
            if j < len(free):
                trial[[i, free[j]]] = trial[[free[j], i]]
            else:
                trial[i], left[j - len(free)] = left[j - len(free)], trial[i]
            if (value := score(trial)) > now:
                table, rest, now = trial, left, value
        best = max(best, (now, {s: LATIN[table[i]] for i, s in enumerate(signs)}), key=lambda b: b[0])
    return best


def rule_arrays(lines, slots):
    """slot, sign number in the word, word number, line number; -1 = blank"""
    rows = [(-1, 0, 0, 0)]
    for y, words in enumerate(lines):
        for x, word in enumerate(words):
            rows += [(slots[s], i, x, y) for i, s in enumerate(word)] + [(-1, 0, 0, 0)]
    return np.array(rows).T


def best_rule(lines, slots, latin):
    """letter = slot + start + a * sign + b * word + c * line, all steps 0..16"""
    slot, *places = rule_arrays(lines, slots)
    blank = slot < 0
    best = (-1e9, None)
    for direction, a, b, c in itertools.product((1, -1), STEP_RANGE, STEP_RANGE, (0, 1, SIZE - 1)):
        turned = direction * slot + a * places[0] + b * places[1] + c * places[2]
        for start in range(SIZE):
            text = np.where(blank, SIZE, (turned + start) % SIZE)
            value = latin[text[:-2], text[1:-1], text[2:]].mean()
            if value > best[0]:
                best = (value, (direction, a, b, c, start))
    return best


def best_alternation(lines, slots, latin):
    """the row changes with every sign of a word, every word of a line or every line; any start on the ring"""
    slot, *places = rule_arrays(lines, slots)
    rows = np.array([[ALPHABET.index(c) for c in row] for row in (LATIN, GREEK)])
    best = (-1e9, None)
    for (change, place), first, start in itertools.product(zip(CHANGES, places), (0, 1), STEP_RANGE):
        text = np.where(slot < 0, SIZE, rows[(place + first) % 2, (slot + start) % SIZE])
        value = latin[text[:-2], text[1:-1], text[2:]].mean()
        best = max(best, (value, f"change every {change}, {('Latin', 'Greek')[first]} first, start {start}"), key=lambda b: b[0])
    return best


def alternated(lines, start):
    """real Latin written by changing rows with every sign; a letter missing from one row is taken from the other"""
    def place(letter, i):
        row, other = (LATIN, GREEK) if i % 2 == 0 else (GREEK, LATIN)
        return str(((row if letter in row else other).index(letter) - start) % SIZE)
    return [[[place(c, i) for i, c in enumerate(w)] for w in ws] for ws in lines]


def ring_slots():
    slots = {}
    for place, signs in enumerate(RING):
        for sign in [signs] if signs.startswith("@") else signs:
            slots.setdefault(sign, place)
    return slots | {s: p - 1 for s, p in HOMES.items()}


def main():
    rng = random.Random(SEED)
    latin_words = [w for w in map(seventeen, latin_text()) if w and set(w) <= set(LATIN)]
    held_out, training = latin_words[:6000], latin_words[6000:]
    latin = trigram_table(training)
    slots = ring_slots()
    lines = [[u for w in ws if (u := units(w)) and set(u) <= set(slots)] for ws in text_lines().values()]
    words = [w for line in lines for w in line]

    print("== 1. best table by search (higher = more like Latin)")
    secret = dict(zip(LATIN, rng.sample(LATIN, SIZE)))
    coded = [[secret[c] for c in w] for w in held_out]
    value, table = solve(coded, latin, {}, rng)
    right = sum(table.get(secret[c]) == c for c in LATIN)
    print(f"real Latin in secret signs: {value:.2f}, {right} of {SIZE} letters found")
    common = Counter(s for w in words for s in w)
    frequent = {s for s, n in common.items() if n >= 100}
    sample = [w for w in words if set(w) <= frequent]
    results = {}
    for name, kept in (("all signs free", {}), ("good shapes kept", KEPT)):
        value, table = solve(sample, latin, {s: c for s, c in kept.items() if s in frequent}, rng)
        results[name] = table
        print(f"Voynich, {name}: {value:.2f}  " + " ".join(f"{s}={table[s]}" for s, _ in common.most_common() if s in table))
        for line in lines[200:203]:
            print("    " + " ".join("".join(table.get(s, "?") for s in w) for w in line))

    print("== 2. turning the ring by hand (a per sign, b per word, c per line)")
    part = lines[:: max(1, len(lines) // RULE_LINES)][:RULE_LINES]
    a, b, c, start = 3, 5, 1, 2
    count = sum(map(len, part))
    source = iter(held_out)
    latin_lines = [[next(source) for _ in line] for line in part]
    coded = [[[str((LATIN.index(ch) - start - a * i - b * x - c * y) % SIZE) for i, ch in enumerate(w)] for x, w in enumerate(ws)] for y, ws in enumerate(latin_lines)]
    print(f"real Latin turned the same way ({count} words):", best_rule(coded, {str(i): i for i in range(SIZE)}, latin))
    print("Voynich with the ring order:", best_rule(part, slots, latin))
    luck = []
    for _ in range(SHUFFLES):
        order = rng.sample(range(SIZE), SIZE)
        luck.append(best_rule(part, {s: order[p] for s, p in slots.items()}, latin)[0])
    print(f"shuffled rings, best rule each: {' '.join(f'{v:.2f}' for v in sorted(luck))}")

    print("== 3. changing between the Latin and the Greek row")
    numbers = {str(i): i for i in range(SIZE)}
    print("real Latin written so:", best_alternation(alternated(latin_lines, start), numbers, latin))
    print("Voynich with the ring order:", best_alternation(lines, slots, latin))
    luck = []
    for _ in range(SHUFFLES):
        order = rng.sample(range(SIZE), SIZE)
        luck.append(best_alternation(lines, {s: order[p] for s, p in slots.items()}, latin)[0])
    print(f"shuffled rings, best each: {' '.join(f'{v:.2f}' for v in sorted(luck))}")


if __name__ == "__main__":
    main()
