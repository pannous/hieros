#!/usr/bin/env python3
"""The commonest Voynich words beside the commonest number words, by eye (user's assumption 2026-12-25: words are
spelled-out numbers). Hebrew without vowel letters, German and Italian, 1-9,999, compactly written with ligatures (a dot
separates the signs), and German with one digit word per written word. Numbers drawn log-uniformly.
Below: how much one word tells about the next one's shape. If a number ran over several words (thousands, hundreds,
units, tens), the kinds of word would follow each other in a fixed order."""
import random
from collections import Counter, defaultdict

from entropy_languages import latin
from homonyms import glyphs as drawn
from number_order import SEED
from numeral_slots import benford_numbers, information
from shared_roots import COMPACT_LENGTH, GALLOWS
from spelled_numbers import VOWEL_LETTERS, ligatures, spell_big, spell_semitic
from voynich_corpus import glyphs, tokens

SHOWN, TOP, KINDS = 24, 10, 30  # KINDS: the commonest words kept apart in the next-word test, the rest is one kind
RARE = "(rare)"


def top_words(title, words, show):
    """words: lists of signs"""
    counts, n = Counter(map(tuple, words)), len(words)
    ranked = counts.most_common(SHOWN)
    lengths = [sum(len(w) * c for w, c in part) / sum(c for _, c in part) for part in (ranked, counts.items())]
    print(f"\n{title}: top word {ranked[0][1] / n:.1%}, top {TOP} together {sum(c for _, c in ranked[:TOP]) / n:.0%}, "
          f"length of the top {SHOWN} {lengths[0]:.1f} signs, of all {lengths[1]:.1f}")
    print("   " + "  ".join(f"{show(w)} {c / n:.1%}" for w, c in ranked))


def next_word(title, lines, rng):
    """bits one word tells about the next, minus the same in stirred order over the whole text"""
    common = {w for w, _ in Counter(w for x in lines for w in x).most_common(KINDS)}
    lines = [[w if w in common else RARE for w in x] for x in lines]
    pool = [w for x in lines for w in x]
    rng.shuffle(pool)
    stirred, at = [], 0
    for x in lines:
        stirred.append(pool[at:at + len(x)])
        at += len(x)
    real, chance = (information([p for x in t for p in zip(x, x[1:])]) for t in (lines, stirred))
    print(f"   {title:44} {real - chance:+.3f} bits (stirred {chance:.3f})")


def main():
    rng = random.Random(SEED)
    running = [t for t in tokens() if t.locus == "P"]
    lines = defaultdict(list)
    for t in running:
        lines[t.folio, t.line].append(t.word)
    numbers = benford_numbers(rng)
    top_words("Voynich", [glyphs(t.word) for t in running], lambda w: f"{''.join(w)} {drawn(''.join(w))}")
    hebrew = [spell_semitic("Hebrew", n).replace(" ", "").translate(VOWEL_LETTERS) for n in numbers]
    for title, words in (("Hebrew numbers, no vowel letters", hebrew),
                         ("German numbers", [spell_big("German", n) for n in numbers]),
                         ("Italian numbers", [spell_big("Italian", n) for n in numbers])):
        top_words(title + ", ligatures", ligatures(words, COMPACT_LENGTH), "·".join)
    split = [spell_big("German", n, "all").split() for n in numbers]
    top_words("German, one digit word per word", [list(w) for x in split for w in x], "".join)
    top_words("Latin prose", [list(w) for w in "".join(latin()).split()], "".join)

    print("\nWhat a word tells about the next one:")
    voynich = list(lines.values())
    next_word("Voynich, words", voynich, rng)
    next_word("Voynich, inner words of the line", [x[1:-1] for x in voynich], rng)
    next_word("Voynich, which gallows or none", [["".join(g for g in w if g in GALLOWS) for w in x[1:-1]] for x in voynich], rng)
    next_word("German, one digit word per word", [[w for x in split for w in x]], rng)
    next_word("German, one whole number per word", [["".join(x) for x in split]], rng)
    next_word("Latin prose", ["".join(latin()).split()], rng)


if __name__ == "__main__":
    main()
