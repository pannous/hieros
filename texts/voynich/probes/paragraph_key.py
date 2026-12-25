#!/usr/bin/env python3
"""Is the opening of a paragraph a key that sets its word pool, as the capital letters announce a new disk setting in Alberti's cipher (1466)?
Paragraphs on different leaves, same section and same Currier language: do two that open alike share more words and near twins than two that open differently?
The first line is left out of the comparison. Chance: the openings are shuffled among the paragraphs of the same section, language and scribe."""
import random
import sys
from collections import defaultdict
from itertools import combinations

from recipe_repetition import near_twins
from voynich_corpus import tokens

SHUFFLES, SEED, MIN_WORDS = 200, 1, 12
OPENINGS = {"first sign": lambda w: w[0], "first two signs": lambda w: w[:2], "gallows in first word": lambda w: next((c for c in w if c in "ktpf"), "-"),
            "last sign of first word": lambda w: w[-1], "last two signs": lambda w: w[-2:]}


def paragraphs():
    found = []
    for t in tokens():
        if t.locus != "P":
            continue
        if t.para_start and t.line_pos in ("first", "only"):
            found.append({"group": (t.I, t.L, t.H), "leaf": t.folio[:-1] if t.folio[-1] in "rv" else t.folio, "first": t.word, "line": t.line, "words": set()})
        elif found and t.line != found[-1]["line"]:
            found[-1]["words"].add(t.word)
    return [p for p in found if len(p["words"]) >= MIN_WORDS]


def shared(a, b):
    """share of all word pairs that are equal or near twins"""
    return sum(x == y or near_twins(x, y) for x in a for y in b) / (len(a) * len(b))


def average(pairs, openings):
    values = [value for i, j, value in pairs if openings[i] == openings[j]]
    return 100 * sum(values) / len(values), len(values)


def main():
    rng, found, groups = random.Random(SEED), paragraphs(), defaultdict(list)
    for i, p in enumerate(found):
        groups[p["group"]].append(i)
    pairs = [(i, j, shared(found[i]["words"], found[j]["words"])) for members in groups.values() for i, j in combinations(members, 2)
             if found[i]["leaf"] != found[j]["leaf"]]
    print(f"{len(found)} paragraphs, {len(pairs)} pairs on different leaves, equal or near-twin word pairs {100 * sum(v for *_, v in pairs) / len(pairs):.3f} %")
    print(f"{'same opening by':26}{'pairs':>8}{'real %':>9}{'shuffled %':>12}{'shuffles as high':>18}")
    for name, opening in OPENINGS.items():
        real = [opening(p["first"]) for p in found]
        value, count = average(pairs, real)
        chance = []
        for _ in range(SHUFFLES):
            mixed = real[:]
            for members in groups.values():
                for i, j in zip(members, rng.sample(members, len(members))):
                    mixed[i] = real[j]
            chance.append(average(pairs, mixed)[0])
        print(f"{name:26}{count:8}{value:9.3f}{sum(chance) / SHUFFLES:12.3f}{sum(c >= value for c in chance):12} of {SHUFFLES}")


if __name__ == "__main__":
    sys.exit(main())
