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
from ring_syllables import LATIN_WORDS, interpolated_chance, trigram_chance
from scribal_ties import GERMAN_SYLLABLE, SYLLABLE, syllabified
from word_kinds import STEPS as KIND_STEPS
from voynich_corpus import tokens

LENGTH, STEPS, STARTS, SEED, SHOWN, TOP_WORDS = 6000, 60000, 3, 1, 150, 60
SYLLABLE_STEPS, SYLLABLE_STARTS = 200000, 6  # the one-to-one syllable search depends on its start
MAX_PIECES, WORKERS, TOP_KINDS, TOP_SYLLABLES, REAL_OFFSET = 200, 8, 60, 60, 30000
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
SYLLABLES = {"Latin": syllabified([w.lower() for w in TARGETS["Latin"]], SYLLABLE),
             "Bavarian": syllabified([w.lower() for w in TARGETS["Bavarian"]], GERMAN_SYLLABLE)}
STREAMS = {f"{t} syllables": [x.upper() for x in units] for t, units in SYLLABLES.items()} | {
    f"{t} words": words for t, words in TARGETS.items()}  # big units, read one-to-one
CHOICES = {"letters": list(LETTERS)} | {
    name: [x for x, _ in Counter(units).most_common(TOP_SYLLABLES)] for name, units in STREAMS.items()}
REAL = {(t, "letters"): list("".join(words)) for t, words in TARGETS.items()} | {
    (name.split()[0], name): units for name, units in STREAMS.items()}
CHANCES = {scale: (trigram_chance if scale[1] == "letters" else interpolated_chance)(units) for scale, units in REAL.items()}


def score(units, scale):
    """mean log2 chance of each unit after the two before, letters or syllables (scale = (target, choices))"""
    chance = CHANCES[scale]
    return sum(map(chance, units, units[1:], units[2:])) / (len(units) - 2)


def solve(job):
    name, target, seed, pieces, choice_name = job
    rng, choices = random.Random(seed), CHOICES[choice_name]
    kinds = sorted(set(pieces))
    key = {k: rng.choice(choices) for k in kinds}
    one_to_one = choice_name != "letters"  # syllables: many-to-one keys collapse onto a few frequent syllables
    if one_to_one:  # start from frequency rank, move by swapping two pieces' syllables
        ranked = [k for k, _ in Counter(pieces).most_common()]
        key = {k: choices[i] for i, k in enumerate(ranked)}
    scale = (target, choice_name)
    read = lambda: [key[p] for p in pieces]
    now = best = score(read(), scale)
    best_key = dict(key)
    steps = SYLLABLE_STEPS if one_to_one else STEPS
    for step in range(steps):
        kind, other = rng.sample(kinds, 2)
        old = key[kind], key[other]
        if one_to_one:
            key[kind], key[other] = key[other], key[kind]
        else:
            key[kind] = rng.choice(choices)
        new = score(read(), scale)
        heat = 0.05 * (1 - step / steps) + 1e-4
        if new >= now or rng.random() < math.exp((new - now) / heat):
            now = new
            if now > best:
                best, best_key = now, dict(key)
        else:
            key[kind], key[other] = old
    return name, target, best, best_key


def plain_check(kinds, target, choices, rng):
    """target letters or syllables, each written by one of several pieces, as many pieces as the Voynich rule has"""
    units = list("".join(TARGETS[target][5000:])) if choices == "letters" else STREAMS[choices][3000:]
    allowed = set(CHOICES[choices])
    units = [u for u in units if u in allowed][:LENGTH]
    homophones = {u: [u] for u in set(units)}
    for i, u in enumerate(rng.choices(units, k=max(0, kinds - len(homophones)))):
        homophones[u].append(f"{u}|{i}")
    return [rng.choice(homophones[u]) for u in units], units


def word_kind(word):
    for _, rules in KIND_STEPS:
        for pattern, value in rules:
            word = re.sub(pattern, value, word)
    return word


def kind_text(words):
    top = {k for k, _ in Counter(map(word_kind, words)).most_common(TOP_KINDS)}
    return [k for k in map(word_kind, words) if k in top]


def carry_texts(words):
    glyphs = [GLYPHS.findall(w) for w in words]
    return {name: [rule(g, before) for g, before in zip(glyphs, [[]] + glyphs)] for name, rule in CARRY_RULES.items()}


def big_unit(name):
    return next((u for u in ("syllable", "word") if f"= {u}" in name), None)


def choices_for(name, target):
    return f"{target} {big_unit(name)}s" if big_unit(name) else "letters"


def main():
    rng = random.Random(SEED)
    words = [t.word for t in tokens() if t.locus == "P"]
    start = len(words) // 3
    words = words[start:start + LENGTH]
    top = {w for w, _ in Counter(words).most_common(TOP_WORDS)}
    texts = {name: [rule(GLYPHS.findall(w), w) for w in words] for name, rule in RULES.items()}
    texts[f"whole word ({TOP_WORDS} commonest, rest dropped)"] = [w for w in words if w in top]
    texts.update(carry_texts(words))
    for unit in ("syllable", "word"):
        texts[f"word kind = {unit} ({TOP_KINDS} commonest kinds, rest dropped)"] = kind_text(words)
    if len(sys.argv) > 1:
        texts = {name: pieces for name, pieces in texts.items() if sys.argv[1] in name}
    texts.update({f"{name}, read backwards": pieces[::-1] for name, pieces in list(texts.items())})
    jobs, truth = [], {}
    for target in TARGETS:
        runs = {name: pieces for name, pieces in texts.items() if len(set(pieces)) <= MAX_PIECES}
        for name, pieces in list(runs.items()):
            if "backwards" not in name:
                check, plain = plain_check(len(set(pieces)), target, choices_for(name, target), rng)
                truth[f"{target} check for: {name}"], runs[f"{target} check for: {name}"] = plain, check
        jobs += [(name, target, SEED + s, pieces, choices_for(name, target)) for name, pieces in runs.items()
                 for s in range(SYLLABLE_STARTS if big_unit(name) else STARTS)]
    with Pool(WORKERS) as pool:
        found = pool.map(solve, jobs, chunksize=1)
    best = {}
    for name, target, value, key in found:
        if (name, target) not in best or value > best[name, target][0]:
            best[name, target] = value, key
    pieces_of = dict(texts) | {job[0]: job[3] for job in jobs}
    for target in TARGETS:
        real = ", ".join(f"{c} {score(u[REAL_OFFSET:REAL_OFFSET + LENGTH], (t, c)):.2f}" for (t, c), u in REAL.items() if t == target)
        print(f"======== {target}: real text scores {real}\n")
        for (name, t), (value, key) in best.items():
            if t != target:
                continue
            pieces = pieces_of[name]
            reading = [key[p] for p in pieces]
            extra = ""
            if name in truth:
                extra = f", units right {sum(a == b for a, b in zip(reading, truth[name])) / len(reading):.0%}"
            shown = ("·" if big_unit(name) else "").join(reading)
            print(f"### {name}: {len(set(pieces))} pieces, {value:.2f}{extra}\n  {shown[:SHOWN]}")
            if "check" not in name:
                print("  " + " ".join(f"{k}={v}" for k, v in sorted(key.items(), key=lambda kv: -pieces.count(kv[0]))[:30]))
            print()


if __name__ == "__main__":
    sys.exit(main())
