#!/usr/bin/env python3
"""Night shift: is "the ending of one word influences the beginning of the next" (notes/facts.md: +0.178 bits above
shuffled order, Latin words +0.037) simply what happens when spaces are put into a running stream at places that are
not word boundaries? Cutting a stream splits natural letter pairs, so the sign before a space should predict the sign
after it. Measured the same way for: Voynich lines; Latin prose with its own spaces and with spaces at random; spelled
numbers (Hebrew, Italian) with spaces at number boundaries and at random. Junction information = mutual information
of (last sign of a word, first sign of the next) within a line, minus the same with the words shuffled in the line."""
import math
import random
import re
from collections import Counter, defaultdict

from entropy_languages import latin
from spelled_numbers import respaced, spell_big, spell_semitic
from voynich_corpus import glyphs, tokens

SEED, LINE_WORDS, SHUFFLES, NUMBERS, LATIN_CHARS = 11, 9, 5, 20_000, 200_000
HEBREW_MORPHEME_CUTS = {  # night shift: cut Hebrew number words only at morpheme boundaries, never at random
    "and as its own word": (re.compile(r"(?<!\S)ו(?=\S)"), "ו "),
    "and moved to the word before": (re.compile(r" ו(?=\S)"), "ו "),
    "plural ending moved to the next word": (re.compile(r"(ים|ות) (?=\S)"), r" \1"),
}


def information(pairs):
    joint = Counter(pairs)
    left, right = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    n = len(pairs)
    return sum(c / n * math.log2(c * n / (left[a] * right[b])) for (a, b), c in joint.items())


def junction(lines, rng):
    def pairs(lines_):
        return [(a[-1], b[0]) for words in lines_ for a, b in zip(words, words[1:])]
    real = information(pairs(lines))
    shuffled = sum(information(pairs([rng.sample(w, len(w)) for w in lines])) for _ in range(SHUFFLES)) / SHUFFLES
    return real - shuffled


def as_lines(chars):
    words = "".join(chars).split()
    return [[list(w) for w in words[i:i + LINE_WORDS]] for i in range(0, len(words) - LINE_WORDS, LINE_WORDS)]


def voynich_lines():
    lines = defaultdict(list)
    for t in tokens():
        if t.locus == "P":
            lines[(t.folio, t.line)].append(glyphs(t.word))
    return [w for w in lines.values() if len(w) > 1]


def main():
    rng = random.Random(SEED)
    big = range(1, 10000)
    weights = [1 / n for n in big]
    prose = latin()[:LATIN_CHARS]
    hebrew = list(" ".join(spell_semitic("Hebrew", n) for n in rng.choices(big, weights, k=NUMBERS)))
    italian = list(" ".join(spell_big("Italian", n) for n in rng.choices(big, weights, k=NUMBERS)))
    rows = {"Voynich lines": voynich_lines(),
            "Latin prose, own spaces": as_lines(prose), "Latin prose, random spaces": as_lines(respaced(prose, rng)),
            "Hebrew numbers, own spaces": as_lines(hebrew), "Hebrew numbers, random spaces": as_lines(respaced(hebrew, rng)),
            "Italian numbers, own spaces": as_lines(italian),
            "Italian numbers, random spaces": as_lines(respaced(italian, rng))}
    hebrew_text = "".join(hebrew)
    for name, (pattern, replacement) in HEBREW_MORPHEME_CUTS.items():
        rows[f"Hebrew numbers, {name}"] = as_lines(pattern.sub(replacement, hebrew_text))
    for title, lines in rows.items():
        print(f"{title:52} junction information above shuffled {junction(lines, rng):+.3f} bits")


if __name__ == "__main__":
    main()
