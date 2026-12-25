#!/usr/bin/env python3
"""Loose spaces or true word edges? For each ending.opening pair a.b: observed/expected across a space (pairs inside a
line, drawing gaps left out), and the share of all meetings of the two signs that are written joined inside a word.
Pairs often written joined may be one unit with an optional space; pairs never joined are rules between words.
Then the share of the link (information between last and first sign) that each class carries, per Currier language."""
import math
import sys
from collections import Counter, defaultdict

from seed_words import SIGN
from voynich_corpus import tokens

LANGUAGES = ("A", "B")
MIN_SPACED = 20  # pairs across a space for a cell to be classed
LOOSE, EDGE = 0.2, 0.05  # share of meetings written joined: at least LOOSE = loose space, below EDGE = true edge
SHOWN = 18


def lift_table(pairs):
    joint, left, right, n = Counter(pairs), Counter(a for a, _ in pairs), Counter(b for _, b in pairs), len(pairs)
    return {cell: (c, c * n / (left[cell[0]] * right[cell[1]])) for cell, c in joint.items()}, left, right, n


def main():
    lines = defaultdict(list)
    for t in tokens():
        if t.locus == "P":
            lines[t.folio, t.line].append(t)
    for language in LANGUAGES:
        chosen = [toks for toks in lines.values() if toks[0].L == language]
        spaced = [(SIGN.findall(a.word)[-1], SIGN.findall(b.word)[0])
                  for toks in chosen for a, b in zip(toks, toks[1:]) if not b.after_gap]
        joined = [pair for toks in chosen for t in toks for pair in zip(SIGN.findall(t.word), SIGN.findall(t.word)[1:])]
        across, *_, n = lift_table(spaced)
        inside, _, _, _ = lift_table(joined)
        share = Counter()
        rows = []
        for (a, b), (c, lift) in across.items():
            left, right = sum(v for (x, _), (v, _) in across.items() if x == a), sum(v for (_, y), (v, _) in across.items() if y == b)
            bits = c / n * math.log2(c * n / (left * right))
            joined_n = inside.get((a, b), (0, 0))[0]
            joined_share = joined_n / (joined_n + c)
            kind = ("rare" if c < MIN_SPACED else "loose space" if joined_share >= LOOSE
                    else "true edge" if joined_share < EDGE else "between")
            share[kind] += bits
            rows.append((bits, a, b, lift, c, joined_n, joined_share, kind))
        total = sum(share.values())
        print(f"language {language}: {len(spaced)} spaced pairs, {total:.3f} bits (raw)")
        print("  share of bits: " + "  ".join(f"{k} {v / total:.0%}" for k, v in share.most_common()))
        print(f"  {'pair':7}{'spaced o/e':>11}{'spaced n':>9}{'joined n':>9}{'joined':>8}{'bits':>7}  class")
        for bits, a, b, lift, c, jn, js, kind in sorted(rows, reverse=True)[:SHOWN]:
            print(f"  {a + '.' + b:7}{lift:11.2f}{c:9}{jn:9}{js:8.0%}{bits / total:7.0%}  {kind}")


if __name__ == "__main__":
    sys.exit(main())
