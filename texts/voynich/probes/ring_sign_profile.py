#!/usr/bin/env python3
"""Frequency and word position of each f57v ring sign in the running text, to test letter readings
(e.g. a b c d e … vs futhark-like F U Th R K …): a common letter cannot sit on a nearly absent sign."""
from collections import Counter, defaultdict
from alphabet_spell import GLYPH, corpus_words

RING = ["o", "l", "d", "r", "v", "x", "k", "m", "p", "@169;", "t", "r", "@170;", "@171;", "y", "c", "@172;"]
RING_UNICODE = "󿐔 󿐚 󿐉 󿐃 󿐛 󿐜 󿐢 󿐄 󿐡 󿑩 󿐣 󿐃 󿑪 󿑫 󿐗 󿐌 󿑀".split()
POSITIONS = ["init", "mid", "final", "alone"]


def position(i, length):
    return "alone" if length == 1 else "init" if i == 0 else "final" if i == length - 1 else "mid"


def profile():
    count, where = Counter(), defaultdict(Counter)
    for _, word in corpus_words():
        glyphs = GLYPH.findall(word)
        for i, g in enumerate(glyphs):
            count[g] += 1
            where[g][position(i, len(glyphs))] += 1
    total = sum(count.values())
    print("slot sign EVA     freq%  " + "  ".join(f"{p:>5}" for p in POSITIONS))
    for slot, (g, u) in enumerate(zip(RING, RING_UNICODE)):
        n = sum(where[g].values()) or 1
        shares = "  ".join(f"{100 * where[g][p] / n:5.0f}" for p in POSITIONS)
        print(f"{slot:4} {u}  {g:6} {100 * count[g] / total:6.2f}  {shares}   ({count[g]} tokens)")


if __name__ == "__main__":
    profile()
