#!/usr/bin/env python3
"""Which ending -> opening pairs carry the link? Word pairs inside a line, drawing gaps left out (Token.after_gap).
Per section: the cells with the largest share of the information between last and first sign, as observed/expected.
A sound rule (sandhi) should treat similar sounds alike (n with m, r with l); one rule applied more or less strictly
would show the same cells in A and B."""
import math
import sys
from collections import Counter, defaultdict

from seed_words import SIGN
from voynich_corpus import tokens

SECTIONS = {"herbal A": "HA", "herbal B": "HB", "baths": "BB", "stars": "SB"}
SHOWN = 12
MIN_CELL = 15  # observed pairs for a cell to be listed
OPENINGS = {"q": "qo"}  # q always stands in qo


def cells(pairs):
    joint, lasts, firsts, n = Counter(pairs), Counter(a for a, _ in pairs), Counter(b for _, b in pairs), len(pairs)
    return {cell: (c, c * n / (lasts[cell[0]] * firsts[cell[1]]), c / n * math.log2(c * n / (lasts[cell[0]] * firsts[cell[1]])))
            for cell, c in joint.items()}, sum(c / n * math.log2(c * n / (lasts[a] * firsts[b])) for (a, b), c in joint.items())


def main():
    lines = defaultdict(list)
    for t in tokens():
        if t.locus == "P":
            lines[t.folio, t.line].append(t)
    tables = {}
    for name, kind in SECTIONS.items():
        pairs = [(SIGN.findall(a.word)[-1], OPENINGS.get(f := SIGN.findall(b.word)[0], f))
                 for toks in lines.values() if (toks[0].I + toks[0].L).startswith(kind)
                 for a, b in zip(toks, toks[1:]) if not b.after_gap]
        tables[name], total = cells(pairs)
        top = sorted(((bits, cell, c, lift) for cell, (c, lift, bits) in tables[name].items() if c >= MIN_CELL), reverse=True)
        print(f"{name}: {len(pairs)} pairs, {total:.3f} bits (raw, not corrected for chance)")
        print("  most informative cells (ending.opening obs/exp, share of bits): "
              + "  ".join(f"{a}.{b} {lift:.1f}x {bits / total:.0%}" for bits, (a, b), c, lift in top[:SHOWN]))
    print("\nobserved/expected of chosen cells by section:")
    chosen = [("y", "qo"), ("y", "ch"), ("y", "sh"), ("n", "ch"), ("n", "sh"), ("m", "ch"), ("n", "o"), ("m", "o"), ("r", "o"),
              ("l", "o"), ("r", "a"), ("l", "a"), ("s", "a"), ("o", "l"), ("y", "o"), ("l", "ch"), ("r", "ch"), ("l", "qo"), ("r", "qo"),
              ("n", "qo"), ("y", "d"), ("n", "d"), ("y", "k"), ("y", "t"), ("n", "k"), ("l", "k")]
    print(f"  {'cell':8}" + "".join(f"{name:>10}" for name in SECTIONS))
    for a, b in chosen:
        print(f"  {a + '.' + b:8}" + "".join(f"{tables[name].get((a, b), (0, 0, 0))[1]:10.2f}" for name in SECTIONS))


if __name__ == "__main__":
    sys.exit(main())
