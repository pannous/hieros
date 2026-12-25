#!/usr/bin/env python3
"""Partner's probe (Milanese vowel+consonant signs, 1446-66, used across word spaces): read ol or al ar am ain aiin as ONE sign,
then measure (1) how much a word's last sign tells about the next word's first sign (above shuffled order) and
(2) h2 = entropy of a sign given the one before, on the running stream without spaces.
Control: Latin and Megenberg's Bavarian, raw and with their own vowel+consonant pairs merged into single signs."""
import math
import random
import re
import sys
from collections import Counter

from ring_dot_vowels import german_words
from ring_syllables import LATIN_WORDS
from voynich_corpus import tokens

VOYNICH_UNITS = ["aiin", "ain", "ol", "or", "al", "ar", "am"]
VOYNICH_SIGN = re.compile(r"c[ktpf]h|[cs]h|@\d+;|.")
EUROPEAN_UNITS = ["AL", "AM", "AN", "AR", "EM", "EN", "ER", "ES", "IN", "IS", "OR", "UM", "UN", "UR", "US"]
SIZE, SEED = 30000, 1


def cut(words, units, sign):
    pattern = re.compile("|".join(units + [sign.pattern])) if units else sign
    return [pattern.findall(w) for w in words if w]


def h2(stream):
    pairs, firsts = Counter(zip(stream, stream[1:])), Counter(stream[:-1])
    n = len(stream) - 1
    return -sum(c / n * math.log2(c / firsts[a]) for (a, b), c in pairs.items())


def information(pairs):
    joint, left, right = Counter(pairs), Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    n = len(pairs)
    return sum(c / n * math.log2(c * n / (left[a] * right[b])) for (a, b), c in joint.items())


def boundary(words, rng):
    pairs = [(a[-1], b[0]) for a, b in zip(words, words[1:])]
    shuffled = words[:]
    rng.shuffle(shuffled)
    return information(pairs) - information([(a[-1], b[0]) for a, b in zip(shuffled, shuffled[1:])])


def main():
    rng = random.Random(SEED)
    voynich = [t.word for t in tokens() if t.locus == "P"][:SIZE]
    corpora = {"Voynich": (voynich, VOYNICH_UNITS, VOYNICH_SIGN), "Latin": (LATIN_WORDS[:SIZE], EUROPEAN_UNITS, re.compile(".")),
               "Bavarian (Megenberg)": (german_words()[:SIZE], EUROPEAN_UNITS, re.compile("."))}
    print(f"{'text':38} {'signs':>6} {'h2':>6} {'boundary bits':>14}")
    for name, (words, units, sign) in corpora.items():
        for label, merged in (("raw", []), ("vowel+consonant as one sign", units)):
            cut_words = cut(words, merged, sign)
            stream = [s for w in cut_words for s in w]
            print(f"{name + ', ' + label:38} {len(set(stream)):6} {h2(stream):6.2f} {boundary(cut_words, rng):+14.3f}")


if __name__ == "__main__":
    sys.exit(main())
