#!/usr/bin/env python3
"""What picks the sign y, d or s put before ch/sh words at line start (partner, probes/pause_prefix.py)?
Lines that are not paragraph first lines and open with [yds](ch|sh). For each candidate cause: the mark shares
per value and the information it gives about the mark, against the same with the marks dealt again (CHANCE draws).
The next word's opening again with the marks dealt only inside equal endings, hands or both (HELD).
Then the order of the marks down a page: do consecutive marks repeat or step as often as chance?"""
import math
import random
import re
import sys
from collections import Counter, defaultdict

from repeat_pool import SEED
from voynich_corpus import tokens

MARKED = re.compile(r"^([yds])(c?[sc]h)")
CHANCE = 200
HELD = [("ending",), ("hand",), ("ending", "hand"), ("ending", "section")]  # held fixed for the next word's opening
MIN_VALUE = 15  # value shown in the share table only with this many marks


def information(pairs):
    joint, left, right, n = Counter(pairs), Counter(a for a, _ in pairs), Counter(b for _, b in pairs), len(pairs)
    return sum(c / n * math.log2(c * n / (left[a] * right[b])) for (a, b), c in joint.items())


def same(seqs):
    return sum(a == b for s in seqs for a, b in zip(s, s[1:])) / max(sum(len(s) - 1 for s in seqs), 1)


def dealt_within(rows, held, rng):
    """The marks dealt again, each staying among the rows that agree on the held properties."""
    groups = defaultdict(list)
    for i, r in enumerate(rows):
        groups[tuple(r[h] for h in held)].append(i)
    marks = [None] * len(rows)
    for places in groups.values():
        for i, j in zip(places, rng.sample(places, len(places))):
            marks[i] = rows[j]["mark"]
    return marks


def main():
    rng = random.Random(SEED)
    lines = defaultdict(list)
    for t in tokens():
        if t.locus == "P":
            lines[t.folio, t.line].append(t)
    rows, place = [], 0
    for (folio, number), toks in lines.items():
        place = 1 if toks[0].para_start else place + 1
        first = toks[0]
        if (m := MARKED.match(first.word)) and not first.para_start:
            rest = first.word[1:]
            rows.append({"mark": m.group(1), "folio": folio, "line": number,
                         "bench": m.group(2), "ending": rest[-2:] if rest.endswith(("dy", "in")) else rest[-1],
                         "hand": first.H, "section": first.I + first.L, "line in paragraph": min(place, 6),
                         "next word opening": re.match(r"qo|ch|sh|c[ktpf]h|.", toks[1].word).group() if len(toks) > 1 else "-"})
    marks = [r["mark"] for r in rows]
    print(f"{len(rows)} marked line starts: " + " ".join(f"{k} {v}" for k, v in Counter(marks).most_common()))
    for cause in ("bench", "ending", "hand", "section", "line in paragraph", "next word opening"):
        values = [r[cause] for r in rows]
        real = information(list(zip(values, marks)))
        chance = sorted(information(list(zip(values, rng.sample(marks, len(marks))))) for _ in range(CHANCE))
        table = defaultdict(Counter)
        for v, m in zip(values, marks):
            table[v][m] += 1
        shown = "  ".join(f"{v}: " + "/".join(f"{c[k] / sum(c.values()):.0%}" for k in "yds")
                          for v, c in sorted(table.items(), key=lambda x: -sum(x[1].values())) if sum(c.values()) >= MIN_VALUE)
        print(f"  {cause:18} {real:.3f} bits (chance 90 %: {chance[CHANCE // 20]:.3f}-{chance[-CHANCE // 20]:.3f})  y/d/s: {shown}")
    following = [r["next word opening"] for r in rows]
    real = information(list(zip(following, marks)))
    for held in HELD:
        chance = sorted(information(list(zip(following, dealt_within(rows, held, rng)))) for _ in range(CHANCE))
        print(f"  next word opening, {' and '.join(held)} held: {real:.3f} bits (chance 90 %: "
              f"{chance[CHANCE // 20]:.3f}-{chance[-CHANCE // 20]:.3f}); as high by chance in {sum(c >= real for c in chance) / CHANCE:.1%}")
    pages = defaultdict(list)
    for r in rows:
        pages[r["folio"]].append(r["mark"])
    seqs = [s for s in pages.values() if len(s) > 1]
    chance = sorted(same([rng.sample(s, len(s)) for s in seqs]) for _ in range(CHANCE))
    steps = Counter(a + b for s in seqs for a, b in zip(s, s[1:]))
    print(f"down a page: next mark equal {same(seqs):.0%} (marks shuffled in page, 90 %: {chance[CHANCE // 20]:.0%}-{chance[-CHANCE // 20]:.0%}); "
          f"steps " + " ".join(f"{k} {v}" for k, v in steps.most_common()))


if __name__ == "__main__":
    sys.exit(main())
