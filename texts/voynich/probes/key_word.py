#!/usr/bin/env python3
"""A key word (or the ring itself) said again and again over the text: every word, or every sign, is shifted by the next place of a repeating key
(night shift 2026-12-26). That hides phrases, because the same phrase rarely meets the same place of the key. But whatever the key says, two
places exactly one key length apart (or two, three …) are shifted alike, so equal words must stand there more often than at the distances
just beside them. Every key length from 2 to LONGEST is tried, for whole words, for every part of the word, and for the single signs.
Printed: equal pairs at the multiples of the key length, what the neighbouring distances let expect, and how many times the usual scatter that is off.
Beside it Latin and Bavarian under a random key, one letter a word, with 1, 4 or 16 free spellings for each letter.
"lines": the key starts again with every line, so the same place in two lines (inner words) is shifted alike.
usage: PYTHONPATH=. python3 key_word.py > key_word.out
"prayer": the key is a long text that never repeats, but is begun anew with every page, paragraph or line (or takes one step a line). Then the n-th words
of two pages are shifted alike, whatever the text says: equal words must be more common there than between the n-th and the (n ± 1 … 8)-th. Counted from the
start and from the end (written backwards). PYTHONPATH=. python3 key_word.py prayer > key_word_prayer.out"""
import random
import statistics
import sys
from collections import Counter

import numpy as np

from free_spellings import LANGUAGES, one_sign, spelled
from letter_per_word import LANGUAGE, parts
from own_or_next import FULL
from spell_key_without_x import LINES
from voynich_corpus import tokens

LONGEST, FARTHEST, BESIDE, SPELLINGS, KEYS, SEED, TOP = 80, 480, 4, (1, 4, 16), (5, 17, 34, 68), 1, 4
ASIDE = 8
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


def repeating():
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


def equal_places(sequences):
    """share of equal words between two different sequences at the same place, and the same for places 1 … ASIDE apart"""
    held = [[Counter(x for x in place if x) for place in s] for s in sequences]
    whole = [Counter() for _ in range(max(map(len, held)))]
    for s in held:
        for p, words in enumerate(s):
            whole[p].update(words)
    share, found = {}, {}
    for step in range(-ASIDE, ASIDE + 1):
        equal = every = 0
        for p in range(max(0, -step), min(len(whole), len(whole) - step)):
            a, b = whole[p], whole[p + step]
            equal += sum(n * b[x] for x, n in a.items())
            every += a.total() * b.total()
        for s in held:
            for p in range(max(0, -step), min(len(s), len(s) - step)):
                equal -= sum(n * s[p + step][x] for x, n in s[p].items())
                every -= s[p].total() * s[p + step].total()
        share[step], found[step] = equal / every, equal
    aside = [v for k, v in share.items() if k]
    middle = statistics.mean(aside)
    return found[0] / 2, share[0] / middle, (share[0] - middle) / statistics.stdev(aside)


def show_places(name, sequences):
    print(f"{name:52} " + "   ".join("{} {:>9.0f} equal, {:.3f} of the others ({:+.1f})".format(way, *equal_places(s))
                                      for way, s in (("from the start:", sequences), ("from the end:", [s[::-1] for s in sequences]))))


def prayer():
    rng = random.Random(SEED)
    opens = {(t.folio, t.line) for t in tokens() if t.para_start}
    for hand in "AB":
        lines = {place: words for place, words in LINES.items() if LANGUAGE.get(place[0]) == hand}
        pages, paragraphs, steps = {}, [], {}
        for place, words in lines.items():
            pages.setdefault(place[0], []).extend([w] for w in words)
            steps.setdefault(place[0], []).append(words)
            if place in opens or not paragraphs or last != place[0]:
                paragraphs.append([])
            paragraphs[-1] += [[w] for w in words]
            last = place[0]
        shapes = {"page": list(pages.values()), "paragraph": paragraphs, "line": [[[w] for w in words[1:-1]] for words in lines.values() if len(words) > 2], "one step a line": list(steps.values())}
        for shape, sequences in shapes.items():
            print(f"\n## {hand}, the key begins anew: {shape}, {len(sequences)} pieces")
            for language in LANGUAGES:
                text = spelled(LANGUAGES[language], FULL)
                key = text[-max(map(len, sequences)):]
                for spellings in SPELLINGS:
                    source, out = iter(text), []
                    for s in sequences:
                        out.append([ciphered([next(source) for _ in place], [FULL.index(key[p])], spellings, rng) for p, place in enumerate(s)])
                    show_places(f"{language}, a passage as key, {spellings} spellings", out)
            for name, way in WAYS.items():
                if shape in ("page", "paragraph"):  # first words open with p or t anyway
                    show_places(f"Voynich, {name}, first word left out", [[[way(w) for w in place] for place in s[1:]] for s in sequences if s[1:]])
                show_places(f"Voynich, {name}", [[[way(w) for w in place] for place in s] for s in sequences])


if __name__ == "__main__":
    prayer() if "prayer" in sys.argv else repeating()
