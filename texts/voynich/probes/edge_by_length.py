#!/usr/bin/env python3
"""Do short lines weaken the link from the last sign of a word to the first sign of the next, and so make Currier A look weaker?
Link in bits as in edge_by_hand, but against partners dealt again among all drawn pairs: stirring inside a line, as there,
changes little in a short line and so hides part of the link. Pairs across a drawing are left out.
By line length, and by place in the line: first pair, last pair, pairs between."""
import random
import sys
from collections import defaultdict
from statistics import mean, stdev

from edge_by_hand import information, share_qo
from line_distance import SECTIONS
from repeat_pool import SEED
from voynich_corpus import tokens

PAIRS = 400  # per draw
DRAWS = 200
LENGTHS = {"up to 6 words": range(2, 7), "7 to 9 words": range(7, 10), "10 words and more": range(10, 99)}
LANGUAGES = {"Currier A": "A", "Currier B": "B"}


def groups():
    found = {name: (lambda t, lang=lang: t.L == lang) for name, lang in LANGUAGES.items()}
    return found | {name: (lambda t, kind=kind: (t.I + t.L).startswith(kind)) for name, kind in SECTIONS.items() if kind}


def lines_of(wanted):
    lines = defaultdict(list)
    for t in tokens():
        if t.locus == "P" and wanted(t):
            lines[t.folio, t.line].append(t)
    return [line for line in lines.values() if len(line) > 1]


def pairs_of(line):
    """neighbours of one line, None where a drawing stands between"""
    return [None if b.after_gap else (a.word, b.word) for a, b in zip(line, line[1:])]


def cuts(lines):
    yield "all", [p for line in lines for p in pairs_of(line)]
    for name, lengths in LENGTHS.items():
        yield name, [p for line in lines if len(line) in lengths for p in pairs_of(line)]
    long_enough = [pairs_of(line) for line in lines if len(line) > 3]
    yield "first pair of the line", [p[0] for p in long_enough]
    yield "pairs between", [q for p in long_enough for q in p[1:-1]]
    yield "last pair of the line", [p[-1] for p in long_enough]


def draw(pairs, rng):
    chosen = rng.sample(pairs, PAIRS)
    left, right = zip(*chosen)
    return information(chosen) - information(list(zip(left, rng.sample(right, PAIRS))))


def main():
    rng = random.Random(SEED)
    for group, wanted in groups().items():
        print(f"{group:26}{'pairs':>7}{'link, bits':>16}{'qo- after -y':>14}{'after others':>14}")
        for name, pairs in cuts(lines_of(wanted)):
            pairs = [p for p in pairs if p]
            if len(pairs) < PAIRS:
                print(f"  {name:24}{len(pairs):7}  too few")
                continue
            values = [draw(pairs, rng) for _ in range(DRAWS)]
            print(f"  {name:24}{len(pairs):7}{mean(values):9.3f} ± {stdev(values):.3f}{share_qo(pairs, True):13.0%}{share_qo(pairs, False):14.0%}")
        print()


if __name__ == "__main__":
    sys.exit(main())
