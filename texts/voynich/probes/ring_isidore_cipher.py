#!/usr/bin/env python3
"""Isidore, Etym. I.xxv: write the next letter, after the last one go back to a double A; some also write the words backwards.
Reads the text with the shifted ring letters, forwards and backwards, with e as S/C (its ring slot) or as E (its look).
Lists the Latin words that come out; side note: the same count for every turn of the ring."""
from collections import Counter

from ring_mapping import LATIN, homed_table, latin_words, spell
from voynich_corpus import tokens

SHIFT, SHORTEST, ATTESTED, TOP = 1, 3, 5, 45
latin = Counter({w: n for w, n in latin_words().items() if n >= ATTESTED and len(w) >= SHORTEST})
words = Counter(t.word for t in tokens())


def reading(word, shift, backwards, e_is_e):
    table = homed_table(shift)
    letters = spell(word, table | {"e": "E"} if e_is_e else table)
    return letters[::-1] if backwards else letters


def hits(shift, backwards, e_is_e):
    found = Counter()
    for word, n in words.items():
        if (letters := reading(word, shift, backwards, e_is_e)) in latin:
            found[word, letters] += n
    return found


print(f"Latin: {latin.total()} words of {SHORTEST}+ letters; Voynich {words.total()} words")
for e_is_e in (False, True):
    for backwards in (False, True):
        found = hits(SHIFT, backwards, e_is_e)
        print(f"\n== e = {'E' if e_is_e else 'S'}, {'backwards' if backwards else 'forwards'}: {found.total()} words read as Latin")
        by_letters = Counter()
        for (word, letters), n in found.items():
            by_letters[letters] += n
        print("  " + " ".join(f"{s} {n}x" for s, n in by_letters.most_common(TOP)))
        ends = Counter()
        for word, n in words.items():
            ends[reading(word, SHIFT, backwards, e_is_e)[-2:]] += n
        print("  endings: " + " ".join(f"-{s} {100 * n / words.total():.0f}%" for s, n in ends.most_common(12)))
        print("  side note, by turn: " + " ".join(f"{s}:{hits(s, backwards, e_is_e).total()}" for s in range(len(LATIN))))
ends = Counter()
for word, n in latin_words().items():
    ends[word[-2:]] += n
print("\nreal Latin endings: " + " ".join(f"-{s} {100 * n / ends.total():.0f}%" for s, n in ends.most_common(20)))
