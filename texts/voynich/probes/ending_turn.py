#!/usr/bin/env python3
"""Is -aiin a turned -y? (user's choice 2026-12-27, night shift) After i the last ring sign is n where other words end in y, and n, y are neighbours
on the f57v ring (14, 15). The a family closes with n, r, l, m, the e family with y, d (+y), o. One Isidore step back turns y into n and d into l
(r and m would come from the unused places 5 and 9). If the two families are one ending, shifted or not, a body that takes -aiin should take -(e)y
as its other form, and a body that takes -al should take -(e)dy, more than chance. Counted over bodies (word without its ending family): words of
the a closing X and the e closing Y on the same body, against what the shares of X and Y on those bodies let expect.
usage: PYTHONPATH=. python3 ending_turn.py > ending_turn.out"""
import re
from collections import Counter, defaultdict

from letter_per_word import LANGUAGE
from spell_key_without_x import LINES

A_FAMILY = re.compile(r"^(.+?)a(i*)([nrlm])$")
E_FAMILY = re.compile(r"^(.+?)(e*)(dy|y|o)$")
CLOSE = {"dy": "d", "y": "y", "o": "o"}
RING_PLACE = {"o": 1, "l": 2, "d": 3, "r": 4, "k": 7, "m": 8, "p": 9, "t": 11, "s": 12, "n": 14, "y": 15, "c": 16, "q": 17}
EXAMPLES = 6


def family(word):
    if m := A_FAMILY.match(word):
        return m[1], "a" + m[3]
    if m := E_FAMILY.match(word):
        return m[1], "e" + CLOSE[m[3]]
    return None, None


def table(words):
    bodies = defaultdict(Counter)
    for w in words:
        body, close = family(w)
        if body:
            bodies[body][close] += 1
    both = {b: c for b, c in bodies.items() if any(k[0] == "a" for k in c) and any(k[0] == "e" for k in c)}
    a_total, e_total, pair = Counter(), Counter(), Counter()
    for c in both.values():
        a, e = {k: n for k, n in c.items() if k[0] == "a"}, {k: n for k, n in c.items() if k[0] == "e"}
        for x, n in a.items():
            a_total[x] += n
            for y, m in e.items():
                pair[x, y] += n * m / sum(e.values())
        for y, m in e.items():
            e_total[y] += m
    expected = {(x, y): a_total[x] * e_total[y] / e_total.total() for x in a_total for y in e_total}
    return both, pair, expected, a_total, e_total


for hand in "AB":
    words = [w for (folio, _), line in LINES.items() if LANGUAGE.get(folio) == hand for w in line]
    both, pair, expected, a_total, e_total = table(words)
    print(f"\n## {hand}: {len(both)} bodies with both families; a word of the a closing, shared out over the e closings of its body: found / expected (ratio)")
    print("        " + "".join(f"{y:>22}" for y in sorted(e_total)))
    for x in sorted(a_total, key=lambda k: RING_PLACE[k[1]]):
        print(f"  {x:4} " + "".join(f"{pair[x, y]:9.0f} /{expected[x, y]:6.0f} ({pair[x, y] / expected[x, y]:4.2f})" for y in sorted(e_total)))
    print("  ring step from the a closing to the e closing: " + ", ".join(f"{x}→{y}: {RING_PLACE[y[1]] - RING_PLACE[x[1]]:+d}" for x in sorted(a_total) for y in sorted(e_total)))
    print("  most common bodies: " + "; ".join(f"{b}: " + " ".join(f"{k}{n}" for k, n in c.most_common()) for b, c in sorted(both.items(), key=lambda bc: -bc[1].total())[:EXAMPLES]))
