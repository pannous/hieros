#!/usr/bin/env python3
"""Fillers or not? Strip the line-start mark y/d/s before ch/sh (probes/line_marks.py) and qo-/o-/y- everywhere
(voynich_corpus.split_prefix), then compare the bare bodies at line start (not paragraph first lines) with the bodies
inside lines (neither first nor last). Fillers predict the same body frequencies. Distance = half the summed share
differences over all bodies; chance = the same distance between an equal-sized random sample of inside words and the rest."""
import random
import re
import sys
from collections import Counter, defaultdict

from line_marks import MARKED
from repeat_pool import SEED
from voynich_corpus import split_prefix, tokens

DRAWS = 200
SHOWN = 12


def body(word, line_start):
    if line_start and MARKED.match(word):
        word = word[1:]
    return split_prefix(word)[1]


def distance(a, b):
    ca, cb, na, nb = Counter(a), Counter(b), len(a), len(b)
    return sum(abs(ca[k] / na - cb[k] / nb) for k in set(ca) | set(cb)) / 2


def main():
    rng = random.Random(SEED)
    lines = defaultdict(list)
    for t in tokens():
        if t.locus == "P":
            lines[t.folio, t.line].append(t)
    groups = {"line start, marked ch/sh words": [], "line start, all words": [], "inside line": []}
    for toks in lines.values():
        if not toks[0].para_start:
            groups["line start, all words"].append(body(toks[0].word, True))
            if MARKED.match(toks[0].word):
                groups["line start, marked ch/sh words"].append(body(toks[0].word, True))
        groups["inside line"] += [body(t.word, False) for t in toks[1:-1]]
    inside = groups["inside line"]
    inside_bench = [b for b in inside if re.match(r"c?[sc]h", b)]
    for name, comparison in (("line start, all words", inside), ("line start, marked ch/sh words", inside_bench)):
        start = groups[name]
        chance = sorted(distance(s := rng.sample(comparison, len(start)), comparison) for _ in range(DRAWS))
        print(f"{name} ({len(start)}) against inside-line {'ch/sh ' if 'marked' in name else ''}bodies ({len(comparison)}): "
              f"distance {distance(start, comparison):.2f}, chance 90 %: {chance[DRAWS // 20]:.2f}-{chance[-DRAWS // 20]:.2f}")
        cs, ci, ns, ni = Counter(start), Counter(comparison), len(start), len(comparison)
        ratio = sorted(((cs[k] / ns) / (ci[k] / ni), k) for k in ci if ci[k] >= 30)
        print("  rarer at line start: " + "  ".join(f"{k} {r:.2f}" for r, k in ratio[:SHOWN]))
        print("  commoner at line start: " + "  ".join(f"{k} {r:.2f}" for r, k in ratio[::-1][:SHOWN]))


if __name__ == "__main__":
    sys.exit(main())
