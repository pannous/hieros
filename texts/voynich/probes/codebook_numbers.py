#!/usr/bin/env python3
"""Ping-pong (partner's suggestion): one word = one whole value from a codebook. Every distinct Latin word gets a
number (by frequency rank, commonest = 1, or drawn at random from 1-9,999), the running Latin text is written as
those spelled-out numbers, compacted with ligatures to the Voynich's 5 signs per word, and measured: entropy, word
length, distinct share, start-end dependence, a one-per-word sign class like the gallows, and junction information."""
import random
from collections import Counter

from entropy_languages import latin
from junction_spacing import as_lines, junction
from shared_roots import best_class
from spelled_numbers import VOWEL_LETTERS, ligatures, row, signs_as_text, spell_big, spell_semitic

SEED, LARGEST_CODE, VOYNICH_LENGTH = 13, 9999, 5.0
SPELLERS = {"Hebrew skeleton": lambda n: spell_semitic("Hebrew", n).replace(" ", "").translate(VOWEL_LETTERS),
            "German": lambda n: spell_big("German", n),
            "Italian": lambda n: spell_big("Italian", n)}


def codebooks(words, rng):
    ranked = [w for w, _ in Counter(words).most_common()]
    drawn = rng.sample(range(1, LARGEST_CODE + 1), len(ranked))
    return {"by rank": {w: i for i, w in enumerate(ranked, 1)}, "random 1-9999": dict(zip(ranked, drawn))}


def main():
    rng = random.Random(SEED)
    words = [w for w in "".join(latin()).split() if w.isalpha()]
    print(f"Latin running text: {len(words)} words, {len(set(words))} distinct")
    for book, code in codebooks(words, rng).items():
        for language, spell in SPELLERS.items():
            spelled = {w: spell(n) for w, n in code.items() if n <= LARGEST_CODE}
            text = [spelled[w] for w in words if w in spelled]
            for bound in (False, True):
                compact = ligatures(text, VOYNICH_LENGTH, bound)
                title = f"{book}, {language}, {'bound' if bound else 'count'}"
                chars = signs_as_text(compact)
                row(title, chars)
                best_class(title, compact)
                print(f"   junction {junction(as_lines(chars), rng):+.3f}")


if __name__ == "__main__":
    main()
