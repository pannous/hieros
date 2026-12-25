#!/usr/bin/env python3
"""Partner's probe: inside a long paragraph, does the word pool stay level (fixed key or topic) or drift (copying from the last
lines)? Share of words in line k with a 1-sign match in line 2 of the same paragraph, by distance; baseline: line 2 of another
paragraph on the page. Voynich and Timm's copy-and-alter sample."""
import random
import re
import sys
from collections import defaultdict

from copy_runs import timm_pages, voynich_pages
from seed_words import SIGN, close

SEED, MIN_LINES, DISTANCES = 1, 10, [1, 2, 3, 5, 8]


def usable(words):
    return [SIGN.findall(w) for w in words[1:] if not re.search("[pf]", w)]


def paragraphs(page):
    groups = []
    for number, words in page:
        if number == 1 or not groups:
            groups.append([])
        groups[-1].append(usable(words))
    return groups


def share(words, other):
    return sum(any(close(w, o) for o in other) for w in words), len(words)


def drift(pages, rng):
    same, other = defaultdict(lambda: [0, 0]), defaultdict(lambda: [0, 0])
    for page in pages:
        groups = paragraphs(page)
        for i, p in enumerate(groups):
            rest = [q for j, q in enumerate(groups) if j != i and len(q) > 1]
            if len(p) < MIN_LINES or not rest:
                continue
            for d in DISTANCES:
                for target, reference in ((same, p[1]), (other, rng.choice(rest)[1])):
                    hit, n = share(p[1 + d], reference)
                    target[d][0] += hit
                    target[d][1] += n
    return same, other


def main():
    rng = random.Random(SEED)
    print(f"paragraphs of {MIN_LINES}+ lines: share of words in line 2+d matching a word of line 2 (same paragraph / another paragraph)")
    for name, pages in (("Voynich", voynich_pages()), ("Timm's sample", timm_pages())):
        same, other = drift(pages, rng)
        print(f"  {name:14} " + "  ".join(f"d={d}: {same[d][0] / max(1, same[d][1]):.0%}/{other[d][0] / max(1, other[d][1]):.0%}"
                                          for d in DISTANCES) + f"   (words at d=1: {same[1][1]})")


if __name__ == "__main__":
    sys.exit(main())
