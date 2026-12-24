#!/usr/bin/env python3
"""Reads the whole text with the f57v letters (every sign has a home, ring_mapping.HOMES) and lists the Latin words that come out,
for both tables; side note: the same count for every turn of the alphabet against the ring."""
from collections import Counter

from ring_mapping import LATIN, READINGS, homed_table, latin_words, spell
from voynich_corpus import tokens

SHORTEST, ATTESTED, TOP = 2, 3, 20

latin = {w for w, n in latin_words().items() if n >= ATTESTED and len(w) >= SHORTEST}
words = Counter(t.word for t in tokens())


def hits(shift):
    table = homed_table(shift)
    return Counter({(w, spell(w, table)): n for w, n in words.items() if spell(w, table) in latin})


for name, shift in READINGS.items():
    table = homed_table(shift)
    print(f"== {name}\n  30 commonest words: " + " ".join(f"{w}={spell(w, table)}" for w, _ in words.most_common(30)))
    letters = Counter(c for w, n in words.items() for c in spell(w, table) for _ in range(n))
    print("  letters in %: " + " ".join(f"{c} {100 * n / letters.total():.1f}" for c, n in letters.most_common()))
    print("  Latin words: " + " ".join(f"{w}={s} {n}x" for (w, s), n in hits(shift).most_common(TOP)))
    print("  Latin words of 4+ letters: " + " ".join(f"{w}={s} {n}x" for (w, s), n in hits(shift).most_common() if len(s) > 3))
print(f"side note, words read as Latin of {words.total()}, by turn: " + " ".join(f"{s}:{hits(s).total()}" for s in range(len(LATIN))))
