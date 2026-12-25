#!/usr/bin/env python3
"""Does the last word of a line still steer the first word of the next line in the same paragraph?
Openings of the first word by the ending of the line above, against the same with the line beginnings dealt again
among the lines of one page (so that a page's own habits cannot fake a link). Beside it the same cells inside the line."""
import random
import sys
from collections import defaultdict

from edge_by_hand import information
from repeat_pool import SEED
from voynich_corpus import tokens

DEALS = 2000
OPENINGS = ("qo", "o", "y", "ch", "sh", "d", "s", "a", "l")
ENDINGS = {"-y": "y", "-n": "n", "-r": "r", "-l": "l", "-m": "m"}
RANGE = (0.05, 0.95)
LANGUAGES = "AB"


def lines_of(language):
    lines = defaultdict(list)
    for t in tokens():
        if t.locus == "P" and t.L == language:
            lines[t.folio, t.line].append(t)
    return lines


def across(lines):
    """page -> [(last word of a line, first word of the next)], inside paragraphs only"""
    pages = defaultdict(list)
    for (folio, number), line in lines.items():
        below = lines.get((folio, number + 1))
        if below and not line[0].para_end and not below[0].para_start:
            pages[folio].append((line[-1].word, below[0].word))
    return pages


def share(pairs, ending, opening):
    nexts = [b for a, b in pairs if a.endswith(ending)]
    return sum(b.startswith(opening) for b in nexts) / len(nexts), len(nexts)


def dealt(pages, rng):
    out = []
    for pairs in pages.values():
        above, below = zip(*pairs)
        out += zip(above, rng.sample(below, len(below)))
    return out


def main():
    rng = random.Random(SEED)
    for language in LANGUAGES:
        lines = lines_of(language)
        pages = across(lines)
        real = [p for pairs in pages.values() for p in pairs]
        deals = [dealt(pages, rng) for _ in range(DEALS)]
        inside = [(a.word, b.word) for line in lines.values() for a, b in zip(line, line[1:]) if not b.after_gap]
        chance = sorted(information(d) for d in deals)
        above = sum(c >= information(real) for c in chance) / DEALS
        print(f"language {language}: {len(real)} line ends; link across the line end {information(real) - sum(chance) / DEALS:+.3f} bits, "
              f"as high by chance in {above:.1%} of deals")
        print("  share of openings after each ending: across the line end [chance, 90 % range] | inside the line")
        for name, ending in ENDINGS.items():
            print(f"  {name} ({share(real, ending, 'qo')[1]} line ends)")
            for opening in OPENINGS:
                value = share(real, ending, opening)[0]
                spread = sorted(share(d, ending, opening)[0] for d in deals)
                low, high = (spread[int(q * DEALS)] for q in RANGE)
                mark = "  <-- outside" if not low <= value <= high else ""
                print(f"     {opening + '-':4}{value:6.1%} [{low:5.1%} -{high:6.1%}] | {share(inside, ending, opening)[0]:6.1%}{mark}")
        print()


if __name__ == "__main__":
    sys.exit(main())
