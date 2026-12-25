#!/usr/bin/env python3
"""Carry-over shift (user): the ending of one word sets how far the ring is turned for the next word, like a running key.
Each word is read letter by letter with the ring table (ring_mapping.homed_table) turned by: base turn + step of the previous
word's ending. Steps per ending are found by trying all 17 for one ending at a time (repeated), forwards and backwards reading.
Side check: the same with stirred word order, where a real carry-over must break."""
import random
import sys
from collections import defaultdict

from ring_mapping import LATIN, homed_table
from ring_skip import signs
from ring_syllables import chance
from voynich_corpus import tokens

ENDINGS = ["y", "n", "r", "l", "other"]
ROUNDS, SEED, SHOWN = 3, 1, 14
SAMPLES = ["f1r", "f3r", "f78r", "f103r"]
TABLES = [homed_table(turn) for turn in range(len(LATIN))]


def ending(word):
    return word[-1] if word and word[-1] in ENDINGS else "other"


def read(words, steps, base, backwards):
    out, before = [], "y"
    for w in words:
        turn = (base + steps[before]) % len(LATIN)
        letters = "".join(TABLES[turn].get(s, "") for s in w)
        out.append(letters[::-1] if backwards else letters)
        before = ending(w)
    return out


def score(words):
    text = "".join(words)
    return sum(map(chance, text, text[1:], text[2:])) / max(1, len(text) - 2)


def fit(words, backwards):
    best = (-99, None, None)
    for base in range(len(LATIN)):
        steps = dict.fromkeys(ENDINGS, 0)
        for _ in range(ROUNDS):
            for e in ENDINGS[1:]:  # y is the reference
                steps[e] = max(range(len(LATIN)), key=lambda s: score(read(words, steps | {e: s}, base, backwards)))
        value = score(read(words, steps, base, backwards))
        if value > best[0]:
            best = (value, base, dict(steps))
    return best


def main():
    pages = defaultdict(list)
    for t in tokens():
        if t.locus == "P":
            pages[t.folio].append(signs(t.word))
    words = [w for p in pages.values() for w in p]
    part = words[: len(words) // 3]
    stirred = part[:]
    random.Random(SEED).shuffle(stirred)
    print("no carry-over, best plain turn:", max((score(read(part, dict.fromkeys(ENDINGS, 0), b, False)), b) for b in range(17)))
    for backwards in (False, True):
        for name, text in (("in order", part), ("stirred", stirred)):
            value, base, steps = fit(text, backwards)
            print(f"\n### {'backwards' if backwards else 'forwards'}, {name}: {value:.3f}, base turn {base}, steps after ending {steps}")
            if name == "in order":
                for folio in SAMPLES:
                    print(f"  {folio:6}" + " ".join(read(pages[folio], steps, base, backwards)[:SHOWN]))


if __name__ == "__main__":
    sys.exit(main())
