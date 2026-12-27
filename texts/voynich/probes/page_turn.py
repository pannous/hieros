#!/usr/bin/env python3
"""Every page its own setting of the ring (night shift 2026-12-27): the scribe turns the disk once per page, as Alberti did now and then.
Then two pages share many words only after one of them is turned back by the difference of their settings. Since four ring places are
hardly used, a turn over all 17 places would scatter those signs over the text, so only the 13 used places count here (o l d r k m p t s n y c q;
f = p, benches and gallows keep their mark). For every pair of pages of one hand: likeness of their words (cosine of the word counts) for each of
the 13 turns; printed how often no turn is best and how much the best turn gains. Control: the same pages, each turned at random first; the test
must find those turns again.
usage: PYTHONPATH=. python3 page_turn.py > page_turn.out"""
import random
from collections import Counter
from itertools import combinations
import math

from free_spellings import one_sign
from letter_per_word import LANGUAGE
from spell_key_without_x import LINES

RING = "oldrkmptsnycq"
BASE = {"f": "p", "C": "c", "S": "s", "T": "t", "K": "k", "P": "p", "F": "p"}
SEED, FEWEST_WORDS, EXAMPLES = 1, 60, 8


def signs(word):
    """(ring place or sign, mark): the mark keeps benches and gallows apart from the plain sign"""
    return tuple((RING.index(BASE.get(x, x)), x in BASE and x != "f") if BASE.get(x, x) in RING else (x, False) for x in one_sign(word))


def turned(word, step):
    return tuple(((x + step) % len(RING), mark) if isinstance(x, int) else (x, mark) for x, mark in word)


def likeness(a, b):
    return sum(n * b[w] for w, n in a.items()) / math.sqrt(sum(n * n for n in a.values()) * sum(n * n for n in b.values()))


def best_turns(pages):
    out = []
    for (p, a), (q, b) in combinations(pages.items(), 2):
        scores = [likeness(a, Counter({turned(w, s): n for w, n in b.items()})) for s in range(len(RING))]
        best = max(range(len(RING)), key=scores.__getitem__)
        out.append((p, q, best, scores[best], scores[0]))
    return out


def report(name, pages, truth=None):
    result = best_turns(pages)
    zero = sum(r[2] == 0 for r in result)
    line = f"{name:34} {len(pages)} pages, {len(result)} pairs: no turn best in {zero} ({zero / len(result):.0%}), mean likeness unturned {sum(r[4] for r in result) / len(result):.3f}, best {sum(r[3] for r in result) / len(result):.3f}"
    if truth:
        right = sum((truth[p] - truth[q]) % len(RING) == best for p, q, best, *_ in result)
        line += f", true difference found in {right / len(result):.0%}"
    print(line)
    for p, q, best, score, unturned in sorted((r for r in result if r[2]), key=lambda r: r[4] - r[3])[:EXAMPLES]:
        print(f"    {p} / {q}: turn {best}: {unturned:.3f} → {score:.3f}")


rng = random.Random(SEED)
for hand in "AB":
    pages = {}
    for (folio, _), words in LINES.items():
        if LANGUAGE.get(folio) == hand:
            pages.setdefault(folio, Counter()).update(signs(w) for w in words)
    pages = {p: c for p, c in pages.items() if c.total() >= FEWEST_WORDS}
    print(f"\n## {hand}")
    report("Voynich as written", pages)
    truth = {p: rng.randrange(len(RING)) for p in pages}
    report("control: every page turned", {p: Counter({turned(w, truth[p]): n for w, n in c.items()}) for p, c in pages.items()}, truth)
