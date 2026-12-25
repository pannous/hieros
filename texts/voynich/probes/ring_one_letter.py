#!/usr/bin/env python3
"""Wordy cipher, user's idea: every word writes ONE letter, the rest is decoration; no shift that changes with the situation.
Rules pick the carrying piece of each word; a search then finds the letter for every piece (several pieces may share one letter).
Check first: real Latin written one letter per word with the same number of pieces must be found again.
Carry-over rules: the carrying piece is paired with the class of the previous word's ending, so any shift the ending
puts on the next word (Isidore's next letter, a ring turn) is inside the free key. Targets: Latin and Bavarian (Megenberg),
each line read forwards and backwards. Optional argument: run only the rules whose name contains it."""
import math
import random
import re
import sys
from collections import Counter
from multiprocessing import Pool

from ring_dot_vowels import german_words
from ring_syllables import LATIN_WORDS, trigram_chance
from voynich_corpus import tokens

LENGTH, STEPS, STARTS, SEED, SHOWN, TOP_WORDS = 6000, 60000, 3, 1, 150, 60
MAX_PIECES, WORKERS = 200, 8
LETTERS = "ABCDEFGHIKLMNOPQRSTUWXZ"
GLYPHS = re.compile(r"c[ktpf]h|[cs]h|[ktpf]|e+|i*n|i*r|qo|@\d+;|.")
GALLOWS = re.compile(r"c[ktpf]h|[ktpf]")
ENDING_CLASS = {"y": "y", "o": "y", "d": "y", "n": "n", "r": "n", "s": "n", "l": "l"}


def core(g):
    return (g[1:] or g)[0] if g[0] in ("qo", "o", "y") else g[0]


def ending_class(g):
    return ENDING_CLASS.get((g or ["#"])[-1][-1], "other")


CARRY_RULES = {
    "core + previous ending class": lambda g, before: core(g) + "/" + ending_class(before),
    "core + previous ending is -y/-o/-d": lambda g, before: core(g) + "/" + str(ending_class(before) == "y"),
    "across the space: previous ending class + first sign": lambda g, before: ending_class(before) + "." + g[0],
    "across the space: previous last sign + first sign": lambda g, before: (before or ["#"])[-1] + "." + g[0],
}
RULES = {
    "first sign": lambda g, w: g[0],
    "first sign after qo-/o-/y-": lambda g, w: (g[1:] or g)[0] if g[0] in ("qo", "o", "y") else g[0],
    "last sign": lambda g, w: g[-1],
    "gallows, else first sign": lambda g, w: next((x for x in g if GALLOWS.fullmatch(x)), g[0]),
    "number of signs": lambda g, w: str(len(g)),
    "first + last sign": lambda g, w: g[0] + "." + g[-1],
}


TARGETS = {"Latin": [w.upper() for w in LATIN_WORDS], "Bavarian": german_words()}
CHANCES = {name: trigram_chance("".join(words)) for name, words in TARGETS.items()}


def score(text, target):
    chance = CHANCES[target]
    return sum(map(chance, text, text[1:], text[2:])) / (len(text) - 2)


def solve(job):
    name, target, seed, pieces = job
    rng = random.Random(seed)
    kinds = sorted(set(pieces))
    key = {k: rng.choice(LETTERS) for k in kinds}
    read = lambda: "".join(key[p] for p in pieces)
    now = best = score(read(), target)
    best_key = dict(key)
    for step in range(STEPS):
        kind = rng.choice(kinds)
        old, key[kind] = key[kind], rng.choice(LETTERS)
        new = score(read(), target)
        heat = 0.05 * (1 - step / STEPS) + 1e-4
        if new >= now or rng.random() < math.exp((new - now) / heat):
            now = new
            if now > best:
                best, best_key = now, dict(key)
        else:
            key[kind] = old
    return name, target, best, best_key


def plain_check(kinds, target, rng):
    """target letters, each written by one of several pieces, as many pieces as the Voynich rule has"""
    text = "".join(TARGETS[target][5000:])[:LENGTH]
    letters = sorted(set(text))
    homophones = {c: [c] for c in letters}
    spare = [f"{c}{i}" for i, c in enumerate(rng.choices(text, k=max(0, kinds - len(letters))))]
    for s in spare:
        homophones[s[0]].append(s)
    return [rng.choice(homophones[c]) for c in text], text


def carry_texts(words):
    glyphs = [GLYPHS.findall(w) for w in words]
    return {name: [rule(g, before) for g, before in zip(glyphs, [[]] + glyphs)] for name, rule in CARRY_RULES.items()}


def main():
    rng = random.Random(SEED)
    words = [t.word for t in tokens() if t.locus == "P"]
    start = len(words) // 3
    words = words[start:start + LENGTH]
    top = {w for w, _ in Counter(words).most_common(TOP_WORDS)}
    texts = {name: [rule(GLYPHS.findall(w), w) for w in words] for name, rule in RULES.items()}
    texts[f"whole word ({TOP_WORDS} commonest, rest dropped)"] = [w for w in words if w in top]
    texts.update(carry_texts(words))
    if len(sys.argv) > 1:
        texts = {name: pieces for name, pieces in texts.items() if sys.argv[1] in name}
    texts.update({f"{name}, read backwards": pieces[::-1] for name, pieces in list(texts.items())})
    jobs, truth = [], {}
    for target in TARGETS:
        runs = {name: pieces for name, pieces in texts.items() if len(set(pieces)) <= MAX_PIECES}
        for name, pieces in list(runs.items()):
            if "backwards" not in name:
                check, plain = plain_check(len(set(pieces)), target, rng)
                truth[f"{target} check for: {name}"], runs[f"{target} check for: {name}"] = plain, check
        jobs += [(name, target, SEED + s, pieces) for name, pieces in runs.items() for s in range(STARTS)]
    with Pool(WORKERS) as pool:
        found = pool.map(solve, jobs, chunksize=1)
    best = {}
    for name, target, value, key in found:
        if (name, target) not in best or value > best[name, target][0]:
            best[name, target] = value, key
    pieces_of = dict(texts) | {name: pieces for name, _, _, pieces in jobs}
    for target in TARGETS:
        print(f"======== {target}: real text scores {score(''.join(TARGETS[target][5000:])[:LENGTH], target):.2f}\n")
        for (name, t), (value, key) in best.items():
            if t != target:
                continue
            pieces = pieces_of[name]
            reading = "".join(key[p] for p in pieces)
            extra = ""
            if name in truth:
                plain = truth[name]
                extra = f", letters right {sum(a == b for a, b in zip(reading, plain)) / len(reading):.0%}"
            print(f"### {name}: {len(set(pieces))} pieces, {value:.2f}{extra}\n  {reading[:SHOWN]}")
            if "check" not in name:
                print("  " + " ".join(f"{k}={v}" for k, v in sorted(key.items(), key=lambda kv: -pieces.count(kv[0]))[:30]))
            print()


if __name__ == "__main__":
    sys.exit(main())
