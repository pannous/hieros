#!/usr/bin/env python3
"""Does the ending-to-opening link cross a drawing gap? Word pairs inside a line, split into pairs across a drawing
(Token.after_gap) and across a plain space, from the same sections. Link = information between last and first sign
minus the same after shuffling the pairs, at equal pair counts (DRAWS random samples of plain pairs), and the plain
rule: share of qo- after -y, of o- after -n/-r."""
import random
import re
import sys
from collections import defaultdict

from repeat_pool import SEED
from seed_words import SIGN
from vc_units import information
from voynich_corpus import tokens

DRAWS = 50
SECTIONS = ("HA", "HB", "BB", "")  # "" = all


def link(pairs, rng):
    firsts = [b for _, b in pairs]
    rng.shuffle(firsts)
    return information(pairs) - information([(a, b) for (a, _), b in zip(pairs, firsts)])


def rule(words):
    after_y = [b for a, b in words if a.endswith("y")]
    after_nr = [b for a, b in words if re.search("[nr]$", a)]
    share = lambda group, pattern: sum(bool(re.match(pattern, b)) for b in group) / max(len(group), 1)
    return f"qo- after -y {share(after_y, 'qo'):4.0%}  o- after -n/-r {share(after_nr, 'o'):4.0%}"


def main():
    rng = random.Random(SEED)
    lines = defaultdict(list)
    for t in tokens():
        if t.locus == "P":
            lines[t.folio, t.line].append(t)
    for section in SECTIONS:
        gap, plain = [], []
        for toks in lines.values():
            if not (toks[0].I + toks[0].L).startswith(section):
                continue
            for a, b in zip(toks, toks[1:]):
                (gap if b.after_gap else plain).append((a.word, b.word))
        edges = lambda pairs: [(SIGN.findall(a)[-1], SIGN.findall(b)[0]) for a, b in pairs]
        plain_links = [link(edges(rng.sample(plain, len(gap))), rng) for _ in range(DRAWS)]
        print(f"{section or 'all':4} {len(gap):4} pairs across a drawing: link {link(edges(gap), rng):.3f} bits, {rule(gap)}")
        print(f"{'':4} plain spaces, same count: link {sum(plain_links) / DRAWS:.3f} "
              f"(range {min(plain_links):.3f}-{max(plain_links):.3f}), {rule(plain)}")


if __name__ == "__main__":
    sys.exit(main())
