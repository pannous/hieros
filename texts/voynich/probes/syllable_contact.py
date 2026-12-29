#!/usr/bin/env python3
"""Syllable contact: does the end of a unit predict the start of the next one?
If a Voynich word is one syllable, the ending-to-opening link should be as strong as between syllables
(Latin -s|t-, -n|t-), not as weak as between whole words. Link = information between the last sign of a unit
and the first sign of the next, minus the same after shuffling the units (vc_units.boundary),
also as a share of the smaller of the two sign entropies, so differently sized alphabets compare.
Last block (night shift 2026-12-29): real running Chinese with a scribe's word breaks, the sutras in Uyghur letters
(uyghur_sutras.txt, 1-3 syllables to a word), beside Voynich and Latin stretches of the same number of words.
usage: PYTHONPATH=. python3 syllable_contact.py > syllable_contact.out"""
import math
import random
import re
import sys
from collections import Counter

from ring_dot_vowels import german_words
from ring_syllables import LATIN_WORDS
from silk_road_scripts import sutra_tokens
from scribal_ties import GERMAN_SYLLABLE, INITIAL_V_AS_U, SYLLABLE, syllabified, syllable_languages, written_units
from sign_divisions import DIVISIONS
from repeat_pool import SEED, timm_sample
from vc_units import boundary
from voynich_corpus import tokens

STRETCHES = 40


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
    sutras = sutra_tokens()[::2]
    stretch = len(sutras)
    print(f"Running Chinese with the scribe's word breaks, {stretch} words, against stretches as long")
    report("Uyghur-letter sutras, words", sutras, rng)
    for name, units in (("Voynich words, every stroke", [re.findall(DIVISIONS[next(iter(DIVISIONS))], w) for w in words]),
                        ("Latin words", latin), ("Latin syllables", syllabified(latin, SYLLABLE))):
        starts = [rng.randrange(len(units) - stretch) for _ in range(STRETCHES)]
        bits = sorted(boundary([u for u in units[s:s + stretch] if u], rng) for s in starts)
        print(f"  {name + ', ' + str(STRETCHES) + ' stretches':44} {bits[len(bits) // 2]:6.3f} bits median  ({bits[0]:.3f} … {bits[-1]:.3f})")


if __name__ == "__main__":
    sys.exit(main())
