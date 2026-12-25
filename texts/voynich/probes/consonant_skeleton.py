#!/usr/bin/env python3
"""Abjad reading (night shift 2026-12-25, after the Hebrew letters behind the f57v ring): perhaps only consonants are
written with ring signs and the vowels are left out, as in Hebrew. Each line is read through the 17.md keys, every
vowel the key yields is dropped, the line is joined (user: one Voynich word is not one Latin word), optionally
reversed, and cut into consonant skeletons of Vulgate words (MIN_SKELETON+ consonants). Control: the same line with its
words shuffled. Eyeball the sample lines: a skeleton cut is only interesting where the Latin words make sense."""
import random

from eyeball_lists import SCHEMA_SHIFTED, SCHEMA_UNSHIFTED, schema_spell
from gap_vowels import corpus_lines
from mirror_segment import MIN_COUNT, coverage, cut
from ring_mapping import latin_words

VOWELS = set("AEIOUY")
MIN_SKELETON, MAX_SKELETON = 3, 10
KEYS = {"shifted": SCHEMA_SHIFTED, "unshifted": SCHEMA_UNSHIFTED}
DIRECTIONS = {"forwards": lambda run: run, "line backwards": lambda run: run[::-1]}
SEED, CONTROL_RUNS, SAMPLE = 4, 3, ("f1r.1", "f1r.2", "f38v.3", "f103r.4", "f75r.10")


def skeleton(text):
    return "".join(letter for letter in text.upper() if letter.isalpha() and letter not in VOWELS).lower()


def read_line(words, key, direction):
    letters = [skeleton(schema_spell(w, {k: v for k, v in key.items() if len(v) == 1 and v.isupper()}))
               for w in words]
    return [direction("".join(letters))]


def main():
    vocabulary = {s for w, n in latin_words().items() if n >= MIN_COUNT
                  if MIN_SKELETON <= len(s := skeleton(w)) <= MAX_SKELETON}
    print(f"{len(vocabulary)} Vulgate consonant skeletons of {MIN_SKELETON}-{MAX_SKELETON} consonants")
    lines = list(corpus_lines())
    rng = random.Random(SEED)
    for key_name, key in KEYS.items():
        for direction_name, direction in DIRECTIONS.items():
            real = coverage([read_line(w, key, direction) for _, w in lines], vocabulary)
            controls = [coverage([read_line(rng.sample(w, len(w)), key, direction) for _, w in lines], vocabulary)
                        for _ in range(CONTROL_RUNS)]
            print(f"\n# {key_name}, {direction_name}: real {real:.1f} %, words shuffled "
                  f"{min(controls):.1f}-{max(controls):.1f} %")
            for locus, words in lines:
                if locus in SAMPLE:
                    print(f"  {locus:9} {' '.join(words)}\n  {'':9} "
                          f"{' '.join(cut(read_line(words, key, direction)[0], vocabulary)[1])}")


if __name__ == "__main__":
    main()
