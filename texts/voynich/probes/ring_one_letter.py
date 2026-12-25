#!/usr/bin/env python3
"""Wordy cipher, user's idea: every word writes ONE letter, the rest is decoration; no shift that changes with the situation.
Rules pick the carrying piece of each word; a search then finds the letter for every piece (several pieces may share one letter).
Check first: real Latin written one letter per word with the same number of pieces must be found again."""
import math
import random
import re
import sys
from collections import Counter
from multiprocessing import Pool

from ring_syllables import LATIN_WORDS, chance
from voynich_corpus import tokens

LENGTH, STEPS, STARTS, SEED, SHOWN, TOP_WORDS = 6000, 60000, 3, 1, 150, 60
LETTERS = "ABCDEFGILMNOPQRSTUX"
GLYPHS = re.compile(r"c[ktpf]h|[cs]h|[ktpf]|e+|i*n|i*r|qo|@\d+;|.")
GALLOWS = re.compile(r"c[ktpf]h|[ktpf]")
RULES = {
    "first sign": lambda g, w: g[0],
    "first sign after qo-/o-/y-": lambda g, w: (g[1:] or g)[0] if g[0] in ("qo", "o", "y") else g[0],
    "last sign": lambda g, w: g[-1],
    "gallows, else first sign": lambda g, w: next((x for x in g if GALLOWS.fullmatch(x)), g[0]),
    "number of signs": lambda g, w: str(len(g)),
    "first + last sign": lambda g, w: g[0] + "." + g[-1],
}


def score(text):
    return sum(map(chance, text, text[1:], text[2:])) / (len(text) - 2)


def solve(job):
    name, seed, pieces = job
    rng = random.Random(seed)
    kinds = sorted(set(pieces))
    key = {k: rng.choice(LETTERS) for k in kinds}
    read = lambda: "".join(key[p] for p in pieces)
    now = best = score(read())
    best_key = dict(key)
    for step in range(STEPS):
        kind, old = rng.choice(kinds), None
        old, key[kind] = key[kind], rng.choice(LETTERS)
        new = score(read()) if step % 1 == 0 else now
        heat = 0.05 * (1 - step / STEPS) + 1e-4
        if new >= now or rng.random() < math.exp((new - now) / heat):
            now = new
            if now > best:
                best, best_key = now, dict(key)
        else:
            key[kind] = old
    return name, best, best_key


def latin_check(kinds, rng):
    """Latin letters, each written by one of several pieces, as many pieces as the Voynich rule has"""
    text = "".join(LATIN_WORDS[5000:])[:LENGTH]
    letters = sorted(set(text))
    homophones = {c: [c] for c in letters}
    spare = [f"{c}{i}" for i, c in enumerate(rng.choices(text, k=max(0, kinds - len(letters))))]
    for s in spare:
        homophones[s[0]].append(s)
    return [rng.choice(homophones[c]) for c in text], text


def main():
    rng = random.Random(SEED)
    words = [t.word for t in tokens() if t.locus == "P"]
    start = len(words) // 3
    words = words[start:start + LENGTH]
    jobs, truth = [], {}
    top = {w for w, _ in Counter(words).most_common(TOP_WORDS)}
    texts = {name: [rule(GLYPHS.findall(w), w) for w in words] for name, rule in RULES.items()}
    texts[f"whole word ({TOP_WORDS} commonest, rest dropped)"] = [w for w in words if w in top]
    for name, pieces in list(texts.items()):
        kinds = len(set(pieces))
        if kinds > 200:
            continue
        check, plain = latin_check(kinds, rng)
        truth[f"Latin check for: {name}"] = plain
        texts[f"Latin check for: {name}"] = check
    for name, pieces in texts.items():
        jobs += [(name, SEED + s, pieces) for s in range(STARTS)]
    with Pool(6) as pool:
        found = pool.map(solve, jobs, chunksize=1)
    print(f"real Latin text scores {score(''.join(LATIN_WORDS[5000:])[:LENGTH]):.2f}\n")
    for name, pieces in texts.items():
        name_, value, key = max((f for f in found if f[0] == name), key=lambda f: f[1])
        reading = "".join(key[p] for p in pieces)
        extra = ""
        if name in truth:
            extra = f", letters right {sum(a == b for a, b in zip(reading, truth[name])) / len(reading):.0%}"
        print(f"### {name}: {len(set(pieces))} pieces, {value:.2f}{extra}\n  {reading[:SHOWN]}")
        if name not in truth:
            print("  " + " ".join(f"{k}={v}" for k, v in sorted(key.items(), key=lambda kv: -pieces.count(kv[0]))[:30]))
        print()


if __name__ == "__main__":
    sys.exit(main())
