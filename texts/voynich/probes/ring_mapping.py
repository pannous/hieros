#!/usr/bin/env python3
"""Reads the text with the f57v ring as a letter table (notes/theories/seventeen_europe.md).
line = every sign is the letter of the line before it; own = every sign is the letter of its own line.
Only words written wholly in ring signs are read; the rest needs signs the ring does not have.
Side note: the same count for all 17 ways of turning the letters against the ring.

usage: ring_mapping.py                     counts of the common words
       ring_mapping.py --sample 8 --seed 1  random paragraph lines read aloud with both tables; signs missing from
                                            the ring take the slot the user gave them (HOMES), one pen group = one letter"""
import argparse
import html
import random
import re
from collections import Counter
from pathlib import Path

from read_aloud import eva_to_unicode
from voynich_corpus import tokens

RING = ["o", "l", "d", "r", "v", "x", "k", "m", "fp", "@169;", "t", "r", "@170;", "@171;", "y", "c", "@172;"]
LATIN = "ABCDEFGILMNOPRSTU"
HOMES = {"a": 1, "s": 12, "i": 14, "n": 14, "e": 16, "h": 16, "q": 17}  # user's notes: sign missing from the ring -> ring slot
PEN_GROUPS = [(r"[cs]h", "c"), (r"e+", "e"), (r"i+n?", "n")]  # ch, sh, eee, iin are read as one letter
READINGS = {"line": 1, "own": 0}  # how many lines back the letter of a sign is found
LATIN_TEXTS = Path(__file__).parent / "data/latin"
GLYPH = re.compile(r"@\d+;|.")
TOP = 25


def letter_table(shift):
    table = {}
    for slot, signs in enumerate(RING):
        for sign in [signs] if signs.startswith("@") else signs:
            table.setdefault(sign, []).append(LATIN[(slot - shift) % len(LATIN)])
    return table


def readings(word, table):
    """every spelling of the word (r stands in two slots), none if a sign is not in the ring"""
    spellings = [""]
    for sign in GLYPH.findall(word):
        spellings = [s + letter for s in spellings for letter in table.get(sign, [])]
    return spellings


def latin_words():
    counts = Counter()
    for page in LATIN_TEXTS.glob("*.html"):
        text = html.unescape(re.sub(r"<[^>]+>", " ", page.read_text(errors="replace"))).upper()
        counts.update(re.findall(r"[A-Z]+", text.replace("J", "I").replace("V", "U")))
    return counts


def homed_table(shift):
    """one letter per sign: r is slot 4 only, since s has slot 12"""
    table = {sign: letters[0] for sign, letters in letter_table(shift).items()}
    return table | {sign: LATIN[(slot - 1 - shift) % len(LATIN)] for sign, slot in HOMES.items()}


def spell(word, table):
    for group, sign in PEN_GROUPS:
        word = re.sub(group, sign, word)
    return "".join(table.get(sign, "?") for sign in GLYPH.findall(word))


def sample(count, seed):
    glyph = eva_to_unicode()
    lines = {}
    for t in tokens():
        if t.locus == "P":
            lines.setdefault((t.folio, t.line), []).append(t.word)
    for (folio, line), words in random.Random(seed).sample(sorted(lines.items()), count):
        print(f"{folio}.{line}\n  EVA    {' '.join(words)}\n  signs  {' '.join(''.join(glyph.get(s, s) for s in w) for w in words)}")
        for name, shift in READINGS.items():
            table = homed_table(shift)
            print(f"  {name:5}  {' '.join(spell(w, table) for w in words)}")


def common_words():
    words = Counter(t.word for t in tokens())
    latin = Counter({w: n for w, n in latin_words().items() if n >= 3})
    total = sum(words.values())
    ring_only = {w: n for w, n in words.items() if readings(w, letter_table(0))}
    print(f"Latin tokens {sum(latin.values())}, forms {len(latin)}; Voynich words written only in ring signs: "
          f"{sum(ring_only.values())} of {total} tokens, {len(ring_only)} forms\n")
    for name, shift in READINGS.items():
        table = letter_table(shift)
        print(f"== {name}: " + "  ".join(f"{s}={'/'.join(v)}" for s, v in table.items()))
        for word, n in sorted(ring_only.items(), key=lambda x: -x[1])[:TOP]:
            print(f"  {word:8} {n:4}  " + "  ".join(f"{s}{f' (Latin, {latin[s]}x)' if latin[s] else ''}" for s in readings(word, table)))
        print()
    print("== side note: all 17 turns, words of 2+ signs that give a Latin word")
    for shift in range(len(LATIN)):
        table = letter_table(shift)
        hits = {w: [s for s in readings(w, table) if latin[s]] for w in ring_only if len(GLYPH.findall(w)) > 1}
        hits = {w: s for w, s in hits.items() if s}
        best = sorted(hits, key=lambda w: -ring_only[w])[:8]
        print(f"  {shift:2} o={table['o'][0]}  tokens {sum(ring_only[w] for w in hits):5}  forms {len(hits):3}  "
              + " ".join(f"{w}={'/'.join(hits[w])}" for w in best))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--sample", type=int, default=0)
    parser.add_argument("--seed", type=int, default=1)
    options = parser.parse_args()
    if options.sample:
        sample(options.sample, options.seed)
    else:
        common_words()
