#!/usr/bin/env python3
"""Fragments of real speech? (night shift 2026-12-27) Hardly any phrase comes back in the Voynich; the few that do are candidates for set formulas.
Listed: every run of LENGTH or more words (inside one line) that comes back elsewhere, runs of one repeated word left out, sorted by how far apart
the places are (other pages first) and how rare their words are. Beside each run: how many runs of the same words dealt inside the line come back
(chance). Only a list to read by eye.
usage: PYTHONPATH=. python3 far_phrases.py > far_phrases.out
"distance" (user's choice): are the extra runs copies from close by or formulas from far away? Every pair of places of a run that comes back, by
distance: same page, leaves within NEAR_LEAVES, farther; beside the same for words dealt inside their line. Today's leaf numbers, not the order of
writing. PYTHONPATH=. python3 far_phrases.py distance > far_phrases_distance.out
"chain": are there more runs of three than the word pairs alone make? Each hand written anew as a chain of words, every word drawn after the word
before as often as that pair stands in the hand (line start and end count as words), lines as long as the real ones; runs of 3 and 4 that come back
counted beside the real text, for all runs and for runs of common words only (a chain draws a rare word's one neighbour again and again).
PYTHONPATH=. python3 far_phrases.py chain > far_phrases_chain.out
"missing" (user's choice): which runs of three common words does the pair chain write often and the Voynich seldom, and the other way round?
PYTHONPATH=. python3 far_phrases.py missing > far_phrases_missing.out"""
import random
import re
import sys
from collections import Counter, defaultdict

from letter_per_word import LANGUAGE
from spell_key_without_x import LINES

LENGTH, SEED, DEALS, SHOWN = 3, 1, 20, 60
NEAR_LEAVES = 2
COMMON = (1, 20, 50)  # chain: only runs whose words are seen at least this often in the hand
LEAF_OF = {"fRos": 86}  # the rosette foldout, f85–f86


def runs(lines, length, allowed=None):
    found = defaultdict(list)
    for place, line in lines.items():
        for i in range(len(line) - length + 1):
            words = tuple(line[i:i + length])
            if len(set(words)) == length and (allowed is None or allowed.issuperset(words)):
                found[words].append(place)
    return {w: p for w, p in found.items() if len(p) > 1}


def main():
    rng = random.Random(SEED)
    count = Counter(w for line in LINES.values() for w in line)
    found = runs(LINES, LENGTH)
    chance = sum(len(runs({k: rng.sample(v, len(v)) for k, v in LINES.items()}, LENGTH)) for _ in range(DEALS)) / DEALS
    longer = runs(LINES, LENGTH + 1)
    print(f"{len(found)} runs of {LENGTH} different words come back (dealt inside the line: {chance:.0f}); of {LENGTH + 1} words: {len(longer)}")
    rarity = lambda words: sum(count[w] for w in words)
    pages = lambda places: len({folio for folio, _ in places})
    for words, places in sorted(found.items(), key=lambda kv: (-pages(kv[1]), rarity(kv[0])))[:SHOWN]:
        where = "  ".join(f"{f}.{n}({LANGUAGE.get(f, '?')})" for f, n in places)
        print(f"{' '.join(words):32} words seen {'/'.join(str(count[w]) for w in words):16} {where}")
    print(f"\nruns of {LENGTH + 1}:")
    for words, places in sorted(longer.items(), key=lambda kv: rarity(kv[0])):
        print(f"{' '.join(words):40} " + "  ".join(f"{f}.{n}" for f, n in places))


def leaf(folio):
    return LEAF_OF.get(folio) or int(re.match(r"f(\d+)", folio).group(1))


def by_distance(found):
    classes = Counter()
    for places in found.values():
        for i, (f, _) in enumerate(places):
            for g, _ in places[i + 1:]:
                classes["same page" if f == g else f"within {NEAR_LEAVES} leaves" if abs(leaf(f) - leaf(g)) <= NEAR_LEAVES else "farther"] += 1
    return classes


def distance():
    rng = random.Random(SEED)
    names = ["same page", f"within {NEAR_LEAVES} leaves", "farther"]
    for length in (2, 3):
        for hand in ("A", "B", None):
            lines = {k: v for k, v in LINES.items() if hand is None or LANGUAGE.get(k[0]) == hand}
            found = by_distance(runs(lines, length))
            chance = Counter()
            for _ in range(DEALS):
                chance.update(by_distance(runs({k: rng.sample(v, len(v)) for k, v in lines.items()}, length)))
            print(f"{length} words, {hand or 'all':3}  " + "   ".join(f"{n}: {found[n]:5} pairs, dealt {chance[n] / DEALS:7.1f} ({found[n] / max(chance[n] / DEALS, .1):4.1f}x)" for n in names))


def chained(lines, rng):
    """lines drawn from the hand's own word pairs; a line runs until it draws a line end, kept if as long as a real line"""
    after = defaultdict(list)
    for line in lines.values():
        for a, b in zip([None] + line, line + [None]):
            after[a].append(b)
    out = {}
    for place, line in lines.items():
        while True:
            drawn, word = [], rng.choice(after[None])
            while word is not None:
                drawn.append(word)
                word = rng.choice(after[word])
            if len(drawn) == len(line):
                break
        out[place] = drawn
    return out


def chain():
    rng = random.Random(SEED)
    for hand in ("A", "B"):
        lines = {k: v for k, v in LINES.items() if LANGUAGE.get(k[0]) == hand}
        seen = Counter(w for line in lines.values() for w in line)
        chains = [chained(lines, rng) for _ in range(DEALS)]
        for least in COMMON:
            allowed = {w for w, n in seen.items() if n >= least}
            for length in (3, 4):
                found = len(runs(lines, length, allowed))
                drawn = [len(runs(c, length, allowed)) for c in chains]
                print(f"{hand}, words seen {least:2}+ times, runs of {length} that come back: {found:4}   word-pair chain {sum(drawn) / DEALS:6.1f} (from {min(drawn)} to {max(drawn)})")


def triples(lines, allowed):
    return Counter(t for line in lines.values() for t in zip(line, line[1:], line[2:]) if allowed.issuperset(t))


def missing():
    rng = random.Random(SEED)
    least = COMMON[1]
    for hand in ("A", "B"):
        lines = {k: v for k, v in LINES.items() if LANGUAGE.get(k[0]) == hand}
        seen = Counter(w for line in lines.values() for w in line)
        allowed = {w for w, n in seen.items() if n >= least}
        real, drawn = triples(lines, allowed), Counter()
        for _ in range(DEALS):
            drawn.update(triples(chained(lines, rng), allowed))
        gap = sorted(set(real) | set(drawn), key=lambda t: real[t] - drawn[t] / DEALS)
        show = lambda t: f"{' '.join(t):30} real {real[t]:3}  chain {drawn[t] / DEALS:5.1f}"
        print(f"\n## {hand}, words seen {least}+ times: runs of three the chain writes more often than the Voynich")
        print("\n".join(show(t) for t in gap[:SHOWN // 2]))
        print(f"\n## {hand}: runs of three the Voynich writes more often than the chain")
        print("\n".join(show(t) for t in gap[::-1][:SHOWN // 3]))


if __name__ == "__main__":
    missing() if "missing" in sys.argv else chain() if "chain" in sys.argv else distance() if "distance" in sys.argv else main()
