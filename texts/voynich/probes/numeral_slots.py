#!/usr/bin/env python3
"""User (2026-12-25): treat the text as an unknown numeral language and derive its numerals from the structure,
assuming each word is one whole number and each slot of the word grammar one place value. Predictions of a
place-value reading: every slot has about 9 non-empty fillers (plus empty = zero); fillers follow a falling
Benford-like curve (small digits commoner); slots are nearly independent of one another; higher places are empty
more often. Words are parsed by a slot grammar (prefix, bench, gallows, bench, e-run, o/a, final, y); the parse rate,
filler counts and shares, emptiness and the mutual information between slots are printed."""
import math
import random
import re
from collections import Counter
from itertools import combinations

from entropy_languages import latin
from spelled_numbers import spell_big, syllables
from voynich_corpus import glyphs, tokens

SLOTS = ("prefix", "bench 1", "gallows", "bench 2", "e-run", "o/a", "final", "y")
GRAMMAR = re.compile(r"^(qo|o|y|d|s|l|r)?(ch|sh)?(ckh|cth|cph|cfh|k|t|p|f)?(ch|sh)?(e{1,3})?(o|a)?"
                     r"(iiin|iin|in|iiir|iir|ir|d|l|r|s|m|n)?(y)?$")
BENFORD = [math.log10(1 + 1 / d) for d in range(1, 10)]
TOP_SHOWN, MIN_SHARE = 12, 0.01
DIGITS = 9
FLAT = [1 / DIGITS] * DIGITS
VOYNICH_SYLLABLE = re.compile(r"[^aoeiy]*[aoeiy]+(?:[nrlmds](?![aoeiy]))?|[^aoeiy]+$")  # onset, vowels, coda
NUMBER_LANGUAGES = ("German", "Italian")
NUMBER_SAMPLE, LARGEST_NUMBER, SEED = 20000, 9999, 5
FALSE_SPACE_SHARE = 1 / 3  # junction calibration: about one Voynich space in three looks false


def information(pairs):
    joint = Counter(pairs)
    left, right = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    n = len(pairs)
    return sum(c / n * math.log2(c * n / (left[a] * right[b])) for (a, b), c in joint.items())


def ranked_shares(values):
    """Shares of the 9 commonest values, largest first, renormalised: the shape Benford speaks about when the
    sign-to-digit assignment is unknown."""
    top = [c for _, c in Counter(values).most_common(DIGITS)]
    top += [0] * (DIGITS - len(top))
    return [c / sum(top) for c in top]


def distance(shares, law):
    return sum(abs(a - b) for a, b in zip(shares, law))


def benford_row(title, values):
    shares = ranked_shares(values)
    verdict = "Benford" if distance(shares, BENFORD) < distance(shares, FLAT) else "flat"
    print(f"  {title:52} {len(set(values)):4} kinds  {' '.join(f'{x:3.0%}' for x in shares)}  "
          f"off Benford {distance(shares, BENFORD):.2f}, off flat {distance(shares, FLAT):.2f} -> nearer {verdict}")


def benford_both_ways(words, parsed):
    """The leading digit is the first filled slot read left to right, or the last filled slot read right to left."""
    print(f"\nBenford on the leading place (top {DIGITS} ranked shares; Benford "
          f"{' '.join(f'{b:3.0%}' for b in BENFORD)}):")
    for name, order in (("left to right", 1), ("right to left", -1)):
        benford_row(f"leading slot, {name}", [next(f for f in p[::order] if f) for p in parsed if any(p)])
        benford_row(f"second slot, {name}", [f[1] for p in parsed if len(f := [x for x in p[::order] if x]) > 1])
        benford_row(f"leading glyph, {name}", [glyphs(w)[::order][0] for w in words])
        benford_row(f"second glyph, {name}", [g[::order][1] for w in words if len(g := glyphs(w)) > 1])
    latin_words = [w for w in "".join(latin()).split() if w.isalpha()]
    for name, order in (("left to right", 1), ("right to left", -1)):
        benford_row(f"control: Latin letter 1, {name}", [w[::order][0] for w in latin_words])
        benford_row(f"control: Latin letter 2, {name}", [w[::order][1] for w in latin_words if len(w) > 1])
    print("  every slot on its own:")
    for i, slot in enumerate(SLOTS):
        benford_row(slot, [p[i] for p in parsed if p[i]])


def benford_numbers(rng):
    """Numbers drawn log-uniformly, so that their leading digits follow Benford exactly."""
    return [int(10 ** rng.uniform(0, math.log10(LARGEST_NUMBER + 1))) for _ in range(NUMBER_SAMPLE)]


def false_spaces(words, rng):
    """Extra spaces at random syllable boundaries, so that about a third of all spaces are false."""
    boundaries = sum(len(w) - 1 for w in words)
    chance = FALSE_SPACE_SHARE / (1 - FALSE_SPACE_SHARE) * len(words) / max(boundaries, 1)
    out = []
    for word in words:
        piece = [word[0]]
        for syllable in word[1:]:
            if rng.random() < chance:
                out.append(piece)
                piece = []
            piece.append(syllable)
        out.append(piece)
    return out


def leading_and_inner(title, syllable_words):
    for name, order in (("left to right", 1), ("right to left", -1)):
        chains = [w[::order] for w in syllable_words if len(w) > 1]
        benford_row(f"{title}, {name}, leading", [w[0] for w in chains])
        benford_row(f"{title}, {name}, inner", [s for w in chains for s in w[1:]])


def benford_syllables(words):
    """User: one syllable = one digit. A number's leading syllable should be Benford-skewed, its later syllables
    flatter; tested on syllable chains in both reading directions against spelled-out Benford numbers."""
    rng = random.Random(SEED)
    print("\nBenford on syllables (one syllable = one digit word):")
    leading_and_inner("Voynich", [VOYNICH_SYLLABLE.findall(w) for w in words])
    for language in NUMBER_LANGUAGES:
        number_words = [syllables(spell_big(language, n)) for n in benford_numbers(rng)]
        leading_and_inner(f"{language} numbers", number_words)
        leading_and_inner(f"{language} numbers, false spaces", false_spaces(number_words, rng))


def main():
    words = [t.word for t in tokens() if t.locus == "P"]
    parsed = [m.groups() for w in words if (m := GRAMMAR.match(w))]
    print(f"parsed {len(parsed)} of {len(words)} running-text words ({len(parsed) / len(words):.0%})\n")
    print(f"Benford shares for digits 1-9: {' '.join(f'{b:.0%}' for b in BENFORD)}\n")
    for i, slot in enumerate(SLOTS):
        fillers = Counter(p[i] for p in parsed if p[i])
        filled = sum(fillers.values())
        common = [f for f, c in fillers.items() if c / filled >= MIN_SHARE]
        shares = " ".join(f"{f} {c / filled:.0%}" for f, c in fillers.most_common(TOP_SHOWN))
        print(f"{slot:8} empty {1 - filled / len(parsed):4.0%}  fillers {len(fillers):2} (≥1 %: {len(common):2})  "
              f"{shares}")
    print("\nmutual information between slots (bits; independent digits give about 0):")
    for (i, a), (j, b) in combinations(enumerate(SLOTS), 2):
        mi = information([(p[i] or "-", p[j] or "-") for p in parsed])
        if mi >= 0.05:
            print(f"  {a:8} - {b:8} {mi:.2f}")
    benford_both_ways(words, parsed)
    benford_syllables(words)


if __name__ == "__main__":
    main()
