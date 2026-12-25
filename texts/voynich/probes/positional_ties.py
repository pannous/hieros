#!/usr/bin/env python3
"""How strongly are letters tied to first, middle or last place in a word?
Voynich (signs) against chant melodies written one letter per pitch (word = notes over one Latin word)
and Latin prose. Words of 3+ letters, so every word has all three places.
tie = information the letter gives about its place (bits), and the same after stirring letters inside each word."""
import random
import sys
from collections import Counter
from math import log2

from chant_letters import CHANTS, phrases
from repeat_pool import SEED
from ring_syllables import LATIN_WORDS
from seed_words import SIGN
from voynich_corpus import tokens

MIN_LENGTH = 3
SHOWN = 4  # most bound letters shown per place
MIN_COUNT = 200  # a letter needs this many uses to be shown
CHANT_KIND = "re"  # responsories


def place(i, n):
    return "first" if i == 0 else "last" if i == n - 1 else "middle"


def tie(words):
    pairs = Counter((letter, place(i, len(w))) for w in words for i, letter in enumerate(w))
    total = sum(pairs.values())
    letters, places = Counter(), Counter()
    for (letter, where), n in pairs.items():
        letters[letter] += n
        places[where] += n
    bits = sum(n / total * log2(n * total / (letters[letter] * places[where])) for (letter, where), n in pairs.items())
    return bits, pairs, letters


def stirred(words, rng):
    return [rng.sample(w, len(w)) for w in words]


def bound(pairs, letters, where):
    shares = [(pairs[letter, where] / n, letter) for letter, n in letters.items() if n >= MIN_COUNT]
    return " ".join(f"{letter} {share:.0%}" for share, letter in sorted(shares, reverse=True)[:SHOWN])


def report(name, words, rng):
    words = [w for w in words if len(w) >= MIN_LENGTH]
    bits, pairs, letters = tie(words)
    print(f"{name}: {len(words)} words, tie {bits:.3f} bits, stirred {tie(stirred(words, rng), )[0]:.3f}")
    for where in ("first", "last"):
        print(f"  most bound to {where:6}: {bound(pairs, letters, where)}")


def main():
    rng = random.Random(SEED)
    report("Voynich", [SIGN.findall(t.word) for t in tokens() if t.locus == "P"], rng)
    chant = []
    for path in sorted(CHANTS.glob("*.gabc")):
        kind, lines = phrases(path, by_word=True)
        if kind == CHANT_KIND:
            chant += [list(w) for line in lines for w in line]
    report("chant, responsories", chant, rng)
    report("Latin prose", [list(w) for w in LATIN_WORDS], rng)


if __name__ == "__main__":
    sys.exit(main())
