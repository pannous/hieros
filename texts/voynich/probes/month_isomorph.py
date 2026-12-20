#!/usr/bin/env python3
"""Isomorph test for numeral month names on f67r1 (sound values unknown, only structure).
Chinese 十一/十二, Tibetan bcu gcig/bcu gnyis, Mongolian arban nigen/arban qoyar: month 11 = month 10 + month 1,
month 12 = month 10 + month 2. For every start and direction of the 12-label circle, score how well the labels
obey that (glyph-sequence similarity), and compare the best score with random 12-label sets from other pages."""
import random
from difflib import SequenceMatcher
from voynich_corpus import glyphs, tokens

PAGE = "f67r1"
MONTHS = 12
NULL_SETS = 5000
LABEL_LOCI = {"L", "R"}  # labels and radial labels


def labels_by_page():
    """{folio: [label, …]} in reading order; a multi-word label is joined with '.'"""
    lines = {}
    for t in tokens():
        if t.locus in LABEL_LOCI:
            lines.setdefault((t.folio, t.line), []).append(t.word)
    pages = {}
    for (folio, _), words in lines.items():
        pages.setdefault(folio, []).append(".".join(words))
    return pages


def similarity(a, b):
    return SequenceMatcher(None, a, b).ratio()


def numeral_score(circle):
    """Best over starts/directions of sim(m11, m10+m1) + sim(m12, m10+m2); returns (score, start, direction)."""
    best = (0, 0, 1)
    for direction in (1, -1):
        for start in range(MONTHS):
            month = {n: glyphs(circle[(start + direction * (n - 1)) % MONTHS].replace(".", "")) for n in (1, 2, 10, 11, 12)}
            score = similarity(month[11], month[10] + month[1]) + similarity(month[12], month[10] + month[2])
            best = max(best, (score, start, direction))
    return best


def main():
    pages = labels_by_page()
    circle = [w for w in pages[PAGE] if glyphs(w)][-MONTHS:]
    score, start, direction = numeral_score(circle)
    order = [circle[(start + direction * k) % MONTHS] for k in range(MONTHS)]
    print(f"{PAGE}: best score {score:.3f}; months 1–12 read as:", " | ".join(order))
    pool = [w for p, ws in pages.items() if p != PAGE for w in ws if glyphs(w)]
    null = [numeral_score(random.sample(pool, MONTHS))[0] for _ in range(NULL_SETS)]
    print(f"random 12-label sets with score ≥ {score:.3f}: {sum(s >= score for s in null) / NULL_SETS:.3f}"
          f" (null mean {sum(null) / NULL_SETS:.3f})")


if __name__ == "__main__":
    main()
