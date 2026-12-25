#!/usr/bin/env python3
"""Ring signs as Hebrew letters (night shift 2026-12-25, after hebrew.md): the 17 ring places take the Hebrew letter
behind Isidore's Greek list, by position or by value; o and a are the vowel letters ו and א, i is י, n is נ, e/h are
left out (pointing). Hebrew runs right to left, so a scribe copying it left to right writes each line backwards: lines
are read both ways, joined (user: one Voynich word is not one word), and cut into words of a Hebrew text. Control: the
same line with its words shuffled. Eyeball the sample lines in Hebrew letters."""
import random
import re
from collections import Counter

from gap_vowels import corpus_lines
from letter_distribution import HEBREW_TEXT
from mirror_segment import coverage, cut

FINALS = str.maketrans("ךםןףץ", "כמנפצ")
COMMON = {"o": "ו", "a": "א", "l": "א", "d": "ב", "r": "ג", "v": "ד", "x": "ה", "k": "ו", "m": "י", "f": "כ",
          "t": "מ", "s": "נ", "i": "י", "n": "נ", "g": "ב", "j": "ב"}
KEYS = {"by position (p = pe)": COMMON | {"p": "פ", "y": "ר", "c": "ש", "q": "ת"},
        "by value (p = pe)": COMMON | {"p": "פ", "y": "ק", "c": "ר", "q": "ש"},
        "by position (p = kaf)": COMMON | {"p": "כ", "y": "ר", "c": "ש", "q": "ת"}}
DIRECTIONS = {"forwards": lambda run: run, "line backwards": lambda run: run[::-1]}
MIN_WORD, MAX_WORD, MIN_COUNT = 3, 9, 3
SEED, CONTROL_RUNS, SAMPLE = 5, 3, ("f1r.1", "f1r.2", "f38v.3", "f103r.4", "f75r.10")


def hebrew_words():
    counts = Counter(w.translate(FINALS) for w in re.findall(r"[\u05d0-\u05ea]+", HEBREW_TEXT.read_text()))
    return {w for w, n in counts.items() if n >= MIN_COUNT and MIN_WORD <= len(w) <= MAX_WORD}


def read_line(words, key, direction):
    letters = "".join(key.get(sign, "") for word in words for sign in re.sub(r"[cs]h", lambda m: m[0][0], word))
    return [direction(letters)]


def main():
    vocabulary = hebrew_words()
    print(f"{len(vocabulary)} Hebrew words of {MIN_WORD}-{MAX_WORD} letters seen {MIN_COUNT}+ times")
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
                    pieces = cut(read_line(words, key, direction)[0], vocabulary)[1]
                    print(f"  {locus:9} {' '.join(words)}\n  {'':9} "
                          + " ".join(f"[{p}]" if p in vocabulary else p for p in pieces))


if __name__ == "__main__":
    main()
