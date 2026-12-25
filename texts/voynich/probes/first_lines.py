#!/usr/bin/env python3
"""Partner's probe: does a paragraph's first line draw on the line just above it, or on the first lines of other paragraphs?
Words without p/f and not first in their line; share of them with a word at most one sign away in one comparison line."""
import random
import re
import sys
from collections import defaultdict

from seed_words import SIGN, close
from voynich_corpus import tokens

SEED = 1
FULL = 6  # usable words that make a comparison line count as full


def usable(words):
    return [SIGN.findall(w) for w in words[1:] if not re.search("[pf]", w)]


def rate(words, other):
    return sum(any(close(w, o) for o in other) for w in words), len(words)


def main():
    rng = random.Random(SEED)
    lines = defaultdict(list)
    for t in tokens():
        if t.locus == "P":
            lines[t.folio, t.line].append(t)
    pages = defaultdict(list)
    for (folio, _), toks in lines.items():
        if toks[0].para_start or not pages[folio]:
            pages[folio].append([])
        pages[folio][-1].append((toks[0].line, [x.word for x in toks]))
    totals = defaultdict(lambda: [0, 0])
    for paragraphs in pages.values():
        paragraphs = [[usable(words) for _, words in p] for p in paragraphs if p]
        for i, p in enumerate(paragraphs):
            others = [q for j, q in enumerate(paragraphs) if j != i and len(q) > 1]
            if i == 0 or not others:
                continue
            above = paragraphs[i - 1]
            comparisons = {"line 1 vs last line of the paragraph above": (p[0], above[-1]),
                           "line 1 vs first line of another paragraph": (p[0], rng.choice(others)[0]),
                           "line 1 vs a middle line of another paragraph": (p[0], rng.choice(rng.choice(others)[1:]))}
            if len(above[-1]) >= FULL:
                comparisons["line 1 vs last line above, only full last lines"] = (p[0], above[-1])
            if len(p) > 1 and len(p[0]) >= FULL:
                comparisons["line 2 vs line 1 (same paragraph, full line 1)"] = (p[1], p[0])
            if len(p) > 2:
                comparisons["line 3 vs line 2 (same paragraph)"] = (p[2], p[1])
                comparisons["line 3 vs first line of another paragraph"] = (p[2], rng.choice(others)[0])
                comparisons["line 3 vs a middle line of another paragraph"] = (p[2], rng.choice(rng.choice(others)[1:]))
            for name, (words, other) in comparisons.items():
                hit, n = rate(words, other)
                totals[name][0] += hit
                totals[name][1] += n
    for name, (hit, n) in totals.items():
        print(f"  {name:48} {hit / max(n, 1):6.1%} of {n}")


if __name__ == "__main__":
    sys.exit(main())
