#!/usr/bin/env python3
"""Rare signs as forms of common ones (user's schema in 17.md, 2026-12-25): for each rare sign and its proposed
partner, where in the word each stands (start / middle / end, share of uses), and how many word types with the rare
sign become known words when it is replaced by the partner."""
import re
from collections import Counter

from voynich_corpus import tokens

PAIRS = [("u", "an"), ("u", "a"), ("g", "d"), ("j", "d"), ("z", "k"), ("z", "m"), ("b", "y"), ("x", "k"), ("v", "d")]
SHOW = 8


def place_profile(sign, words):
    places = Counter()
    for word, n in words.items():
        for m in re.finditer(re.escape(sign), word):
            places["start" if m.start() == 0 else "end" if m.end() == len(word) else "mid"] += n
    total = sum(places.values()) or 1
    return f"{total:6} uses: start {100 * places['start'] // total:3}% mid {100 * places['mid'] // total:3}% end {100 * places['end'] // total:3}%"


def main():
    words = Counter(t.word for t in tokens())
    for rare, partner in PAIRS:
        with_rare = [w for w in words if rare in w]
        hits = sorted(((w, w.replace(rare, partner)) for w in with_rare if words[w.replace(rare, partner)]),
                      key=lambda h: -words[h[1]])
        print(f"\n{rare} → {partner}\n  {rare}: {place_profile(rare, words)}\n  {partner}: {place_profile(partner, words)}")
        print(f"  {len(hits)} of {len(with_rare)} word types become known words: "
              + ", ".join(f"{a}→{b} ({words[b]})" for a, b in hits[:SHOW]))


if __name__ == "__main__":
    main()
