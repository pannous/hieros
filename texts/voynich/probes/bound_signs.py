#!/usr/bin/env python3
"""Blind test of 'the ring lists the free-standing signs': for every sign, the share of its uses inside a fixed group
(ch/sh and bench gallows c?h, qo, e-runs, i-runs with the sign closing them, a + iin/in/r/l/m), ranked.
Does one cut separate the ring signs from the rest?"""
import re
import sys
from collections import Counter

from edge_signs import ON_RING
from voynich_corpus import tokens

GROUPS = re.compile(r"c[ktpf]h|[cs]h|qo|e+|a?i+[nrlms]?|a[rlmn]")
SIGN = re.compile(r"@\d+;|.")
MIN_USES = 100


def main():
    bound, total = Counter(), Counter()
    for t in tokens():
        if t.locus != "P":
            continue
        w = t.word
        covered = [False] * len(w)
        for m in GROUPS.finditer(w):
            if m.end() - m.start() > 1 or m.group() in ("e",):
                for i in range(m.start(), m.end()):
                    covered[i] = True
        for m in SIGN.finditer(w):
            s = m.group()
            total[s] += 1
            bound[s] += covered[m.start()]
    rows = sorted(((bound[s] / n, s, n) for s, n in total.items() if n >= MIN_USES), reverse=True)
    print(f"{'sign':6}{'ring':>5}{'uses':>7}{'in a fixed group':>18}")
    for share, s, n in rows:
        print(f"{s:6}{'yes' if s in ON_RING else '':>5}{n:7}{share:18.0%}")
    best = max(((sum((s in ON_RING) == (share < cut) for share, s, _ in rows), cut)
                for cut in sorted({share for share, _, _ in rows} | {1.01})), key=lambda x: x[0])
    misses = [s for share, s, _ in rows if (s in ON_RING) != (share < best[1])]
    print(f"best cut at {best[1]:.0%}: {best[0]} of {len(rows)} signs on the right side; misses: {' '.join(misses)}")


if __name__ == "__main__":
    sys.exit(main())
