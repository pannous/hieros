#!/usr/bin/env python3
"""Syllable contact: does the end of a unit predict the start of the next one?
If a Voynich word is one syllable, the ending-to-opening link should be as strong as between syllables
(Latin -s|t-, -n|t-), not as weak as between whole words. Link = information between the last sign of a unit
and the first sign of the next, minus the same after shuffling the units (vc_units.boundary),
also as a share of the smaller of the two sign entropies, so differently sized alphabets compare."""
import math
import random
import re
import sys
from collections import Counter

from ring_dot_vowels import german_words
from ring_syllables import LATIN_WORDS
from scribal_ties import GERMAN_SYLLABLE, INITIAL_V_AS_U, SYLLABLE, syllabified, syllable_languages, written_units
from sign_divisions import DIVISIONS
from repeat_pool import SEED, timm_sample
from vc_units import boundary
from voynich_corpus import tokens


def entropy(items):
    counts, n = Counter(items), len(items)
    return -sum(c / n * math.log2(c / n) for c in counts.values())


def report(name, units, rng):
    units = [u for u in units if u]
    bits = boundary(units, rng)
    ceiling = min(entropy([u[-1] for u in units]), entropy([u[0] for u in units]))
    print(f"  {name:44} {bits:6.3f} bits  {bits / ceiling:6.1%} of the possible  ({len(units)} units)")


def main():
    rng = random.Random(SEED)
    words = [t.word for t in tokens() if t.locus == "P"]
    print("Voynich words, by sign division")
    for name, pattern in DIVISIONS.items():
        report(name, [re.findall(pattern, w) for w in words], rng)
    timm = [w for line in timm_sample()[1] for w in line]
    report("Timm's copying generator, every stroke", [re.findall(DIVISIONS[next(iter(DIVISIONS))], w) for w in timm], rng)
    latin = [w.lower() for w in LATIN_WORDS]
    german = [re.sub(INITIAL_V_AS_U, "u", w.lower()) for w in german_words()]
    print("European words and syllables (letters)")
    report("Latin words", latin, rng)
    report("Latin syllables", syllabified(latin, SYLLABLE), rng)
    report("Bavarian words (Megenberg)", german, rng)
    report("Bavarian syllables", syllabified(german, GERMAN_SYLLABLE), rng)
    print("Syllable scripts (one unit = one syllable)")
    for name, text in syllable_languages().items():
        report(name, written_units(text), rng)


if __name__ == "__main__":
    sys.exit(main())
