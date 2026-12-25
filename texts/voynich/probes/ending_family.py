#!/usr/bin/env python3
"""Spelling habit or message? k/t words (prefix qo-/o-/y- allowed) whose slot after the gallows is e-run, a or o:
ending family a (aiin ain ar al am), e (edy eedy ey eey …), o (or ol ody oy …). Information the family shares with
section, hand, page and the previous k/t word in the line, as a share of the family's own entropy; chance = families
dealt again among all words (for section, hand), or within the same section+hand (for page and neighbour)."""
import math
import random
import re
import sys
from collections import Counter, defaultdict

from voynich_corpus import tokens

WORD = re.compile(r"^(?:qo|o|y)?[kt](e+|a|o)")
DRAWS = 100


def family(word):
    m = WORD.match(word)
    return {"a": "a", "o": "o"}.get(m.group(1), "e") if m else None


def information(pairs):
    joint, left, right, n = Counter(pairs), Counter(a for a, _ in pairs), Counter(b for _, b in pairs), len(pairs)
    return sum(c / n * math.log2(c * n / (left[a] * right[b])) for (a, b), c in joint.items())


def entropy(items):
    c, n = Counter(items), len(items)
    return -sum(v / n * math.log2(v / n) for v in c.values())


def dealt(rows, rng, within):
    groups = defaultdict(list)
    for i, r in enumerate(rows):
        groups[within(r)].append(i)
    fams = [r["family"] for r in rows]
    out = fams[:]
    for idx in groups.values():
        shuffled = [fams[i] for i in idx]
        rng.shuffle(shuffled)
        for i, f in zip(idx, shuffled):
            out[i] = f
    return out


def main():
    rng = random.Random(1)
    rows, previous = [], {}
    for t in tokens():
        if t.locus != "P" or not (f := family(t.word)):
            continue
        key = (t.folio, t.line)
        rows.append({"family": f, "section": t.I + t.L, "hand": t.H, "page": t.folio, "group": (t.I + t.L, t.H),
                     "neighbour": previous.get(key, "none")})
        previous[key] = f
    fams = [r["family"] for r in rows]
    h = entropy(fams)
    print(f"{len(rows)} k/t words: " + " ".join(f"{k} {v / len(rows):.0%}" for k, v in Counter(fams).most_common()) + f", entropy {h:.3f} bits")
    for cause, within in (("section", lambda r: 0), ("hand", lambda r: 0), ("page", lambda r: r["group"]), ("neighbour", lambda r: r["group"])):
        chosen = [(r, i) for i, r in enumerate(rows) if cause != "neighbour" or r["neighbour"] != "none"]
        values = [r[cause] for r, _ in chosen]
        real = information(list(zip(values, [r["family"] for r, _ in chosen])))
        base = []
        for _ in range(DRAWS):
            shuffled = dealt(rows, rng, within)
            if cause == "neighbour":  # rebuild neighbours from the dealt families
                prev, nb = {}, []
                for r, f in zip(rows, shuffled):
                    nb.append(prev.get(id(r), None))
                base.append(information(list(zip(values, [shuffled[i] for _, i in chosen]))))
            else:
                base.append(information(list(zip(values, [shuffled[i] for _, i in chosen]))))
        base.sort()
        print(f"  {cause:10} {real / h:6.1%} of the family's entropy; dealt {base[DRAWS // 20] / h:.1%}-{base[-DRAWS // 20] / h:.1%}  ({len(chosen)} words)")
    table = defaultdict(Counter)
    for r in rows:
        table[r["section"]][r["family"]] += 1
    print("  by section a/e/o: " + "  ".join(f"{s} " + "/".join(f"{c[k] / sum(c.values()):.0%}" for k in "aeo")
                                          for s, c in sorted(table.items(), key=lambda x: -sum(x[1].values()))[:6]))


if __name__ == "__main__":
    sys.exit(main())
