#!/usr/bin/env python3
"""Isomorph test for numeral month names on f67r1 (sound values unknown, only structure).
Chinese 十一/十二, Tibetan bcu gcig/bcu gnyis, Mongolian arban nigen/arban qoyar: month 11 = month 10 + month 1,
month 12 = month 10 + month 2. For every start and direction of the 12-label circle, score how well the labels
obey that (glyph-sequence similarity), and compare the best score with random 12-label sets from other pages.
days(): the same idea for the 30 nymph labels of a zodiac page read as day numbers 初一…初十 | 十一…十九 | 廿一…廿九:
labels in one decade share a prefix, days n, n+10, n+20 share a unit suffix. Readings: every ring order, direction
and start in the first ring; null: the same page's labels shuffled over the ring positions."""
import random
from itertools import permutations
from difflib import SequenceMatcher
from voynich_corpus import glyphs, tokens

PAGE = "f67r1"
MONTHS = 12
NULL_SETS = 5000
LABEL_LOCI = {"L", "R"}  # labels and radial labels
DAYS, AFFIX, DAY_SHUFFLES = 30, 3, 200
HALF_SIGNS = {"Aries": ("f70v1", "f71r"), "Taurus": ("f71v", "f72r1")}  # two 15-label pages make one sign
DECADES = [range(0, 10), range(10, 19), range(20, 29)]  # 0-based days 1–10, 11–19, 21–29
UNITS = [(n, n + 10, n + 20) for n in range(9)]  # days n+1, n+11, n+21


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


def zodiac_rings():
    """{folio: [[label, …] per ring]} for zodiac pages; a ring = the labels between two circular text lines;
    a label = one transcription line, its words joined (comma-split words like air,aim stay one label)."""
    pages, last_line = {}, None
    for t in tokens():
        if t.I != "Z":
            continue
        rings = pages.setdefault(t.folio, [[]])
        if t.locus == "C" and rings[-1]:
            rings.append([])
        elif t.locus in LABEL_LOCI:
            if (t.folio, t.line) == last_line:
                rings[-1][-1] += t.word
            else:
                rings[-1].append(t.word)
        last_line = (t.folio, t.line)
    return {f: [r for r in rings if r] for f, rings in pages.items()}


def shared_start(a, b):
    n = 0
    while n < min(len(a), len(b), AFFIX) and a[n] == b[n]:
        n += 1
    return n / AFFIX


def group_contrast(parts, groups):
    label_of = {i: k for k, g in enumerate(groups) for i in g}
    within, across = [], []
    for a in label_of:
        for b in label_of:
            if a < b:
                (within if label_of[a] == label_of[b] else across).append(shared_start(parts[a], parts[b]))
    return sum(within) / len(within) - sum(across) / len(across)


def day_score(sequence):
    """Decade prefixes shared (first glyphs) + unit suffixes shared (last glyphs, read backwards)."""
    split = [glyphs(w.replace(".", "")) for w in sequence]
    return group_contrast(split, DECADES) + group_contrast([g[::-1] for g in split], UNITS)


def day_readings(rings):
    for order in permutations(rings):
        for direction in (1, -1):
            oriented = [r[::direction] for r in order]
            for start in range(len(oriented[0])):
                yield oriented[0][start:] + oriented[0][:start] + [w for r in oriented[1:] for w in r]


def best_day_score(rings):
    return max(day_score(s) for s in day_readings(rings))


def days():
    pages = zodiac_rings()
    for sign, halves in HALF_SIGNS.items():
        pages[sign] = [r for half in halves for r in pages.pop(half)]
    for folio, rings in pages.items():
        if sum(map(len, rings)) < DAYS - 1:
            continue
        observed = best_day_score(rings)
        pool, sizes, beats = [w for r in rings for w in r], [len(r) for r in rings], 0
        for _ in range(DAY_SHUFFLES):
            random.shuffle(pool)
            it = iter(pool)
            beats += best_day_score([[next(it) for _ in range(n)] for n in sizes]) >= observed
        print(f"{folio} rings {sizes}: best day score {observed:.3f}, shuffled ≥: {beats / DAY_SHUFFLES:.2f}")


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
    days()
