#!/usr/bin/env python3
"""Could the runs e/ee/eee and i/ii/iii be vowels written as counted strokes (Munich Cgm 811: p with 1-5 bars =
a e i o u)? Compares the shares of the run lengths with vowel shares, and how many words carry a counted vowel at all."""
import re
from collections import Counter

from ring_dot_vowels import german_words
from ring_syllables import LATIN_WORDS
from voynich_corpus import tokens

RUN = re.compile(r"e+|i+")
SAME_VOWEL = str.maketrans("yvjäöü", "iuiaou")
VOWEL_LETTERS = re.compile("[aeiouyäöü]")


def show(name, units_per_word):
    counts = Counter(u for units in units_per_word for u in units)
    n = sum(counts.values())
    words = len(units_per_word)
    print(f"{name:13}{n / words:5.2f} per word, none in {sum(not u for u in units_per_word) / words:4.0%} of words   "
          + "  ".join(f"{u} {c / n:.1%}" for u, c in counts.most_common(8)))


def main():
    voynich = [t.word for t in tokens() if t.locus == "P"]
    runs = [RUN.findall(w) for w in voynich]
    show("Voynich runs", runs)
    show("  e-runs", [[r for r in word if r[0] == "e"] for word in runs])
    show("  i-runs", [[r for r in word if r[0] == "i"] for word in runs])
    show("  with o,a,y", [re.findall(r"e+|i+|[oay]", w) for w in voynich])
    for name, words in (("Latin", list(LATIN_WORDS)), ("Bavarian", list(german_words()))):
        show(name, [[v.translate(SAME_VOWEL) for v in VOWEL_LETTERS.findall(w.lower())] for w in words])


if __name__ == "__main__":
    main()
