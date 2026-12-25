#!/usr/bin/env python3
"""Can any placing of Isidore's 17 letters on the f57v ring make the gallows k, t vowels while r and c (ch/sh) stay
consonants? The edge rule read as syllables needs it (partner, probes/coda_and_onset.py). All 17 turns, both directions."""
import sys

from ring_mapping import LATIN, RING

VOWELS = set("AEIOU")
SHOWN = ["o", "l", "d", "r", "k", "t", "y", "c", "fp"]


def placing(turn, direction):
    table = {}
    for slot, signs in enumerate(RING):
        letter = LATIN[(direction * slot - turn) % len(LATIN)]
        for sign in [signs] if signs.startswith("@") else [signs]:
            table.setdefault(sign, []).append(letter)
    return table


def main():
    print("turn dir  " + " ".join(f"{s:>5}" for s in SHOWN) + "   k,t vowels  r,c consonants")
    for direction in (1, -1):
        for turn in range(len(LATIN)):
            t = placing(turn, direction)
            vowel = lambda s: all(x in VOWELS for x in t[s])
            consonant = lambda s: all(x not in VOWELS for x in t[s])
            mark = "  <== fits" if vowel("k") and vowel("t") and consonant("r") and consonant("c") else ""
            print(f"{turn:4} {direction:3}  " + " ".join(f"{'/'.join(t[s]):>5}" for s in SHOWN)
                  + f"   {vowel('k') and vowel('t')!s:11} {consonant('r') and consonant('c')!s:5}{mark}")


if __name__ == "__main__":
    sys.exit(main())
