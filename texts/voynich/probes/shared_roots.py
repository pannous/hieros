#!/usr/bin/env python3
"""If words are spelled-out numbers (user's assumption, 2026-12-25), the same digit roots stand in two places of a word:
vier und vier-zig, drei und drei-ßig, vier-hundert. Two predictions, without any sign-to-digit key:
1. the pieces that open a word come back further inside, in a similar rank order;
2. all pairs of roots combine freely, the same root twice included (drei-und-drei-ßig), at about the chance rate.
A piece is the onset and first vowel sign of a syllable chunk. Controls: German, Italian numbers and Latin prose.
For the Voynich the gallows, the richest root-like signs, are also counted: how many words hold two, and which.
The gallows are one class of four signs: half the words hold one, almost none two. best_class looks for four signs that
behave so in every text (in numbers written with ligatures the tens ending is such a class: -zig, -anta)."""
import random
from collections import Counter
from itertools import combinations

import numpy

from entropy_languages import latin
from homonyms import glyphs as drawn
from number_order import SEED
from numeral_slots import VOYNICH_SYLLABLE, benford_numbers, false_spaces
from spelled_numbers import NUCLEUS, VOWEL_LETTERS, ligatures, spell_big, spell_semitic, syllables
from voynich_corpus import tokens

SHOWN, ROUNDS = 12, 200
COMPACT_LENGTH = 5.0  # signs per word, as in the Voynich
CLASS_SIZE, COMMON_SIGNS, MOST_DOUBLE = 4, 24, 0.022  # Voynich: 1.1 of 50.4 % words with gallows hold two
VOYNICH_VOWELS, GALLOWS = "aoeiy", "ktpf"


def head(chunk, is_vowel):
    """onset + first vowel sign: vier → vi, keedy → ke"""
    for i, sign in enumerate(chunk):
        if is_vowel(sign):
            return chunk[:i + 1]
    return chunk


def overlap(left, right):
    """shared part of two frequency lists, 1 = the same shares"""
    a, b = sum(left.values()), sum(right.values())
    return sum(min(left[x] / a, right[x] / b) for x in left)


def report(title, words, rng, show=str):
    chains = [w for w in words if len(w) > 1]
    first, later = Counter(w[0] for w in chains), Counter(x for w in chains for x in w[1:])
    distinct = sum(len(set(w)) < len(w) for w in chains) / len(chains)
    by_length = {}
    for w in chains:
        by_length.setdefault(len(w), []).append(w)
    chance = 0
    for _ in range(ROUNDS):  # each place of the word stirred among words with as many pieces
        for group in by_length.values():
            columns = [rng.sample(c, len(c)) for c in zip(*group)]
            chance += sum(len(set(w)) < len(w) for w in zip(*columns))
    chance /= ROUNDS * len(chains)
    print(f"{title}: {len(chains)} words of 2+ pieces, first/later overlap {overlap(first, later):.2f}, "
          f"same piece twice {distinct:.1%} (chance {chance:.1%}, ×{distinct / chance:.2f})")
    for name, places in (("first", first), ("later", later)):
        n = sum(places.values())
        print(f"   {name}: " + "  ".join(f"{show(x)} {c / n:.0%}" for x, c in places.most_common(SHOWN)))


def gallows_report(words):
    held = [[g for g in w if g in GALLOWS] for w in words]
    print("Voynich gallows per word: " + "  ".join(f"{n}: {c / len(words):.1%}" for n, c in
                                                    sorted(Counter(map(len, held)).items())))
    print("   pairs: " + "  ".join(f"{a}{b} {c}" for (a, b), c in
                                    Counter(tuple(h) for h in held if len(h) == 2).most_common()))
    print("   words: " + "  ".join(f"{w} {drawn(w)} {c}" for w, c in
                                    Counter(w for w, h in zip(words, held) if len(h) == 2).most_common(SHOWN)))


def best_class(title, words):
    """the four signs that reach most words while the words holding two of them stay as rare as with the gallows"""
    signs = [x for x, _ in Counter(x for w in words for x in w).most_common(COMMON_SIGNS)]
    held = numpy.array([[list(w).count(x) for x in signs] for w in words], dtype=numpy.int16)
    best = (0, 0, "")
    for chosen in combinations(range(len(signs)), CLASS_SIZE):
        count = held[:, chosen].sum(axis=1)
        some, double = (count > 0).mean(), (count > 1).mean()
        if double <= MOST_DOUBLE * some:
            best = max(best, (some, double, " ".join(signs[i] for i in chosen)))
    print(f"   {title:34} {best[2] or 'none'}: in {best[0]:.0%} of the words, two in {best[1]:.1%}")


def main():
    rng = random.Random(SEED)
    words = [t.word for t in tokens() if t.locus == "P"]
    report("Voynich", [[head(c, VOYNICH_VOWELS.__contains__) for c in VOYNICH_SYLLABLE.findall(w)] for w in words],
           rng, lambda x: f"{x} {drawn(x)}")
    gallows_report(words)
    for language in ("German", "Italian"):
        numbers = [syllables(spell_big(language, n)) for n in benford_numbers(rng)]
        for spaces, cut in (("true spaces", numbers), ("false spaces", false_spaces(numbers, rng))):
            report(f"{language} numbers, {spaces}", [[head(c, NUCLEUS.match) for c in w] for w in cut], rng)
    prose = "".join(latin()).split()
    print("Four signs of which a word holds only one:")
    best_class("Voynich", words)
    drawn_numbers = benford_numbers(rng)
    hebrew = [spell_semitic("Hebrew", n).replace(" ", "") for n in drawn_numbers]
    texts = {"Hebrew numbers, no vowel letters": [w.translate(VOWEL_LETTERS) for w in hebrew],
             "German numbers": [spell_big("German", n) for n in drawn_numbers],
             "Italian numbers": [spell_big("Italian", n) for n in drawn_numbers],
             "German, one digit word per word": [w for n in drawn_numbers for w in spell_big("German", n, "all").split()],
             "Latin prose": prose}
    for title, text in texts.items():
        best_class(title, text)
        if sum(map(len, text)) / len(text) > COMPACT_LENGTH:
            best_class(title + ", ligatures", ligatures(text, COMPACT_LENGTH))
    report("Latin prose", [[head(c, NUCLEUS.match) for c in syllables(w)] for w in prose], rng)


if __name__ == "__main__":
    main()
