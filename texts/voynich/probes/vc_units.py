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


if __name__ == "__main__" and "--follow-ups" not in sys.argv:
    sys.exit(main())


# Partner's two follow-ups: (a) merges of random letter pairs as a control for the boundary bits;
# (b) the text cut at every vowel+consonant sign (the closed unit ends a piece, spaces dropped): do neighbouring pieces repeat?
RANDOM_SETS = 5


def random_units(words, rng, count):
    pairs = Counter(p for w in words for p in zip(w, w[1:]))
    common = [a + b for (a, b), _ in pairs.most_common(120)]
    return rng.sample(common, count)


def pieces(words, units):
    stream = [s for w in cut(words, units, re.compile(".")) for s in w]
    out, piece = [], []
    for s in stream:
        piece.append(s)
        if s in units:
            out.append("".join(piece))
            piece = []
    return out


def repeats(words):
    same = sum(a == b for a, b in zip(words, words[1:])) / len(words)
    twin = sum(len(a) >= 4 and len(a) == len(b) and sum(x != y for x, y in zip(a, b)) == 1 for a, b in zip(words, words[1:])) / len(words)
    return same, twin


def follow_ups():
    rng = random.Random(SEED)
    for name, words in (("Latin", LATIN_WORDS[:SIZE]), ("Bavarian (Megenberg)", german_words()[:SIZE])):
        sets = [random_units(words, rng, len(EUROPEAN_UNITS)) for _ in range(RANDOM_SETS)]
        bits = [boundary(cut(words, s, re.compile(".")), rng) for s in sets]
        print(f"\n{name}: boundary bits with {RANDOM_SETS} random sets of {len(EUROPEAN_UNITS)} common letter pairs merged: "
              + " ".join(f"{b:+.3f}" for b in bits))
        cut_up = pieces(words, EUROPEAN_UNITS)
        stirred = cut_up[:]
        rng.shuffle(stirred)
        (same, twin), (same0, twin0) = repeats(cut_up), repeats(stirred)
        print(f"  cut at each vowel+consonant sign: {len(cut_up)} pieces, {len(set(cut_up))} different; same piece twice running "
              f"{same:.2%} (stirred {same0:.2%}), near twin next {twin:.2%} (stirred {twin0:.2%})")
        print("  " + " ".join(cut_up[200:240]))
    voynich = [t.word for t in tokens() if t.locus == "P"][:SIZE]
    stirred = voynich[:]
    rng.shuffle(stirred)
    print(f"\nVoynich words: same twice running {repeats(voynich)[0]:.2%} (stirred {repeats(stirred)[0]:.2%}), "
          f"near twin {repeats(voynich)[1]:.2%} (stirred {repeats(stirred)[1]:.2%})")


if __name__ == "__main__" and "--follow-ups" in sys.argv:
    follow_ups()
