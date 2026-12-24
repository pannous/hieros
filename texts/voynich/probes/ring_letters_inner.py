"""Innermost ring of f57v (18 single signs) and the single-sign columns of f66r and f49v, read with the Isidore letters at every offset of the outer list.
Does the favourite offset (sign n+1 = line n) give a more word-like change of vowel and consonant than others?
Second table: the same over random assignments of the letters to the signs."""
import random
from ring_letters_fit import FAVOURITE, ISIDORE_LATIN

RING = "o l d r v x k m f L9v t r @170 @171 y c @172".split()
LISTS = {  # ZL 3b; signs that are not in the outer list (aiin, s, sh ...) stay unread
    "f57v innermost ring": "o v l r m aiin d @170 c f s y l k x l r @171",
    "f66r column": "y o s sh y d o f @169 x air d sh y f f y o d s f c @172 x t o @195 l r t o x p d",
    "f49v column": "f o r y e v k s p o @192 y e v @164 p o @192 y e v d y e k y"}
VOWELS, UNKNOWN = set("AEIOU"), "."
TRIALS = 20000


def read(letters, signs):
    value = {"p": letters[RING.index("f")]}
    for sign, letter in zip(RING, letters):
        value.setdefault(sign, letter)  # r: the first of its two places
    return "".join(value.get(sign, UNKNOWN) for sign in signs)


def alternations(text):
    return sum((a in VOWELS) != (b in VOWELS) for a, b in zip(text, text[1:]) if UNKNOWN not in (a, b))


def report(name, signs):
    rows = [read([ISIDORE_LATIN[(i - offset) % 17] for i in range(17)], signs) for offset in range(17)]
    pairs = sum(UNKNOWN not in p for p in zip(rows[0], rows[0][1:]))
    print(f"\n== {name}: {pairs} readable neighbour pairs; vowel/consonant changes and different vowels per offset")
    for offset, text in enumerate(rows):
        mark = "  <- line before" if offset == FAVOURITE else "  <- own line" if offset == 0 else ""
        print(f"{offset:3} {text} changes {alternations(text)} vowels {len(set(text) & VOWELS)}{mark}")
    observed, rng = alternations(rows[FAVOURITE]), random.Random(1)
    reached = sum(alternations(read(rng.sample(ISIDORE_LATIN, 17), signs)) >= observed for _ in range(TRIALS))
    print(f"random letter assignments with >= {observed} changes: {reached / TRIALS:.3f}")


def joint_report():
    """All three lists together, so that none is picked after the fact"""
    def total(letters):
        return sum(alternations(read(letters, signs.split())) for signs in LISTS.values())
    totals = [total([ISIDORE_LATIN[(i - offset) % 17] for i in range(17)]) for offset in range(17)]
    rng = random.Random(1)
    reached = sum(total(rng.sample(ISIDORE_LATIN, 17)) >= totals[FAVOURITE] for _ in range(TRIALS))
    print(f"\n== all lists: changes per offset {totals}; line before {totals[FAVOURITE]}, random >= {reached / TRIALS:.3f}")


if __name__ == "__main__":
    for name, signs in LISTS.items():
        report(name, signs.split())
    joint_report()
