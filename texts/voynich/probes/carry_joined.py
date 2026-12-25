#!/usr/bin/env python3
"""The shift carries over from one word to the next (night shift prompt), tested on joined lines (user: one Voynich
word is usually not one Latin word). Each word is read through the 17.md key (shifted, e = E: the best forward key of
gap_vowels.py), its ring letters moved by a shift that the word before sets; then the line is joined and cut into
Vulgate words. Control: the same carry rule applied to the line with its words shuffled (the carry is broken, the
letters stay). A real carry must lift the true order above its control more than the no-carry baseline does."""
import random
import re

from eyeball_lists import ISIDORE, SCHEMA_UNSHIFTED, schema_spell
from gap_vowels import KEYS, corpus_lines
from greek_numerals import TOKEN, value
from mirror_page import as_v
from mirror_segment import MAX_WORD, MIN_COUNT, MIN_WORD, coverage, cut
from ring_mapping import latin_words

KEY = KEYS["shifted, e = E"]
ENDING_CLASS = {"y": 1, "n": 2, "r": 3, "l": 4, "m": 5}
SEED, CONTROL_RUNS, SAMPLE = 2, 3, ("f1r.1", "f1r.2", "f38v.3", "f103r.4", "f75r.10")


def place(sign):
    letter = SCHEMA_UNSHIFTED.get(sign, "")
    return ISIDORE.index(letter) if len(letter) == 1 and letter in ISIDORE else None


def last_place(word):
    places = [p for p in map(place, schema_spell(word, {})) if p is not None]
    return places[-1] if places else 0


RULES = {"no carry": lambda before, index: 0,
         "last ring sign of the word before, forwards": lambda before, index: last_place(before),
         "last ring sign of the word before, backwards": lambda before, index: -last_place(before),
         "ending class of the word before (y1 n2 r3 l4 m5)": lambda before, index: ENDING_CLASS.get(before[-1], 0),
         "ending class, backwards": lambda before, index: -ENDING_CLASS.get(before[-1], 0),
         "numeral ending of the word before (an 12, ain 22, aiin 32)": lambda before, index: ending_numeral(before),
         "numeral ending, backwards": lambda before, index: -ending_numeral(before),
         "minims of the -i*n ending before (n 2, in 3, iin 4)": lambda before, index: ending_minims(before),
         "minims, backwards": lambda before, index: -ending_minims(before),
         "Greek numeral value of the word before (sum), mod 17": lambda before, index: word_value(before),
         "Greek numeral value, backwards": lambda before, index: -word_value(before),
         "one place more each word (progressive)": lambda before, index: index,
         "one place less each word": lambda before, index: -index}


def ending_numeral(word):
    """user 2026-12-25: a ≈ l = 2, n = 10 and each i before it +10, so an 12, ain 22, aiin 32"""
    match = re.search(r"(a?)(i*)n$", word)
    return (2 * len(match[1]) + 10 * (len(match[2]) + 1)) if match else 0


def word_value(word):
    """the word before as a Greek letter-numeral (ring values, an/ain/aiin 10/20/30); signs without a value add 0"""
    return sum(value(token) or 0 for token in TOKEN.findall(word))


def ending_minims(word):
    match = re.search(r"i*n$", word)
    return len(match[0]) + 1 if match else 0


def shifted(word, shift):
    out = []
    for letter in schema_spell(word, {k: v for k, v in KEY.items() if isinstance(v, str)}):
        if letter in ISIDORE and shift:
            letter = ISIDORE[(ISIDORE.index(letter) + shift) % len(ISIDORE)]
        out.append(letter)
    return "".join(out).lower()


def read_line(words, rule):
    return [shifted(w, rule(words[i - 1], i) if i else 0) for i, w in enumerate(words)]


def main():
    vocabulary = {w.lower() for w, n in latin_words().items() if MIN_WORD <= len(w) <= MAX_WORD and n >= MIN_COUNT}
    lines = list(corpus_lines())
    rng = random.Random(SEED)
    for name, rule in RULES.items():
        real = coverage([read_line(w, rule) for _, w in lines], vocabulary)
        controls = [coverage([read_line(rng.sample(w, len(w)), rule) for _, w in lines], vocabulary)
                    for _ in range(CONTROL_RUNS)]
        print(f"\n# {name}: real {real:.1f} %, words shuffled then carried {min(controls):.1f}-{max(controls):.1f} %, "
              f"lift {real - sum(controls) / len(controls):+.1f}")
        for locus, words in lines:
            if locus in SAMPLE:
                print(f"  {locus:9} {' '.join(words)}\n  {'':9} "
                      f"{as_v(' '.join(cut(''.join(read_line(words, rule)), vocabulary)[1]))}")


if __name__ == "__main__":
    main()
