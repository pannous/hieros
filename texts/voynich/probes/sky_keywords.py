#!/usr/bin/env python3
"""Topic words of the star and zodiac pages, and of the 'stars' recipe pages (user 2026-12-22)
Each group against the rest of the book and, for the recipes, against the rest of language B. Labels count too. Score = log-likelihood; pages = on how many pages of the group.
usage: PYTHONPATH=. python3 sky_keywords.py"""
import re
from collections import Counter, defaultdict
from math import log

from homonyms import glyphs
from voynich_corpus import stem_tokens

GROUPS = {"sun, moon and star pages (f67r1-f68v3)": lambda t: t.folio[:3] in ("f67", "f68"),
          "zodiac (f70v2-f73v)": lambda t: t.I == "Z",
          "stars recipes (f103-f116)": lambda t: t.I == "S"}
MIN_COUNT, MIN_PAGES, TOP = 4, 3, 16


def likelihood(a, n, b, m):
    expected = (a + b) * n / (n + m), (a + b) * m / (n + m)
    return 2 * sum(x * log(x / e) for x, e in zip((a, b), expected) if x)


def main():
    everything = [t for t in stem_tokens() if re.fullmatch("[a-z]+", t.word)]
    for name, test in GROUPS.items():
        inside = [t for t in everything if test(t)]
        rest = [t for t in everything if not test(t) and (t.L == "B" or "recipes" not in name)]
        pages = defaultdict(set)
        for t in inside:
            pages[t.word].add(t.folio)
        a, b = Counter(t.word for t in inside), Counter(t.word for t in rest)
        n, m = len(inside), len(rest)
        rows = [(likelihood(c, n, b[w], m), w, c, (c / n) / ((b[w] + .5) / m)) for w, c in a.items() if c >= MIN_COUNT and len(pages[w]) >= MIN_PAGES and c / n > b[w] / m]
        print(f"{name}: {n} words, {len({t.folio for t in inside})} pages")
        for score, w, c, times in sorted(rows, reverse=True)[:TOP]:
            print(f"   {w} {glyphs(w)}  {c} here, {b[w]} elsewhere, ×{times:.1f}, {len(pages[w])} pages, score {score:.0f}")


if __name__ == "__main__":
    main()
