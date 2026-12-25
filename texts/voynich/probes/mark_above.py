#!/usr/bin/env python3
"""Does a word's front mark look up? At line starts the mark avoids the mark of the line above (partner, grammar.md).
For words inside the line: does the mark depend on the word directly above (same position in the line before),
beyond what the word on its left already says? Bits of mark shared with the mark above, given the left word's
ending, against the same with 'above' taken from another line of the page at the same position.
Same mark/body split as fused_negation.py; the body's first sign as a second target."""
import math
import random
from collections import Counter, defaultdict

from fused_negation import split
from voynich_corpus import tokens

SHUFFLES = 20
POSITIONS = {"line start": lambda i: i == 0, "inside the line": lambda i: i > 0}


def page_lines():
    pages = defaultdict(list)
    current = None
    for t in tokens():
        if t.locus != "P":
            continue
        key = (t.folio, t.line)
        if key != current:
            pages[t.folio].append([])
            current = key
        pages[t.folio][-1].append(t.word)
    return pages


def conditional_bits(triples):
    """I(target; above | left) in bits from (left, above, target) triples"""
    n = len(triples)
    joint = Counter(triples)
    left_above = Counter((l, a) for l, a, _ in triples)
    left_target = Counter((l, t) for l, _, t in triples)
    left = Counter(l for l, _, _ in triples)
    return sum(c / n * math.log2(c * left[l] / (left_above[(l, a)] * left_target[(l, t)]))
               for (l, a, t), c in joint.items())


def triples(pages, position_test, target, above_line_of):
    out = []
    for folio, rows in pages.items():
        for k in range(1, len(rows)):
            row, above = rows[k], above_line_of(rows, k)
            for i, word in enumerate(row):
                if i < len(above) and position_test(i):
                    left = row[i - 1][-1] if i else "#"
                    out.append((left, split(above[i])[0], target(word)))
    return out


def main():
    pages = page_lines()
    rng = random.Random(1)
    targets = {"mark": lambda w: split(w)[0], "body's first sign": lambda w: split(w)[1][:1]}
    print("position          target              bits (above)  bits (other line)  net")
    for position, test in POSITIONS.items():
        for target_name, target in targets.items():
            real = conditional_bits(triples(pages, test, target, lambda rows, k: rows[k - 1]))
            control = sum(conditional_bits(triples(pages, test, target,
                                                   lambda rows, k: rows[rng.choice([j for j in range(len(rows)) if j != k])]))
                          for _ in range(SHUFFLES)) / SHUFFLES
            print(f"{position:17} {target_name:19} {real:12.4f}  {control:17.4f}  {real - control:+.4f}")


if __name__ == "__main__":
    main()
