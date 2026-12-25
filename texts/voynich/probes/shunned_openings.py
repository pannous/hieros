#!/usr/bin/env python3
"""Which openings does each ending shun once loose spaces are left out? Inside lines, drawing gaps left out.
Cells whose two signs are written joined in 20 %+ of their meetings (probes/loose_spaces.py) are marked *, since their
spaced count is lowered by the joined form. If -r, -s, -d shun the same openings, they are one class of signs."""
import re
import sys
from collections import Counter, defaultdict

from voynich_corpus import tokens

ENDINGS = ["y", "n", "l", "r", "s", "d", "o", "m"]
OPENINGS = ["qo", "o", "y", "a", "ch", "sh", "cth", "k", "t", "p", "f", "d", "s", "l", "r", "e"]
OPEN = re.compile("|".join(sorted(OPENINGS, key=len, reverse=True)))
LOOSE = 0.2


def last(word):
    return word[-1]


def first(word):
    m = OPEN.match(word)
    return m.group() if m else None


def main():
    lines = defaultdict(list)
    for t in tokens():
        if t.locus == "P":
            lines[t.folio, t.line].append(t)
    pairs, joined = Counter(), Counter()
    for toks in lines.values():
        for a, b in zip(toks, toks[1:]):
            if not b.after_gap and (f := first(b.word)):
                pairs[last(a.word), f] += 1
        for t in toks:
            for i in range(1, len(t.word)):
                if (f := first(t.word[i:])):
                    joined[t.word[i - 1], f] += 1
    n = sum(pairs.values())
    lefts, rights = Counter(), Counter()
    for (a, b), c in pairs.items():
        lefts[a] += c
        rights[b] += c
    print("observed/expected of opening after ending, * = loose (often joined)")
    print(f"{'':4}" + "".join(f"{o:>6}" for o in OPENINGS))
    for e in ENDINGS:
        cells = []
        for o in OPENINGS:
            c, exp = pairs[e, o], lefts[e] * rights[o] / n
            loose = joined[e, o] / max(joined[e, o] + c, 1) >= LOOSE
            cells.append(f"{c / exp:5.2f}{'*' if loose else ' '}" if exp >= 5 else "    - ")
        print(f"-{e:3}" + "".join(cells))


if __name__ == "__main__":
    sys.exit(main())
