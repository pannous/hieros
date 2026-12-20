#!/usr/bin/env python3
"""Frequency and word position of each f57v ring sign in the running text, to test letter readings
(e.g. a b c d e … vs futhark-like F U Th R K …): a common letter cannot sit on a nearly absent sign."""
from collections import Counter, defaultdict
from voynich_corpus import GLYPH, tokens

RING = ["o", "l", "d", "r", "v", "x", "k", "m", "p", "@169;", "t", "r", "@170;", "@171;", "y", "c", "@172;"]
RING_UNICODE = "󿐔 󿐚 󿐉 󿐃 󿐛 󿐜 󿐢 󿐄 󿐡 󿑩 󿐣 󿐃 󿑪 󿑫 󿐗 󿐌 󿑀".split()
POSITIONS = ["init", "mid", "final", "alone"]
# text glyph → alphabet sign it is a part or variant of, applied cumulatively (who proposed it in brackets)
EQUIVALENTS = [
    ("i", "@171;", "(U) inside the ligature 󿑫 = 󿐀 + 󿑮 + 󿐁"),
    ("n", "@171;", "(U) inside the ligature 󿑫"),
    ("q", "@172;", "(U) 󿑀 ≈ 󿐝"),
    ("s", "r", "(U) 󿐊 ≈ 󿑏, the second 󿐃 slot"),
    ("h", "c", "(C) the pedestal of ch/sh, written with c"),
    ("e", "c", "(C) a single c-like stroke"),
    ("a", "o", "(C) o with a tail (variant-merge step a=o)"),
]


def position(i, length):
    return "alone" if length == 1 else "init" if i == 0 else "final" if i == length - 1 else "mid"


def profile():
    count, where = Counter(), defaultdict(Counter)
    for token in tokens():
        glyphs = GLYPH.findall(token.word)
        for i, g in enumerate(glyphs):
            count[g] += 1
            where[g][position(i, len(glyphs))] += 1
    total = sum(count.values())
    print("slot sign EVA     freq%  " + "  ".join(f"{p:>5}" for p in POSITIONS))
    for slot, (g, u) in enumerate(zip(RING, RING_UNICODE)):
        n = sum(where[g].values()) or 1
        shares = "  ".join(f"{100 * where[g][p] / n:5.0f}" for p in POSITIONS)
        print(f"{slot:4} {u}  {g:6} {100 * count[g] / total:6.2f}  {shares}   ({count[g]} tokens)")


def overlap():
    """How much of the running text the alphabet covers, and which text glyphs lie outside it."""
    count = Counter(g for token in tokens() for g in GLYPH.findall(token.word))
    total = sum(count.values())
    alphabet = set(RING)
    covered = sum(count[g] for g in alphabet)
    print(f"\nalphabet signs used in the text: {sum(count[g] > 0 for g in alphabet)}/{len(alphabet)}; "
          f"rare (<50 tokens): {[g for g in alphabet if count[g] < 50]}")
    print(f"text glyph tokens covered by the alphabet: {100 * covered / total:.1f}%")
    outside = [(g, n) for g, n in count.most_common() if g not in alphabet and n >= 50]
    print("outside the alphabet (≥50 tokens):", "  ".join(f"{g} {100 * n / total:.1f}%" for g, n in outside))
    for glyph, sign, reason in EQUIVALENTS:
        covered += count[glyph]
        print(f"  + {glyph} → {sign:6} {100 * covered / total:5.1f}%  {reason}")


if __name__ == "__main__":
    profile()
    overlap()
