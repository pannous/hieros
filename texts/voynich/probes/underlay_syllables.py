#!/usr/bin/env python3
"""Latin as it stands under chant notes: written syllable by syllable. Does it behave like Voynich words?
Texts of the GregoBase chants (chant_letters.py), first verse only; the syllable division is the modern editors'.
Tie, kinds, length (scribal_ties.by_length), link from unit to unit (syllable_contact.report), equal neighbours and near twins.
The link is also taken apart: next syllable in the same word, or in the next word.
Last table: how often a pair of neighbours comes back (do-mi, mi-ni). Syllables of longer words must repeat their neighbours."""
import random
import re
import sys
import unicodedata
from collections import Counter

from chant_letters import CHANTS, SECOND_VERSE, SYLLABLE
from repeat_pool import SEED, rates, timm_sample
from ring_dot_vowels import german_words
from ring_syllables import LATIN_WORDS
from scribal_ties import (ABBREVIATIONS, GERMAN_SYLLABLE, INITIAL_V_AS_U, LENGTHS, LETTER_FORMS, SAMPLE, SYLLABLE as LATIN_SYLLABLE,
                          by_length, rewrite, syllabified, syllable_languages, written_units)
from seed_words import SIGN
from syllable_contact import entropy, report
from voynich_corpus import tokens
from word_kinds import STEPS

MARKUP = re.compile(r"<(?:alt|v|eu)>.*?</(?:alt|v|eu)>|</?\w+>|\{|\}|\[[^\]]*\]")
LIGATURES = {"æ": "ae", "œ": "oe", "ǽ": "ae"}
SHUFFLES = 5
RETURN_SAMPLE = SAMPLE // 3  # as long as Timm's text


def plain(text):
    text = MARKUP.sub("", text).lower()
    for ligature, letters in LIGATURES.items():
        text = text.replace(ligature, letters)
    return re.sub(r"[^a-z\s]", "", unicodedata.normalize("NFD", text))


def underlay(path):
    """Words of one chant, each a list of its syllables."""
    words, new_word = [], True
    for chunk, _ in SYLLABLE.findall(SECOND_VERSE.split(path.read_text(errors="replace").partition("%%")[2])[0]):
        for part in re.findall(r"\s+|\S+", plain(chunk)):
            if part.isspace():
                new_word = True
            elif new_word:
                words.append([part])
                new_word = False
            else:
                words[-1].append(part)
    return words


def information(pairs, rng):
    """Share of the possible information between the two signs of a pair, minus the same with partners shuffled."""
    ends, starts = zip(*pairs)

    def shared(partners):
        return entropy(ends) + entropy(partners) - entropy(list(zip(ends, partners)))

    chance = sum(shared(rng.sample(starts, len(starts))) for _ in range(SHUFFLES)) / SHUFFLES
    return (shared(starts) - chance) / min(entropy(ends), entropy(starts)), len(pairs)


def returning_pairs(units):
    """Share of neighbouring pairs that occur more than once."""
    pairs = Counter(zip(units, units[1:]))
    return sum(n for n in pairs.values() if n > 1) / sum(pairs.values())


def show_returning(name, units, rng):
    units = ["".join(u) for u in units[:RETURN_SAMPLE]]
    chance = sum(returning_pairs(rng.sample(units, len(units))) for _ in range(SHUFFLES)) / SHUFFLES
    real = returning_pairs(units)
    print(f"  {name:32}{len(units):8}{real:9.1%}{chance:9.1%}{real / chance:7.1f}x")


def merged_voynich(words):
    """The Voynich words after each cumulative merging step of word_kinds."""
    texts = {}
    for name, rules in STEPS[1:]:
        for pattern, value in rules:
            words = [re.sub(pattern, value, w) for w in words]
        texts["V: " + name[:28]] = words
    return texts


def main():
    rng = random.Random(SEED)
    words = [w for path in sorted(CHANTS.glob("*.gabc")) for w in underlay(path)]
    syllables = [s for w in words for s in w]
    texts = {"Voynich words": [SIGN.findall(t.word) for t in tokens() if t.locus == "P"],
             "chant syllables": [list(s) for s in syllables],
             "chant syllables, scribal signs": [rewrite(s, ABBREVIATIONS + LETTER_FORMS) for s in syllables],
             "chant words, whole": [list("".join(w)) for w in words]}
    print(" ".join("-".join(w) for w in words[2000:2025]))
    print(f"{'':30}" + "".join(f"{head:>14}" for head in ("average", "3+ signs", "kinds", *LENGTHS)))
    for name, units in texts.items():
        by_length(name, units)
    print("\nlink from the last sign of a unit to the first of the next")
    for name, units in texts.items():
        report(name, units, rng)
    inside = [(a[-1], b[0]) for w in words for a, b in zip(w, w[1:])]
    across = [(a[-1][-1], b[0][0]) for a, b in zip(words, words[1:])]
    for name, pairs in (("next syllable in the same word", inside), ("next syllable in the next word", across)):
        share, count = information(pairs, rng)
        print(f"  chant, {name:37} {share:6.1%} of the possible  ({count} pairs)")
    print("\nequal neighbours % / near twins %")
    for name, units in texts.items():
        print(f"  {name:32}" + " / ".join(f"{value:.2f}" for value in rates(["".join(u) for u in units])))
    latin, german = [w.lower() for w in LATIN_WORDS], [re.sub(INITIAL_V_AS_U, "u", w.lower()) for w in german_words()]
    texts |= {"Latin words": latin, "Latin syllables": syllabified(latin, LATIN_SYLLABLE), "Bavarian words": german,
              "Bavarian syllables": syllabified(german, GERMAN_SYLLABLE), "Timm's generated text": [w for line in timm_sample()[1] for w in line]}
    texts |= {name: written_units(text) for name, text in syllable_languages().items()}
    print(f"\n{'pairs of neighbours that return':34}{'units':>8}{'real':>9}{'shuffled':>9}")
    for name, units in (merged_voynich([t.word for t in tokens() if t.locus == "P"]) | texts).items():
        show_returning(name, units, rng)


if __name__ == "__main__":
    sys.exit(main())
