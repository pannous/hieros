#!/usr/bin/env python3
"""Candidates for the Latin letters the mirror key never makes (L, P, B, also F, G, Q), each taken from the ring
itself (user's question 2026-12-25): f/p = L (their unshifted ring letter), n = P (its shifted ring letter, instead of
IN), d = B at the word's start (its shifted ring letter; D elsewhere), k = F before e-less words is not tried. Each
variant changes one thing in the best key; prints the letters covered by Latin words (mirror_segment.py) and the letter
shares, so the eye can see which candidate fills its gap without breaking the rest."""
from collections import Counter

import mirror_page
from mirror_page import KEYS
from mirror_segment import cut
from mirror_longest import runs, KEY
from ring_mapping import latin_words

BASE = KEYS[KEY]
VARIANTS = {"best key": BASE,
            "f/p = L": BASE | {"P": "I", "F": "I", "p": "L", "f": "L"},
            "n = P (aiin = IP …)": BASE | {"N": "IP"},
            "word-start d = B (D elsewhere)": BASE | {"start d": "B"},
            "all three": BASE | {"p": "L", "f": "L", "N": "IP", "start d": "B"}}
WATCH = "LPBDONI"


def read_with_start_d(word, table):
    if table.get("start d") and word.startswith("d"):
        return mirror_page.read("\x00" + word[1:], table | {"\x00": table["start d"]})
    return mirror_page.read(word, table)


def main():
    latin = {w.lower() for w, n in latin_words().items() if 3 <= len(w) <= 14 and n >= 3}
    vulgate = Counter("".join(w * min(n, 50) for w, n in latin_words().items()))
    v_total = sum(vulgate.values())
    print("variant                           covered %  " + "  ".join(f"{c:>5}" for c in WATCH))
    print(f"{'Latin (Vulgate)':33} {'':9}  " + "  ".join(f"{100 * vulgate[c] / v_total:5.1f}" for c in WATCH))
    lines_eva = [eva.split() for _, eva, _ in runs()]
    for name, table in VARIANTS.items():
        readings = [[read_with_start_d(w, table) for w in reversed(words)] for words in lines_eva]
        text = "".join("".join(r) for r in readings).upper()
        letters = Counter(text)
        left = sum(cut("".join(r), latin)[0] for r in readings)
        print(f"{name:33} {100 * (len(text) - left) / len(text):8.1f}   "
              + "  ".join(f"{100 * letters[c] / len(text):5.1f}" for c in WATCH))


if __name__ == "__main__":
    main()
