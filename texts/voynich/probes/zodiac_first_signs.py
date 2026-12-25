#!/usr/bin/env python3
"""Partner's idea (Liber Runarum: an alphabet laid in order on the zodiac): does each zodiac page prefer its own first sign
(after the prefix o-/y-/qo-), and do those signs follow the ring order along the zodiac? Candidates listed, no verdict."""
import re
import sys
from collections import Counter

from voynich_corpus import tokens

PAGES = [("f70v2", "Pisces"), ("f70v1", "Aries dark"), ("f71r", "Aries light"), ("f71v", "Taurus light"), ("f72r1", "Taurus dark"),
         ("f72r2", "Gemini"), ("f72r3", "Cancer"), ("f72v3", "Leo"), ("f72v2", "Virgo"), ("f72v1", "Libra"), ("f73r", "Scorpio"),
         ("f73v", "Sagittarius")]
RING = ["o", "l", "d", "r", "v", "x", "k", "m", "f", "@169;", "t", "r", "@170;", "@171;", "y", "c", "@172;"]
SIGN = re.compile(r"c[ktpf]h|[cs]h|@\d+;|.")
PREFIX = re.compile(r"^(qo|o|y)(?=.)")
TOP = 5


def first_sign(word):
    return SIGN.findall(PREFIX.sub("", word))[0]


def main():
    words = {page: [] for page, _ in PAGES}
    for t in tokens():
        if t.folio in words and t.locus != "P":
            words[t.folio].append(t.word)
    everything = Counter(first_sign(w) for ws in words.values() for w in ws)
    total = sum(everything.values())
    print("first sign after the prefix, labels and circle text of each zodiac page; lift against all zodiac pages")
    for page, name in PAGES:
        counts = Counter(first_sign(w) for w in words[page])
        n = sum(counts.values())
        best = sorted(counts, key=lambda s: -(counts[s] / n) / (everything[s] / total) if counts[s] >= 3 else 0)[:TOP]
        print(f"  {page:6} {name:13} {n:3} words  most common: "
              + " ".join(f"{s}:{c}" for s, c in counts.most_common(TOP))
              + "   most over-represented: " + " ".join(f"{s} {counts[s] / n / (everything[s] / total):.1f}" for s in best))


if __name__ == "__main__":
    sys.exit(main())
