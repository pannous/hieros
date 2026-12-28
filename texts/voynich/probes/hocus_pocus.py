#!/usr/bin/env python3
"""Hocus pocus fidibus simsalabim, by shape only (user, 2026-12-28): no key, no sound values. The spell's shape: two neighbouring words that differ
only in the first sign (hocus pocus: a rhyming echo), a third with the same ending (fidibus), then a long word that begins and ends alike
(simsalabim: s…m…s…m, its parts said again). Counted inside the line, benches and gallows as one sign: echo pairs (same length, at least MIN_SIGNS,
only the first sign differs), echo pairs followed by a word with the same last END signs, and words whose first half comes back in the second half;
beside it the same words dealt inside their line (chance) and Latin, Bavarian and German in lines as long as hand B's. Listed: the echo pairs by
count, and every full shape (echo + same ending + long word) for reading by eye.
usage: PYTHONPATH=. python3 hocus_pocus.py > hocus_pocus.out"""
import random
from collections import Counter

from far_phrases import hands, in_lines
from free_spellings import one_sign
from own_or_next import LANGUAGES

SEED, DEALS, MIN_SIGNS, END, LONG, SHOWN = 1, 20, 3, 2, 7, 25


def echo(a, b):
    return a != b and len(a) == len(b) >= MIN_SIGNS and a[1:] == b[1:]


def doubled(w):
    """simsalabim: the word's first two signs come back later in it, and it ends as it began after the first sign (s-im … b-im)"""
    return len(w) >= LONG and w[:2] in w[2:] and w[-2:] in w[:-2]


def shapes(lines):
    pairs, triples, full, places = Counter(), 0, [], sum(len(l) for l in lines.values())
    for place, line in lines.items():
        for i, (a, b) in enumerate(zip(line, line[1:])):
            if echo(a, b):
                pairs[a, b] += 1
                if i + 2 < len(line) and line[i + 2][-END:] == b[-END:] and line[i + 2] != b:
                    triples += 1
                    if i + 3 < len(line) and doubled(line[i + 3]):
                        full.append((place, " ".join(line[i:i + 4])))
    return 1000 * sum(pairs.values()) / places, 1000 * triples / places, pairs, full


def main():
    rng = random.Random(SEED)
    texts = {f"Voynich {hand}": {k: [one_sign(w) for w in v] for k, v in lines.items()} for hand, lines in hands().items()}
    for language, words in LANGUAGES.items():
        texts[language] = in_lines([w.lower() for w in words], texts["Voynich B"])
    print("per 1,000 words           echo pairs  dealt     echo + same ending  dealt")
    found = {}
    for name, lines in texts.items():
        pair, triple, pairs, full = shapes(lines)
        dealt = [shapes({k: rng.sample(v, len(v)) for k, v in lines.items()})[:2] for _ in range(DEALS)]
        print(f"{name:24} {pair:9.2f} {sum(d[0] for d in dealt) / DEALS:6.2f}   {triple:14.2f} {sum(d[1] for d in dealt) / DEALS:9.2f}")
        found[name] = pairs, full
    for name, (pairs, full) in found.items():
        print(f"\n## {name}: commonest echo pairs")
        print("   " + "   ".join(f"{a} {b} {n}" for (a, b), n in pairs.most_common(SHOWN)))
        print(f"   full shapes (echo, same ending, long word that repeats its parts): {len(full)}")
        for (folio, n), words in full[:SHOWN]:
            print(f"   {folio}.{n}  {words}")


if __name__ == "__main__":
    main()
