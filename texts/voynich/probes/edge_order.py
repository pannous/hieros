#!/usr/bin/env python3
"""Is the ending-to-opening link only edge fitting, or do whole words choose their neighbours?
Per section: share of neighbouring word pairs that return (underlay_syllables.returning_pairs) in the real text,
in a text whose lines keep their words but are reordered so that only last sign -> first sign follows the real
table (first word of each line kept), and with the words stirred inside each line."""
import random
import sys
from collections import Counter, defaultdict

from line_distance import SECTIONS
from repeat_pool import SEED
from seed_words import SIGN
from syllable_contact import entropy
from underlay_syllables import RETURN_SAMPLE, returning_pairs
from vc_units import boundary
from voynich_corpus import tokens

REDRAWS = 5


def section_lines(kind):
    lines = defaultdict(list)
    for t in tokens():
        if t.locus == "P" and (t.I + t.L).startswith(kind):
            lines[t.folio, t.line].append(t.word)
    out, total = [], 0
    for words in lines.values():
        if total >= RETURN_SAMPLE:
            break
        out.append(words)
        total += len(words)
    return out


def edge_table(lines):
    """how much likelier each first sign is after each last sign than overall"""
    pairs = Counter((SIGN.findall(a)[-1], SIGN.findall(b)[0]) for line in lines for a, b in zip(line, line[1:]))
    lasts, firsts, n = Counter(), Counter(), sum(pairs.values())
    for (a, b), c in pairs.items():
        lasts[a] += c
        firsts[b] += c
    return lambda a, b: (pairs[a, b] + 0.5) * n / ((lasts[a] + 0.5) * (firsts[b] + 0.5))


def edge_order(line, lift, rng):
    order, rest = [line[0]], line[1:]
    while rest:
        last = SIGN.findall(order[-1])[-1]
        pick = rng.choices(range(len(rest)), [lift(last, SIGN.findall(w)[0]) for w in rest])[0]
        order.append(rest.pop(pick))
    return order


def stirred(line, rng):
    return line[:1] + rng.sample(line[1:], len(line) - 1)


def measures(lines, rng):
    words = [w for line in lines for w in line]
    units = [SIGN.findall(w) for w in words]
    link = boundary(units, rng) / min(entropy([u[-1] for u in units]), entropy([u[0] for u in units]))
    return returning_pairs(words), link


def mean(texts, rng):
    values = [measures(t, rng) for t in texts]
    return [sum(v[i] for v in values) / len(values) for i in range(2)]


def main():
    rng = random.Random(SEED)
    print(f"{'section':14}{'words':>7}  returning pairs / link:  real    edge-only   stirred in line")
    for name, kind in SECTIONS.items():
        lines = section_lines(kind)
        lift = edge_table(lines)
        real = measures(lines, rng)
        edge = mean([[edge_order(line, lift, rng) for line in lines] for _ in range(REDRAWS)], rng)
        stir = mean([[stirred(line, rng) for line in lines] for _ in range(REDRAWS)], rng)
        cells = "   ".join(f"{r:5.1%} {k:4.1%}" for r, k in (real, edge, stir))
        print(f"{name:14}{sum(map(len, lines)):7}   {cells}")


if __name__ == "__main__":
    sys.exit(main())
