#!/usr/bin/env python3
"""User (2026-12-25): eyeball whether any Voynich words read as spelled-out numbers under a reasonable mapping.
The commonest words are read through the 17.md ring keys (shifted, unshifted) and the filled mirror keys
(mirror_page.KEYS, word reversed), and matched by consonant skeleton and by edit distance against number words of
Latin, Italian, German and Hebrew (romanized) up to 100 plus hundred/thousand. Printed for the eye: closest number word
per reading, only near hits. No score: a single hit is a candidate."""
import re
from collections import Counter

from eyeball_lists import SCHEMA_SHIFTED, SCHEMA_UNSHIFTED, schema_spell
from mirror_page import KEYS, read
from spelled_numbers import SEMITIC, TOP_NUMBER, UNITS, spell
from voynich_corpus import tokens
from eyeball_lists import glyphs

TOP_WORDS, MAX_DISTANCE, MIN_LENGTH = 400, 1, 3
HEBREW_ROMAN = ("echad shtayim shalosh arba chamesh shesh sheva shmone tesha eser esrim shloshim arbaim chamishim "
                "shishim shivim shmonim tishim mea elef").split()
VOWELS = re.compile(r"[aeiouyh]")
FORWARD_KEYS = {"ring shifted": SCHEMA_SHIFTED, "ring unshifted": SCHEMA_UNSHIFTED}


def number_words():
    words = {}
    for language in UNITS:
        for n in range(1, TOP_NUMBER + 1):
            for piece in spell(language, n).split():
                words.setdefault(piece, f"{language} {n}")
    words.update({w: "Hebrew" for w in HEBREW_ROMAN})
    return words


def distance(a, b):
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        previous, row[0] = row[0], i
        for j, y in enumerate(b, 1):
            previous, row[j] = row[j], min(row[j] + 1, row[j - 1] + 1, previous + (x != y))
    return row[-1]


def readings(word):
    for name, table in FORWARD_KEYS.items():
        yield name, schema_spell(word, {k: v for k, v in table.items() if isinstance(v, str)}).lower().replace("h", "")
    for name, table in list(KEYS.items())[2:5]:
        yield "mirror " + name.split(":")[0], read(word, table)


def main():
    numbers = number_words()
    skeletons = {VOWELS.sub("", w): w for w in numbers if len(VOWELS.sub("", w)) >= 2}
    common = Counter(t.word for t in tokens()).most_common(TOP_WORDS)
    for word, count in common:
        hits = []
        for name, text in readings(word):
            if len(text) < MIN_LENGTH:
                continue
            best = min(numbers, key=lambda n: distance(text, n))
            if distance(text, best) <= MAX_DISTANCE and len(best) >= MIN_LENGTH:
                hits.append(f"{name}: {text} ~ {best} ({numbers[best]})")
            if (skeleton := VOWELS.sub("", text)) in skeletons:
                hits.append(f"{name}: {text} skeleton {skeleton} = {skeletons[skeleton]}")
        if hits:
            print(f"{word:10} {glyphs(word):8} {count:5}  " + "; ".join(hits))


if __name__ == "__main__":
    main()
