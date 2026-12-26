#!/usr/bin/env python3
"""The ring counted through the full 23-letter Latin alphabet with o = A (night shift 2026-12-26, lead from spell_key_checks.py: o d t s
got the letters of their own ring places 1 3 11 12).
1 again? The best key is fitted to texts that had no part in S1; do signs again get the letter of their ring place?
2 by eye: the ring in that alphabet, shifted -2 … +2, forwards, each word backwards, whole line from the right, and with the shift
  carried over (each word moved by the ring place of the last ring sign of the word before).
usage: PYTHONPATH=. python3 ring_full_alphabet.py > ring_full_alphabet.out"""
import random
import re
from collections import Counter

from holy_names import names, page
from recipe_repetition import RECIPES, recipe_book
from ring_syllables import DIRECTIONS, LATIN_WORDS
from spell_key_checks import RING, hits
from spell_shift import JOINED, LATIN, SEED, best_keys, costs
from voynich_corpus import tokens

DEALS, SIZE = 4000, 6000
PLACES = RING | {"v": 5, "x": 6}
OFF_RING = {"a": "o", "e": "i", "i": "i", "n": "n", "C": "h", "S": "s", "N": "n", "M": "n", "h": "h"}  # vowels as in S1, benches as they look
SAMPLES, SHOWN_LINES, SHIFTS = ("f1r", "f3r", "f78r", "f103r"), 3, (0, -1, 1, -2, 2)


def joined(word):
    for group, sign in JOINED.items():
        word = word.replace(group, sign)
    return word


def moved(sign, steps):
    return LATIN[(PLACES[sign] - 1 + steps) % len(LATIN)] if sign in PLACES else OFF_RING.get(sign, sign)


def again(lines):
    words = Counter(joined(w) for line in lines.values() for w in line)
    signs = [s for s, _ in Counter(s for w, n in words.items() for s in w * n).most_common(len(LATIN))]
    words = Counter({w: n for w, n in words.items() if set(w) <= set(signs)})
    german = [w for path in sorted(RECIPES.glob("b*.xml")) for w in recipe_book(path)[1]]
    targets = {"Liber Juratus, names": [w for w in names(page("juratus")) if len(w) > 2], "Ars Notoria, names": [w for w in names(page("notoria")) if len(w) > 2],
               "Latin": [w.lower() for w in LATIN_WORDS], "German recipes": german}
    print("## 1 Signs that get the letter of their own ring place, keys fitted to other texts (two best starts)")
    for name, text in targets.items():
        text = [w.replace("w", "v").replace("j", "i").replace("u", "v") for w in text[:SIZE]]
        text = [w for w in text if w and set(w) <= set(LATIN)]
        for bits, key in best_keys(costs(text), words, signs, random.Random(SEED))[:2]:
            rng, letters, found = random.Random(SEED), list(key.values()), hits(key, RING)
            dealt = [len(hits(dict(zip(key, rng.sample(letters, len(letters)))), RING)) for _ in range(DEALS)]
            print(f"  {name:22}{bits:.2f} bits: {len(found)} {' '.join(f'{s}={key[s]}' for s in found) or '-':16} by chance {sum(d >= len(found) for d in dealt) / DEALS:.0%} | " + " ".join(f"{s}={key[s]}" for s in RING if s in key))


def carried(line, direction):
    """every ring sign of a word moves by the place of the last ring sign of the word before"""
    out, key = [], 0
    for word in line:
        out.append("".join(moved(s, direction * key) for s in word))
        key = next((PLACES[s] for s in reversed(word) if s in PLACES), key)
    return out


def main():
    lines = {}
    for t in tokens():
        if t.locus == "P" and re.fullmatch("[acdefhiklmnopqrstvxy]+", t.word):
            lines.setdefault((t.folio, t.line), []).append(t.word)
    again(lines)
    shown = [k for folio in SAMPLES for k in [k for k in lines if k[0] == folio][:SHOWN_LINES]]
    ways = {f"every ring sign {k:+d}": lambda line, k=k: ["".join(moved(s, k) for s in w) for w in line] for k in SHIFTS}
    ways |= {"shift carried over, back": lambda line: carried(line, -1), "shift carried over, on": lambda line: carried(line, 1)}
    print("\n## 2 Ring in the full alphabet")
    for name, way in ways.items():
        for pen in ("forwards", "each word backwards", "whole line from the right"):
            print(f"\n### {name}, {pen}")
            for key in shown:
                print(f"  {key[0]}.{key[1]:<3} {' '.join(way(DIRECTIONS[pen]([joined(w) for w in lines[key]])))}")


if __name__ == "__main__":
    main()
