#!/usr/bin/env python3
"""Gallus Kemly's filler cipher (St Gallen, 15th c.): after every vowel comes b and the same vowel again, Ave Maria = Abavebe mabaribiaba.
Its trace is a sign standing between two equal signs. For every middle sign: how often are its two neighbours inside a word equal,
against the share expected if left and right neighbour were chosen independently. Neighbours also count as equal when they look alike."""
import sys
from collections import Counter

from ring_dot_vowels import german_words
from ring_syllables import LATIN_WORDS
from voynich_corpus import tokens

SIZE, FILLER, VOWELS, MIN_MIDDLES, SHOWN = 30000, "B", "AEIOU", 200, 8
UNITS = {"iin": "N", "in": "M", "ch": "C", "sh": "S", "cth": "T", "ckh": "K", "cph": "P", "cfh": "F"}  # EVA letter groups that are one sign
ALIKE = {"S": "C", "T": "t", "K": "k", "P": "p", "F": "f", "a": "o", "y": "o"}  # fuzzy: bench with or without mark, gallows on a bench, round signs


def signs(word):
    for group in sorted(UNITS, key=len, reverse=True):
        word = word.replace(group, UNITS[group])
    return word


def filled(word):
    return "".join(letter + FILLER + letter if letter in VOWELS else letter for letter in word)


def equal_neighbours(words, alike):
    """per middle sign: (count, measured share, expected share, commonest equal triple)"""
    triples = Counter(w[i:i + 3] for w in words for i in range(len(w) - 2))
    rows = {}
    for middle in {t[1] for t in triples}:
        around = {t: n for t, n in triples.items() if t[1] == middle}
        total, left, right, equal = sum(around.values()), Counter(), Counter(), Counter()
        for (a, _, b), n in around.items():
            left[alike.get(a, a)] += n
            right[alike.get(b, b)] += n
            if alike.get(a, a) == alike.get(b, b):
                equal[a + middle + b] += n
        if total >= MIN_MIDDLES:
            expected = sum(left[s] * right[s] for s in left) / total ** 2
            rows[middle] = total, equal.total() / total, expected, equal.most_common(3)
    return rows


def main():
    voynich = [signs(t.word) for t in tokens() if t.locus == "P"]
    latin, german = LATIN_WORDS[:SIZE], german_words()[:SIZE]
    texts = {"Voynich": (voynich, {}), "Voynich, fuzzy": (voynich, ALIKE), "Latin": (latin, {}), "Bavarian": (german, {}),
             "Latin with filler": ([filled(w) for w in latin], {})}
    print("one letter per sign:", UNITS)
    for name, (words, alike) in texts.items():
        rows = equal_neighbours(words, alike)
        total = sum(n for n, *_ in rows.values())
        measured, expected = (sum(row[0] * row[i] for row in rows.values()) / total for i in (1, 2))
        print(f"\n{name}: all middles, equal neighbours {100 * measured:.1f} %, by chance {100 * expected:.1f} %")
        for middle, (n, share, chance, top) in sorted(rows.items(), key=lambda r: -r[1][0] * (r[1][1] - r[1][2]))[:SHOWN]:
            print(f"  {middle}  {n:6}  {100 * share:5.1f} %  chance {100 * chance:5.1f} %   {', '.join(f'{t} {c}' for t, c in top)}")


if __name__ == "__main__":
    sys.exit(main())
