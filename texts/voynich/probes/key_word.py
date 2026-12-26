#!/usr/bin/env python3
"""A key word (or the ring itself) said again and again over the text: every word, or every sign, is shifted by the next place of a repeating key
(night shift 2026-12-26). That hides phrases, because the same phrase rarely meets the same place of the key. But whatever the key says, two
places exactly one key length apart (or two, three …) are shifted alike, so equal words must stand there more often than at the distances
just beside them. Every key length from 2 to LONGEST is tried, for whole words, for every part of the word, and for the single signs.
Printed: equal pairs at the multiples of the key length, what the neighbouring distances let expect, and how many times the usual scatter that is off.
Beside it Latin and Bavarian under a random key, one letter a word, with 1, 4 or 16 free spellings for each letter.
"lines": the key starts again with every line, so the same place in two lines (inner words) is shifted alike.
usage: PYTHONPATH=. python3 key_word.py > key_word.out"""
import random
from collections import Counter

import numpy as np

from free_spellings import LANGUAGES, one_sign, spelled
from letter_per_word import LANGUAGE, parts
from own_or_next import FULL
from spell_key_without_x import LINES

LONGEST, FARTHEST, BESIDE, SPELLINGS, KEYS, SEED, TOP = 80, 480, 4, (1, 4, 16), (5, 17, 34, 68), 1, 4
NAMED = (17, 34, 68)
WAYS = {"whole word": one_sign} | {name: (lambda w, i=i: parts(w)[i]) for i, name in enumerate(("front", "opening", "rest", "ending"))} | {
    "front + opening": lambda w: "".join(parts(w)[:2]), "rest + ending": lambda w: "".join(parts(w)[2:]), "first sign": lambda w: one_sign(w)[0]}


def numbered(pages):
    """symbols as numbers; words without the part never equal anything"""
    names = {}
    return [np.array([names.setdefault(x, len(names)) if x else -1 for x in page]) for page in pages]


def equal_at(pages):
    """distance → (equal pairs, all pairs)"""
    equal, every = np.zeros(FARTHEST + BESIDE + 1), np.zeros(FARTHEST + BESIDE + 1)
    for page in numbered(pages):
        for d in range(1, min(len(page), FARTHEST + BESIDE + 1)):
            a, b = page[:-d], page[d:]
            equal[d] += np.sum((a == b) & (a >= 0))
            every[d] += len(a)
    return equal, every


def periods(pages):
    """key length → (found, expected, how many times the scatter)"""
    equal, every = equal_at(pages)
    out = {}
    for n in range(2, LONGEST + 1):
        found = expected = 0
        for d in range(n, FARTHEST + 1, n):
            beside = [x for x in range(max(1, d - BESIDE), d + BESIDE + 1) if x % n and every[x]]
            if every[d]:
                found += equal[d]
                expected += every[d] * equal[beside].sum() / every[beside].sum()
        out[n] = found, expected, (found - expected) / max(expected, 1) ** .5
    return out


def show(name, pages):
    result = periods(pages)
    best = sorted(result, key=lambda n: -result[n][2])[:TOP]
    text = "   ".join(f"{n}: {result[n][0]:.0f}/{result[n][1]:.0f} ({result[n][2]:+.1f})" for n in best)
    print(f"{name:44} {text}    | " + "  ".join(f"{n}: {result[n][2]:+.1f}" for n in NAMED))


def by_place(lines_of_pages):
    """equal inner words in two lines of a page not more than 5 lines apart: at the same place, and at places 1 or 2 further"""
    count = Counter()
    for lines in lines_of_pages:
        for i, a in enumerate(lines):
            for b in lines[i + 1:i + 6]:
                for p in range(1, len(a) - 1):
                    for q in range(max(1, p - 2), min(len(b) - 1, p + 3)):
                        count["pairs", p == q] += 1
                        count["equal", p == q] += bool(a[p]) and a[p] == b[q]
    same, other = count["equal", True], count["equal", False] * count["pairs", True] / count["pairs", False]
    return same, other, (same - other) / max(other, 1) ** .5


def ciphered(plain, key, spellings, rng):
    return [f"{(FULL.index(x) + key[i % len(key)]) % len(FULL)}.{rng.randrange(spellings)}" for i, x in enumerate(plain)]


rng = random.Random(SEED)
for hand in "AB":
    pages = {}
    for (folio, _), words in LINES.items():
        if LANGUAGE.get(folio) == hand:
            pages.setdefault(folio, []).append(words)
    pages = list(pages.values())
    joined = [[w for line in page for w in line] for page in pages]
    print(f"\n## {hand}: {sum(map(len, joined))} words, best key lengths, found/expected (times the scatter)")
    for language in LANGUAGES:
        plain = spelled(LANGUAGES[language], FULL)
        for length in KEYS:
            key = [rng.randrange(len(FULL)) for _ in range(length)]
            for spellings in SPELLINGS:
                at, out, rows = 0, [], []
                for page, lines in zip(joined, pages):
                    out.append(ciphered(plain[at:at + len(page)], key, spellings, rng))
                    rows.append([])
                    for line in lines:
                        rows[-1].append(ciphered(plain[at:at + len(line)], key, spellings, rng))
                        at += len(line)
                show(f"{language}, key {length}, {spellings} spellings", out)
                if length == KEYS[1]:
                    print("    key anew in every line: same place {:.0f}, beside {:.0f} ({:+.1f})".format(*by_place(rows)))
    for name, way in WAYS.items():
        show(f"Voynich, {name}", [[way(w) for w in page] for page in joined])
        print("    key anew in every line: same place {:.0f}, beside {:.0f} ({:+.1f})".format(*by_place([[[way(w) for w in line] for line in page] for page in pages])))
    show("Voynich, ending + next front", [[parts(a)[3] + parts(b)[0] for a, b in zip(page, page[1:])] for page in joined])
    show("Voynich, single signs", [list("".join(map(one_sign, page))) for page in joined])
    show("Voynich, signs without e i h", [[x for w in page for x in one_sign(w) if x not in "eih"] for page in joined])
    show("Voynich, signs without e i h a o y", [[x for w in page for x in one_sign(w) if x not in "eihaoy"] for page in joined])
