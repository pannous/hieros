#!/usr/bin/env python3
"""Tests of the f57v alphabet in the text.
1. grouping(): do the 6 triads (qi of 3 hou) behave alike? And the columns (1st, 2nd, 3rd member of each triad), the
   shape of the 18 dhatu listed per sense)? And
   three consecutive sextets (the dhatu listed as 6 organs, 6 objects, 6 consciousnesses)? Order-dependent: only meaningful for such readings.
2. stroke_tails(): abugida test (order-free): if the alphabet signs are radicals and the strokes e a i n h are
   vowel-like marks, every radical should take roughly the same stroke tails."""
import math
import random
from collections import Counter, defaultdict
from voynich_corpus import GLYPH, tokens

# 18 positions with 󿑫 split into i + n (󿑩 = @169 kept whole); EVA codes in ring order
TRIADS = [["o", "l", "d"], ["r", "v", "x"], ["k", "m", "p"], ["@169;", "t", "r"], ["@170;", "i", "n"], ["y", "c", "@172;"]]
MIN_TOKENS = 200
PERMUTATIONS = 20000
RADICALS = {"o", "l", "d", "r", "v", "x", "k", "m", "p", "t", "y", "c", "s", "q", "f", "g"}
STROKES = {"e", "a", "i", "n", "h"}
TAIL_COLUMNS, MIN_RADICAL_TOKENS = 12, 300


def profiles():
    profile = defaultdict(Counter)
    for token in tokens():
        glyphs = ["#"] + GLYPH.findall(token.word) + ["#"]
        for i in range(1, len(glyphs) - 1):
            g = glyphs[i]
            profile[g]["L" + glyphs[i - 1]] += 1
            profile[g]["R" + glyphs[i + 1]] += 1
    return profile


def cosine(a, b):
    dot = sum(a[k] * b[k] for k in a if k in b)
    return dot / (math.sqrt(sum(v * v for v in a.values())) * math.sqrt(sum(v * v for v in b.values())))


def mean_within(groups, sim):
    pairs = [sim[a, b] for g in groups for i, a in enumerate(g) for b in g[i + 1:] if a != b]
    return sum(pairs) / len(pairs)


def stroke_tails():
    tails = defaultdict(Counter)
    for token in tokens():
        glyphs, i = GLYPH.findall(token.word), 0
        while i < len(glyphs):
            j = i + 1
            if glyphs[i] in RADICALS:
                while j < len(glyphs) and glyphs[j] in STROKES:
                    j += 1
                tails[glyphs[i]]["".join(glyphs[i + 1:j]) or "-"] += 1
            i = j
    columns = [k for k, _ in sum(tails.values(), Counter()).most_common(TAIL_COLUMNS)]
    print("\nstroke tail % per radical\n           " + " ".join(f"{k:>6}" for k in columns))
    for radical in sorted(tails, key=lambda r: -sum(tails[r].values())):
        n = sum(tails[radical].values())
        if n >= MIN_RADICAL_TOKENS:
            print(f"{radical:3} {n:6} " + " ".join(f"{100 * tails[radical][k] / n:6.1f}" for k in columns))


def grouping(name, candidate_groups):
    """Each sign gets a context profile (left/right neighbour glyph); signs sharing a group should be more similar
    than signs in random groups of the same sizes. Rare signs (<MIN_TOKENS) are left out."""
    profile = profiles()
    signs = sorted({g for t in candidate_groups for g in t if sum(profile[g].values()) >= MIN_TOKENS})
    sim = {(a, b): cosine(profile[a], profile[b]) for a in signs for b in signs}
    groups = [[g for g in t if g in signs] for t in candidate_groups]
    groups = [g for g in groups if len(g) > 1]
    observed = mean_within(groups, sim)
    sizes = [len(g) for g in groups]
    pool = [g for grp in groups for g in grp]
    beats = 0
    for _ in range(PERMUTATIONS):
        random.shuffle(pool)
        it = iter(pool)
        beats += mean_within([[next(it) for _ in range(s)] for s in sizes], sim) >= observed
    print(f"\n{name} used:", groups)
    print(f"mean within-group context similarity {observed:.3f}; random groups ≥ that: {beats / PERMUTATIONS:.3f}")
    for g in groups:
        print("  ", " ".join(g), " ".join(f"{a}-{b} {sim[a, b]:.2f}" for i, a in enumerate(g) for b in g[i + 1:]))


if __name__ == "__main__":
    grouping("triads", TRIADS)
    grouping("columns", [list(column) for column in zip(*TRIADS)])
    ring = [g for triad in TRIADS for g in triad]
    grouping("sextets (6 organs | 6 objects | 6 consciousnesses)", [ring[i:i + 6] for i in range(0, 18, 6)])
    stroke_tails()
