#!/usr/bin/env python3
"""Do the place-bound signs of ordinary Latin scribes tie letters to word places as strongly as the Voynich does?
Latin prose, all lower case, rewritten step by step: v/u, long and round s, con- and -us signs, final -m, -rum, -que,
then cut into syllables (each syllable a word). Measure of positional_ties: bits a sign gives about first/middle/last.
Last table: the same at equal unit length, because short units tie letters to places by themselves;
with Timm's generated text and languages written syllable by syllable."""
import random
import re
import sys

from pypinyin import Style, lazy_pinyin

from entropy_languages import CHINESE, han, jyutping, tibetan, unihan_reading
from positional_ties import report, tie
from repeat_pool import SEED, timm_sample
from ring_syllables import LATIN_WORDS
from seed_words import SIGN
from voynich_corpus import tokens

NOVEL = "西遊記"
LENGTHS = range(3, 8)
MIN_UNITS = 500  # fewer units of one length: no value shown
VOWELS = "aeiouy"
LETTER_FORMS = [(r"^[uv]", "v"), (r"(?<!^)v", "u"), (r"s(?!$)", "ſ")]
ABBREVIATIONS = [(r"^co[nm]", "ꝯ"), (r"us$", "ꝰ"), (r"rum$", "ꝝ"), (r"que$", "ꝗ"), (r"m$", "ꝫ"),
                 (r"^p[eo]r", "ꝑ"), (r"^pr[aeo]", "ꝓ"), (r"^q[uv]", "ꝙ"), (r"et$", "ꝫ"), (r"(?<=.)er", "’")]
SYLLABLE = re.compile(rf"(?:qu|[^{VOWELS}])*(?:ae|au|oe|[{VOWELS}])(?:[^{VOWELS}](?![{VOWELS}lrh])|[^{VOWELS}]+$)?")


def rewrite(word, rules):
    for pattern, sign in rules:
        word = re.sub(pattern, sign, word)
    return list(word)


def syllable_languages():
    text = han(CHINESE[NOVEL])
    return {"Mandarin, pinyin": lazy_pinyin(text, style=Style.NORMAL), "Cantonese, jyutping": jyutping(text, False),
            "Tang Chinese": unihan_reading(text, "kTang"), "Tibetan, Wylie": tibetan()}


def written_units(text):
    return [list(u) for u in ("".join(text) if isinstance(text[0], str) and len(text[0]) == 1 else " ".join(text)).split()]


def by_length(name, units):
    cells = []
    for length in LENGTHS:
        same = [u for u in units if len(u) == length]
        cells.append(f"{tie(same)[0]:.2f} ({len(same)})" if len(same) >= MIN_UNITS else "-")
    print(f"{name:28}" + "".join(f"{cell:>14}" for cell in cells))


def main():
    rng = random.Random(SEED)
    plain = [w.lower() for w in LATIN_WORDS]
    syllables = [s for w in plain for s in SYLLABLE.findall(w)]
    report("Latin as in positional_ties (with capitals)", [list(w) for w in LATIN_WORDS], rng)
    for name, words in (("words", plain), ("syllables", syllables)):
        report(f"Latin {name}, lower case", [list(w) for w in words], rng)
        report(f"Latin {name}, v/u and long s", [rewrite(w, LETTER_FORMS) for w in words], rng)
        report(f"Latin {name}, abbreviated", [rewrite(w, ABBREVIATIONS + LETTER_FORMS) for w in words], rng)
    languages = {name: written_units(text) for name, text in syllable_languages().items()}
    print(f"\n{'tie at length':28}" + "".join(f"{length:>14}" for length in LENGTHS))
    by_length("Voynich", [SIGN.findall(t.word) for t in tokens() if t.locus == "P"])
    by_length("Latin words", plain)
    by_length("Latin words, abbreviated", [rewrite(w, ABBREVIATIONS + LETTER_FORMS) for w in plain])
    by_length("Latin syllables", syllables)
    by_length("Timm's generated text", [SIGN.findall(w) for line in timm_sample()[1] for w in line])
    for name, units in languages.items():
        by_length(name, units)


if __name__ == "__main__":
    sys.exit(main())
