#!/usr/bin/env python3
"""Does v101 split what EVA writes as one gallows? Align v101 and ZL 3b word by word (same locus, same word count) and
list the v101 signs that stand where EVA has the gallows.
Usage: gallows_variants.py [EVA_GALLOWS ...]   (default: k t)"""
import re
import sys
from collections import Counter, defaultdict

ZL, V101 = "voynich.zl3b.txt", "voynich_v101.txt"
LINE = re.compile(r"^<(f\w+\.\d+)[,;>][^>]*>\s*(.*)$")
NOISE = re.compile(r"<[^>]*>|\{[^}]*\}|@\d+;|[!?%*\[\]()+#$=]")
EVA_UNITS = re.compile(r"ckh|cth|cph|cfh|ch|sh|.")
MIN_SHARE = 0.01


def lines(path):
    out = {}
    for raw in open(path, encoding="utf-8", errors="replace"):
        if (m := LINE.match(raw.strip())):
            out[m.group(1)] = [w for w in re.split(r"[.,\s]+", NOISE.sub("", m.group(2))) if w]
    return out


def aligned_words():
    eva, v101 = lines(ZL), lines(V101)
    for locus in eva.keys() & v101.keys():
        if len(eva[locus]) == len(v101[locus]):
            yield from zip(eva[locus], v101[locus])


def main():
    gallows = sys.argv[1:] or ["k", "t"]
    counterpart = defaultdict(Counter)  # EVA gallows → v101 sign at the same unit position
    pairs = skipped = 0
    for e, v in aligned_words():
        units = EVA_UNITS.findall(e)
        if len(units) != len(v):
            skipped += 1
            continue
        pairs += 1
        for unit, sign in zip(units, v):
            if unit in gallows:
                counterpart[unit][sign] += 1
    print(f"{pairs} word pairs aligned sign by sign ({skipped} with different lengths skipped)")
    for g in gallows:
        total = sum(counterpart[g].values())
        shown = [f"{s} {100 * n / total:.1f}%" for s, n in counterpart[g].most_common() if n / total >= MIN_SHARE]
        print(f"EVA {g} ({total}): " + ", ".join(shown))


if __name__ == "__main__":
    main()
