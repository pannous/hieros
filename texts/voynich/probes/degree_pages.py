#!/usr/bin/env python3
"""Ping-pong: the zodiac labels switch from a-words to e-words between Cancer and Leo (a 78 -> 35 %, e 17 -> 62 %,
early against late pages), while the ring text does not. Can a running count make such a page-to-page step? The
pages carry about 30 labels, so the count tried is the degrees of the circle: 30 per sign, signs in order, spelled as
number words; against 30 values drawn from 1-360 at random per page. Printed per page: the share of words containing
each of the commonest letters, and the largest step between neighbouring pages."""
import random
from collections import Counter

from spelled_numbers import VOWEL_LETTERS, spell_big, spell_semitic

SIGNS = "Aries Taurus Gemini Cancer Leo Virgo Libra Scorpio Sagittarius Capricorn Aquarius Pisces".split()
PER_SIGN, SEED, LETTERS_SHOWN, RANDOM_RUNS = 30, 19, 6, 200
SPELLERS = {"German": lambda n: spell_big("German", n), "Italian": lambda n: spell_big("Italian", n),
            "Hebrew skeleton": lambda n: spell_semitic("Hebrew", n).replace(" ", "").translate(VOWEL_LETTERS)}


def shares(page, letters):
    return [sum(letter in word for word in page) / len(page) for letter in letters]


def largest_step(pages, letters):
    table = [shares(p, letters) for p in pages]
    return max((abs(b[i] - a[i]), letters[i], k + 1) for k, (a, b) in enumerate(zip(table, table[1:]))
               for i in range(len(letters)))


def main():
    rng = random.Random(SEED)
    for language, spell in SPELLERS.items():
        degrees = [[spell(n) for n in range(k * PER_SIGN + 1, (k + 1) * PER_SIGN + 1)] for k in range(len(SIGNS))]
        letters = [c for c, _ in Counter(c for page in degrees for w in page for c in set(w)).most_common(LETTERS_SHOWN)]
        print(f"\n## {language}: share of the {PER_SIGN} degree words per sign containing " + " ".join(letters))
        for sign, page in zip(SIGNS, degrees):
            print(f"  {sign:12} " + "  ".join(f"{c} {s:4.0%}" for c, s in zip(letters, shares(page, letters))))
        step, letter, at = largest_step(degrees, letters)
        randoms = sorted(largest_step([[spell(rng.randint(1, 360)) for _ in range(PER_SIGN)] for _ in SIGNS], letters)[0]
                         for _ in range(RANDOM_RUNS))
        print(f"  largest step between neighbours: {step:.0%} in {letter}, {SIGNS[at - 1]} -> {SIGNS[at]}; "
              f"random pages: median {randoms[RANDOM_RUNS // 2]:.0%}, 95th percentile {randoms[int(RANDOM_RUNS * .95)]:.0%}")


if __name__ == "__main__":
    main()
