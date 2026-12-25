#!/usr/bin/env python3
"""Is the filler of a slot (e-run, a, o, y) decided by the sign before it? Share of the filler's uncertainty removed by
the sign before, and by what follows; Latin and Bavarian vowels between letters as controls. Chance: fillers dealt again."""
import random
import re
from collections import Counter, defaultdict
from itertools import combinations
from math import log2

from ring_dot_vowels import german_words
from ring_syllables import LATIN_WORDS
from voynich_corpus import tokens

SEED = 57
MIN_USES = 100
EDGE = "#"
VOYNICH_UNIT = re.compile(r"c[ktpf]h|[cs]h|e+|i+[nrlms]?|@\d+;|.")
RUNS_BY_LENGTH = {"e", "ee", "eee"}
LATIN_VOWELS = set("aeiou")


def entropy(counts):
    n = sum(counts.values())
    return -sum(c / n * log2(c / n) for c in counts.values())


def removed(pairs):
    groups = defaultdict(Counter)
    for context, filler in pairs:
        groups[context][filler] += 1
    whole = entropy(Counter(f for _, f in pairs))
    return 1 - sum(sum(c.values()) * entropy(c) for c in groups.values()) / len(pairs) / whole


def report(name, words, fillers):
    """words: lists of units; slot = a filler with a non-filler or the word start before it"""
    slots = [(b, f, a) for w in words for b, f, a in zip([EDGE, *w], w, [*w[1:], EDGE])
             if f in fillers and b not in fillers and b != EDGE]
    dealt = [f for _, f, _ in slots]
    random.Random(SEED).shuffle(dealt)
    for side, contexts in (("before", [s[0] for s in slots]), ("after", [s[2] for s in slots])):
        print(f"{name:22}{len(slots):7} slots  sign {side:6} removes {removed(list(zip(contexts, [s[1] for s in slots]))):5.1%}"
              f"  (dealt {removed(list(zip(contexts, dealt))):.1%})")
    return slots


def show_table(side, pairs):
    table = defaultdict(Counter)
    for neighbour, filler in pairs:
        table[neighbour][filler] += 1
    print(f"\n{side:6}   uses     e     a     o     y")
    for neighbour, c in sorted(table.items(), key=lambda x: -x[1].total()):
        if c.total() >= MIN_USES:
            print(f"{neighbour:6}{c.total():7}" + "".join(f"{c[f] / c.total():6.0%}" for f in "eaoy"))


def main():
    voynich = [VOYNICH_UNIT.findall(t.word) for t in tokens() if t.locus == "P"]
    merged = [["e" if u in RUNS_BY_LENGTH else u for u in w] for w in voynich]
    slots = report("Voynich e a o y", merged, set("eaoy"))
    report("Voynich e a", merged, set("ea"))
    report("Voynich e ee eee", voynich, RUNS_BY_LENGTH)
    for name, words in (("Latin", LATIN_WORDS), ("Bavarian", list(german_words()))):
        letters = [list(w.lower()) for w in words]
        report(name, letters, LATIN_VOWELS)
        for pair in combinations(sorted(LATIN_VOWELS), 2):
            report(f"  {name} {' '.join(pair)}", letters, set(pair))
    show_table("before", [(b, f) for b, f, _ in slots])
    show_table("after", [(a, f) for _, f, a in slots])


if __name__ == "__main__":
    main()
