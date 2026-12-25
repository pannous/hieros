#!/usr/bin/env python3
"""Do the place-bound signs of ordinary Latin scribes tie letters to word places as strongly as the Voynich does?
Latin prose, all lower case, rewritten step by step: v/u, long and round s, con- and -us signs, final -m, -rum, -que,
then cut into syllables (each syllable a word). Measure of positional_ties: bits a sign gives about first/middle/last.
Last table: the same at equal unit length, because short units tie letters to places by themselves;
with Timm's generated text, Bavarian (Megenberg) and languages written syllable by syllable.
First columns there: average length, share of units with 3+ signs, different units among the first SAMPLE.
Scribal signs are applied per syllable, as if the scribe wrote every syllable as a word."""
import random
import re
import sys

from pypinyin import Style, lazy_pinyin

from entropy_languages import CHINESE, han, jyutping, tibetan, unihan_reading
from positional_ties import report, tie
from repeat_pool import SEED, timm_sample
from ring_dot_vowels import german_words
from ring_syllables import LATIN_WORDS
from seed_words import SIGN
from voynich_corpus import tokens

NOVEL = "西遊記"
LENGTHS = range(3, 8)
SAMPLE = 30_000
MIN_UNITS = 500  # fewer units of one length: no value shown
VOWELS = "aeiouy"
LETTER_FORMS = [(r"^[uv]", "v"), (r"(?<!^)v", "u"), (r"s(?!$)", "ſ")]
ABBREVIATIONS = [(r"^co[nm]", "ꝯ"), (r"us$", "ꝰ"), (r"rum$", "ꝝ"), (r"que$", "ꝗ"), (r"m$", "ꝫ"),
                 (r"^p[eo]r", "ꝑ"), (r"^pr[aeo]", "ꝓ"), (r"^q[uv]", "ꝙ"), (r"et$", "ꝫ"), (r"(?<=.)er", "’")]
INITIAL_V_AS_U = rf"^v(?![{VOWELS}lr])"  # vnd, vber
GERMAN_ABBREVIATIONS = [(r"e[nm]$", "ē"), (r"(?<=.)er", "’"), (r"^und$", "ñ")]


def syllabified(words, pattern):
    split = [pattern.findall(w) for w in words]
    whole = [s for w, s in zip(words, split) if "".join(s) == w]
    print(f"  {len(whole) / len(words):.1%} of the words split without loss, the rest left out")
    return [s for w in whole for s in w]


def syllable_pattern(diphthongs):
    return re.compile(rf"(?:qu|[^{VOWELS}])*(?:{diphthongs}|[{VOWELS}])(?:[^{VOWELS}]+$|[^{VOWELS}](?![{VOWELS}lrh]))?")


SYLLABLE = syllable_pattern("ae|au|oe")
GERMAN_SYLLABLE = syllable_pattern("[aeou]i|ei|[aeo]u|ie|u[eo]|ae|oe")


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
    long_share = sum(len(u) >= LENGTHS[0] for u in units) / len(units)
    kinds = len({tuple(u) for u in units[:SAMPLE]}) if len(units) >= SAMPLE else "-"
    cells = [f"{sum(map(len, units)) / len(units):.1f}", f"{long_share:.0%}", f"{kinds}"]
    for length in LENGTHS:
        same = [u for u in units if len(u) == length]
        cells.append(f"{tie(same)[0]:.2f} ({len(same)})" if len(same) >= MIN_UNITS else "-")
    print(f"{name:30}" + "".join(f"{cell:>14}" for cell in cells))


def main():
    rng = random.Random(SEED)
    plain = [w.lower() for w in LATIN_WORDS]
    syllables = syllabified(plain, SYLLABLE)
    report("Latin as in positional_ties (with capitals)", [list(w) for w in LATIN_WORDS], rng)
    for name, words in (("words", plain), ("syllables", syllables)):
        report(f"Latin {name}, lower case", [list(w) for w in words], rng)
        report(f"Latin {name}, v/u and long s", [rewrite(w, LETTER_FORMS) for w in words], rng)
        report(f"Latin {name}, abbreviated", [rewrite(w, ABBREVIATIONS + LETTER_FORMS) for w in words], rng)
    languages = {name: written_units(text) for name, text in syllable_languages().items()}
    print(f"\n{'tie at length':30}" + "".join(f"{head:>14}" for head in ("average", "3+ signs", "kinds", *LENGTHS)))
    by_length("Voynich", [SIGN.findall(t.word) for t in tokens() if t.locus == "P"])
    by_length("Latin words", plain)
    by_length("Latin words, abbreviated", [rewrite(w, ABBREVIATIONS + LETTER_FORMS) for w in plain])
    by_length("Latin syllables", syllables)
    by_length("Latin syllables, abbreviated", [rewrite(s, ABBREVIATIONS + LETTER_FORMS) for s in syllables])
    german = [re.sub(INITIAL_V_AS_U, "u", w.lower()) for w in german_words()]
    german_syllables = syllabified(german, GERMAN_SYLLABLE)
    for name, units in (("words", german), ("syllables", german_syllables)):
        by_length(f"Bavarian {name}", units)
        by_length(f"Bavarian {name}, abbrev.", [rewrite(u, GERMAN_ABBREVIATIONS + LETTER_FORMS) for u in units])
    by_length("Timm's generated text", [SIGN.findall(w) for line in timm_sample()[1] for w in line])
    for name, units in languages.items():
        by_length(name, units)


if __name__ == "__main__":
    sys.exit(main())
