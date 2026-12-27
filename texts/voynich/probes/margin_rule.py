#!/usr/bin/env python3
"""The left margin rule (user's choice 2026-12-27, night shift): the first sign of a line depends on the first sign of the line above (qo over ch/sh,
o and d over qo; qo over t, y over qo, s over ch avoided; notes/statistics.md). Two readings: the look of the margin (only the shape of the sign above
counts), or a rule carried down from the word above (then more of that word counts: its ending, its second sign …).
Counted: bits that a part of the line above tells about the first sign below, beyond what the first sign above tells already; chance = the part
dealt again among lines with the same first sign above. Also the last sign of the line above (the sign read just before). Lines inside a paragraph.
usage: PYTHONPATH=. python3 margin_rule.py > margin_rule.out"""
import math
import random
from collections import Counter, defaultdict

from free_spellings import one_sign
from letter_per_word import LANGUAGE, parts
from spell_key_without_x import LINES
from voynich_corpus import tokens

SEED, DEALS = 1, 200
FIRST = lambda line: one_sign(line[0])[0]
ABOVE = {"ending of the first word": lambda line: parts(line[0])[3] or "-",
         "second sign of the first word": lambda line: one_sign(line[0])[1:2] or "-",
         "front mark of the first word": lambda line: parts(line[0])[0] or "-",
         "first word, whole": lambda line: line[0],
         "first sign of the second word": lambda line: one_sign(line[1])[0] if len(line) > 1 else "-",
         "last sign of the line": lambda line: line[-1][-1],
         "ending of the last word": lambda line: parts(line[-1])[3] or "-"}


def bits(pairs):
    joint, left, right, n = Counter(pairs), Counter(a for a, _ in pairs), Counter(b for _, b in pairs), len(pairs)
    return sum(k / n * math.log2(k * n / left[a] / right[b]) for (a, b), k in joint.items())


def given(triples):
    """bits the part tells about the sign below, the first sign above known"""
    groups = defaultdict(list)
    for held, part, below in triples:
        groups[held].append((part, below))
    return sum(len(g) * bits(g) for g in groups.values()) / len(triples)


def dealt(triples, rng):
    groups = defaultdict(list)
    for t in triples:
        groups[t[0]].append(t)
    out = []
    for g in groups.values():
        partsheld = [p for _, p, _ in g]
        rng.shuffle(partsheld)
        out += [(h, p, b) for (h, _, b), p in zip(g, partsheld)]
    return out


rng = random.Random(SEED)
opening = {(t.folio, t.line) for t in tokens() if t.para_start}
for hand in "AB":
    keys = [k for k in LINES if LANGUAGE.get(k[0]) == hand]
    pairs = [(LINES[a], LINES[b]) for a, b in zip(keys, keys[1:]) if a[0] == b[0] and b not in opening]
    base = [(FIRST(up), FIRST(down)) for up, down in pairs]
    chance = []
    for _ in range(DEALS):
        downs = [d for _, d in base]
        rng.shuffle(downs)
        chance.append(bits([(u, d) for (u, _), d in zip(base, downs)]))
    print(f"\n## {hand}: {len(pairs)} pairs of lines; first sign above tells {bits(base) - sum(chance) / DEALS:.3f} bits beyond chance about the first sign below")
    for name, part in ABOVE.items():
        triples = [(FIRST(up), part(up), FIRST(down)) for up, down in pairs]
        found = given(triples)
        deals = sorted(given(dealt(triples, rng)) for _ in range(DEALS))
        mean = sum(deals) / DEALS
        print(f"  {name:32} beyond the first sign above: {found - mean:+.3f} bits (found {found:.3f}, dealt {mean:.3f}, {sum(d >= found for d in deals)} of {DEALS} deals as high)")
