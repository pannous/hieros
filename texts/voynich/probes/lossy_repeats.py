#!/usr/bin/env python3
"""Repeats need lost information: which lossy way of writing Latin or Bavarian words makes neighbouring words equal
more often than in stirred order, as the Voynich does (0.90 % against 0.38 %, ratio 2.4)?"""
import random
import re
import sys

from ring_dot_vowels import german_words
from ring_syllables import LATIN_WORDS
from vc_units import SIZE, repeats

SEED = 1
VOWELS = "AEIOUY"
REDUCTIONS = {
    "whole word": lambda w: w,
    "first letter": lambda w: w[0],
    "first + last letter": lambda w: w[0] + w[-1],
    "consonant skeleton": lambda w: re.sub(f"[{VOWELS}]", "", w) or "-",
    "vowels only": lambda w: re.sub(f"[^{VOWELS}]", "", w) or "-",
    "last two letters (ending)": lambda w: w[-2:],
    "first syllable": lambda w: re.match(f"[^{VOWELS}]*[{VOWELS}]*", w)[0],
    "last syllable": lambda w: re.search(f"[^{VOWELS}]*[{VOWELS}]+[^{VOWELS}]*$|.$", w)[0],
    "length + first letter": lambda w: w[0] + str(len(w)),
}


def syllables(words):
    return [s for w in words for s in re.findall(f"[^{VOWELS}]*[{VOWELS}]+(?:[^{VOWELS}](?![{VOWELS}]))*|[^{VOWELS}]+$", w)]


def main():
    rng = random.Random(SEED)
    for name, words in (("Latin", LATIN_WORDS[:SIZE]), ("Bavarian (Megenberg)", german_words()[:SIZE])):
        print(f"\n## {name}   (same twice running, stirred, ratio)")
        units = {f"{k} of each word": [f(w) for w in words] for k, f in REDUCTIONS.items()}
        units["syllables as units"] = syllables(words)
        units["first letter of each syllable"] = [s[0] for s in syllables(words)]
        for label, text in units.items():
            stirred = text[:]
            rng.shuffle(stirred)
            same, same0 = repeats(text)[0], repeats(stirred)[0]
            print(f"  {label:38} {same:6.2%} {same0:6.2%}  {same / same0 if same0 else 0:4.2f}")


if __name__ == "__main__":
    sys.exit(main())
