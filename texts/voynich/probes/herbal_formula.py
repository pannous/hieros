#!/usr/bin/env python3
"""Partner's probe: a herbal formula (name + "calidus et siccus in gradu") would put the same few words at places 2-8 of the
first line of the first paragraph on herbal pages. Words (prefix forms merged) over-represented there against places 2-8 of
all later lines of the same pages, Currier A and B apart."""
import sys
from collections import Counter, defaultdict

from voynich_corpus import stem, tokens

PLACES, MIN_COUNT, TOP = range(1, 8), 4, 15


def main():
    lines = defaultdict(list)
    for t in tokens():
        if t.locus == "P" and t.I == "H":
            lines[t.L, t.folio, t.line].append(t)
    for language in ("A", "B"):
        first, rest, pages_seen = Counter(), Counter(), set()
        for (lang, folio, _), toks in lines.items():
            if lang != language:
                continue
            target = first if folio not in pages_seen else rest
            pages_seen.add(folio)
            target.update(stem(t.word) for i, t in enumerate(toks) if i in PLACES)
        n1, n2 = sum(first.values()), sum(rest.values())
        lifts = sorted(((c / n1) / ((rest[w] + 0.5) / n2), w, c, rest[w]) for w, c in first.items() if c >= MIN_COUNT)
        print(f"\nCurrier {language}: {len(pages_seen)} herbal pages, {n1} words at places 2-8 of the first line, {n2} in later lines")
        for lift, w, c, r in reversed(lifts[-TOP:]):
            print(f"  {w:12} first line {c:3}  later {r:4}  lift {lift:4.1f}")


if __name__ == "__main__":
    sys.exit(main())
