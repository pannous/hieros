#!/usr/bin/env python3
"""Night shift: units up to a hard ending (space_reliability.units) as Latin words, the scribe's words inside a unit
as syllables. Pieces per unit against syllables per Latin word (Vulgate, vowel groups; German Megenberg beside it),
with the cut after random words as control; then the pieces read as CV syllables through the ring (first ring
consonant of the piece + a vowel chosen by the ending) for eyeballing of the commonest units."""
import random
import re
from collections import Counter

from eyeball_lists import glyphs
from letter_distribution import GERMAN_TEXT
from ring_mapping import latin_words
from space_reliability import HARD_ENDINGS, lines

VOWEL_GROUP = re.compile(r"[aeiouy]+")
MAX_SHOWN, SEED = 6, 6


def syllables(word):
    return max(1, len(VOWEL_GROUP.findall(word.lower().replace("qu", "q"))))


def shares(counter):
    total = sum(counter.values())
    return {k: counter[k] / total for k in range(1, MAX_SHOWN + 1)}


def pieces(words, hard=HARD_ENDINGS):
    out, current = [], 0
    for w in words:
        current += 1
        if w.endswith(hard):
            out.append(current)
            current = 0
    return out + ([current] if current else [])


def main():
    all_lines = list(lines())
    real = Counter(p for ws in all_lines for p in pieces(ws))
    rng = random.Random(SEED)
    hard_share = sum(w.endswith(HARD_ENDINGS) for ws in all_lines for w in ws) / sum(map(len, all_lines))
    random_cut = Counter()
    for ws in all_lines:
        current = 0
        for w in ws:
            current += 1
            if rng.random() < hard_share:
                random_cut[current] += 1
                current = 0
        if current:
            random_cut[current] += 1
    latin = Counter()
    for w, n in latin_words().items():
        latin[syllables(w)] += n
    german = Counter(syllables(w) for w in re.findall(r"[a-zäöü]+", GERMAN_TEXT.read_text(errors="replace").lower()))
    rows = {"Voynich pieces per unit": real, "random cuts (control)": random_cut, "Latin syllables per word": latin,
            "German syllables per word": german}
    print(f"{'':28}" + "".join(f"{k:>7}" for k in range(1, MAX_SHOWN + 1)) + "   mean")
    for name, counter in rows.items():
        s = shares(counter)
        mean = sum(k * n for k, n in counter.items()) / sum(counter.values())
        print(f"{name:28}" + "".join(f"{100 * s[k]:6.1f}%" for k in range(1, MAX_SHOWN + 1)) + f"   {mean:.2f}")
    print("\n# commonest units of 2+ pieces")
    multi = Counter(" ".join(u) for ws in all_lines for u in split_units(ws) if len(u) > 1)
    for u, n in multi.most_common(25):
        print(f"  {n:4} {u:24} {' '.join(glyphs(p) for p in u.split())}")


def split_units(words, hard=HARD_ENDINGS):
    out, current = [], []
    for w in words:
        current.append(w)
        if w.endswith(hard):
            out.append(current)
            current = []
    return out + ([current] if current else [])


if __name__ == "__main__":
    main()
