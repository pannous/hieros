#!/usr/bin/env python3
"""Endings follow the page (joint_only.py): because of its subject, or by a habit of the scribe? (night shift 2026-12-26)
A subject belongs to one page: its upper and lower half agree, the back of the leaf need not. A habit of the day or a slow drift does not
stop at the edge of the page: front and back of a leaf, written one after the other, agree as well.
Today's page order is not the order of writing, so only sure pairs are used: halves of a page, front and back of a leaf, the two leaves of a
sheet; against them all other pages of the same section, hand and Currier language.
Agreement = for every pair of words with the same rest, one from each side: how much more often the part in question is the same than in the
whole group. Chance = the part exchanged among words with the same rest inside the group.
Then the words behind it, to look at.
usage: PYTHONPATH=. python3 subject_or_habit.py > subject_or_habit.out"""
import re
from collections import Counter, defaultdict

import numpy as np

from free_spellings import eva
from joint_only import voynich_parts
from spell_key_without_x import LINES
from voynich_corpus import tokens

SEED, DEALS, SHOWN, SHOWN_PAGES = 1, 200, 10, 7
PAGE = {t.folio: t for t in tokens()}
PAIRS = ("halves of one page", "front and back of a leaf", "two leaves of a sheet", "other pages of the group")


def leaf(folio):
    return re.match(r"f\d+", folio)[0]


def group(folio):
    t = PAGE[folio]
    return t.I, t.H, t.L


def kinship(a, b):
    if a == b:
        return 0
    if leaf(a) == leaf(b):
        return 1
    return 2 if (PAGE[a].Q, PAGE[a].B) == (PAGE[b].Q, PAGE[b].B) else 3


def halves():
    """(page, half) → words cut in parts"""
    lines = defaultdict(list)
    for place, line in LINES.items():
        lines[place[0]].append([voynich_parts(w) for w in line])
    return {(page, h): [u for line in rows for u in line] for page, all_lines in lines.items() if len(all_lines) > 1
            for h, rows in enumerate((all_lines[:len(all_lines) // 2], all_lines[len(all_lines) // 2:]))}


class Agreement:
    def __init__(self, sides, part, within):
        """one table for every (group, rest): sides × kinds of the part"""
        self.cells, spots = [], defaultdict(list)
        for (page, half), words in sides.items():
            if within(page):
                for u in words:
                    spots[group(page), tuple(v for k, v in u.items() if k != part)].append(((page, half), u[part]))
        for (_, rest), found in spots.items():
            where = list(dict.fromkeys(s for s, _ in found))
            if len(where) > 1 and len({x for _, x in found}) > 1:
                kinds = list(dict.fromkeys(x for _, x in found))
                kin = np.array([[kinship(a[0], b[0]) if a != b else -1 for b in where] for a in where])
                self.cells.append((rest, where, kinds, np.array([where.index(s) for s, _ in found]), np.array([kinds.index(x) for _, x in found]), kin))

    def measured(self, rng=None):
        """for each kind of pair: agreement above that of the group"""
        same, pairs = np.zeros(4), np.zeros(4)
        for _, where, kinds, side, kind, kin in self.cells:
            table = np.zeros((len(where), len(kinds)))
            np.add.at(table, (side, rng.permutation(kind) if rng is not None else kind), 1)
            total, n = table.sum(0), table.sum()
            usual = ((total * (total - 1)).sum()) / (n * (n - 1))
            agree, size = table @ table.T, np.outer(table.sum(1), table.sum(1))
            for k in range(4):
                same[k] += (agree - usual * size)[kin == k].sum() / n  # / n: common words do not drown the rest
                pairs[k] += size[kin == k].sum() / n
        return same / np.maximum(pairs, 1e-9)


def main():
    sides = halves()
    for name, within in {"Currier A": lambda p: PAGE[p].L == "A", "Currier B": lambda p: PAGE[p].L == "B", "Herbal A": lambda p: PAGE[p].L == "A" and PAGE[p].I == "H", "Stars B": lambda p: PAGE[p].L == "B" and PAGE[p].I == "S", "Bath B": lambda p: PAGE[p].L == "B" and PAGE[p].I == "B"}.items():
        print(f"\n## {name}: agreement above the group's own, in percent (z)\n{'':22}" + "".join(f"{p:>27}" for p in PAIRS))
        for part in ("front mark", "first sign of body", "rest of body", "ending"):
            table, rng = Agreement(sides, part, within), np.random.default_rng(SEED)
            real, chance = table.measured(), np.array([table.measured(rng) for _ in range(DEALS)])
            print(f"{part:22}" + "".join(f"{100 * r:18.2f} ({r / s:5.1f})" for r, s in zip(real, chance.std(0))))
    print("\n## Endings that change from page to page, the halves of each page side by side")
    seen = defaultdict(lambda: defaultdict(Counter))
    for (page, half), words in sides.items():
        for u in words:
            seen[group(page), u["front mark"] + u["first sign of body"] + u["rest of body"]][page, half][u["ending"]] += 1
    scored = []
    for (where, stem), by_half in seen.items():
        total = sum(by_half.values(), Counter())
        both = [p for p, h in by_half if h == 0 and (p, 1) in by_half]
        usual = sum(n * (n - 1) for n in total.values()) / max(total.total() * (total.total() - 1), 1)
        gain = sum(sum(n * by_half[p, 1][x] for x, n in by_half[p, 0].items()) - usual * by_half[p, 0].total() * by_half[p, 1].total() for p in both)
        scored.append((gain / total.total() ** .5, where, stem, total, by_half, both))
    for _, where, stem, total, by_half, both in sorted(scored, key=lambda s: -s[0])[:SHOWN]:
        def show(c):
            return " ".join(f"-{eva(x)}{n}" for x, n in c.most_common(4))
        print(f"  {eva(stem) or '(none)'} {'/'.join(where)}: all {show(total)}")
        for p in sorted(both, key=lambda p: -by_half[p, 0].total() * by_half[p, 1].total())[:SHOWN_PAGES]:
            print(f"      {p:7} above {show(by_half[p, 0]):28} below {show(by_half[p, 1])}")


if __name__ == "__main__":
    main()
