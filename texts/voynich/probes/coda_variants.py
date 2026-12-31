#!/usr/bin/env python3
"""Does a new reading of a word ending bring the EVA codas closer to Chinese?
Each variant puts one ending before the baseline coda list (sound_classes.EVA_CODAS) and reports the coda
distance (half-L1) to five varieties of the three medical books. Variants from the user's zodiac observations (2026-12-21):
final y = -p (okary = ʿaqrab), final d = entering stop -t/-k (oteesed = al-asad), final o after e = nasal -n
(osarsheeeo = sartan); final -l/-r as open endings (gap 6: vowel or tone marks, not consonants).
Usage: coda_variants.py"""
from collections import Counter

import sound_classes as sc
from bath_homophones import medical_characters
from voynich_corpus import tokens

VARIANTS = {  # name → endings put in front of the baseline list (first match wins)
    "baseline": [],
    "final y = -p": [("dy", "NG"), ("y", "P")],
    "final d = -k": [("d", "K")],
    "final d = -t (with l/r)": [("d", "T/L/R")],
    "final eo/eeo = -n": [("eo", "N")],
    "final o = -n": [("o", "N")],
    "final dy = open": [("dy", "open")],
    "final dy, l, r = open": [("dy", "open"), ("l", "open"), ("r", "open")],
    "final dy, r = open, l = -t/-k": [("dy", "open"), ("r", "open"), ("l", "K")],
    "final l/r = open": [("l", "open"), ("r", "open")],
    "final r = open, l = -t/-k": [("r", "open"), ("l", "K")],
    "final l = open, r = -t/-k": [("l", "open"), ("r", "K")],
}


def eva_codas(endings):
    codas = Counter()
    for t in tokens():
        codas[next(c for spelling, c in endings + sc.EVA_CODAS if t.word.endswith(spelling))] += 1
    return codas


def main():
    text = medical_characters()
    chinese = {name: sc.shares(sc.variety(text, field, parse)[1], sc.CODA_CLASSES) for name, field, parse in sc.VARIETIES}
    print(f"{'variant':26}" + "".join(f"{c:>7}" for c in sc.CODA_CLASSES) + "  " + " ".join(f"{n[:9]:>9}" for n in chinese) + "     mean")
    for name, values in chinese.items():
        print(f"{'  ' + name[:24]:26}" + "".join(f"{100 * v:7.1f}" for v in values))
    for name, endings in VARIANTS.items():
        eva = sc.shares(eva_codas(endings), sc.CODA_CLASSES)
        distances = [sum(abs(a - b) for a, b in zip(eva, c)) / 2 for c in chinese.values()]
        print(f"{name:26}" + "".join(f"{100 * v:7.1f}" for v in eva) + "  "
              + " ".join(f"{d:9.3f}" for d in distances) + f"  {sum(distances) / len(distances):.3f}")


if __name__ == "__main__":
    main()
