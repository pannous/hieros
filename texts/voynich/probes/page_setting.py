#!/usr/bin/env python3
"""Is there a setting for the whole page that turns -eey/-eedy into -aiin/-ain for every stem alike? (night shift 2026-12-26)
Seen by eye in subject_or_habit.py: star pages lean one way, qok-, ok- and lk- together. A cipher whose ending is chosen by a page key would make
the two endings exclude each other on a page; a habit or a run of similar words makes them only lean, and more so for near lines.
Counted: words with a gallows stem (qok- ok- k- lk- qot- ot- t- …) and one of the two endings, Currier B, within one section and hand.
Lean = for two such words with DIFFERENT stems: how much more often both take the same ending than chance in the group (percent points; chance
keeps each stem's own share). By distance in lines, in the same page, on the other side of the leaf, on other pages.
Planted: every page has a key that decides 100, 60 or 30 % of its words.
usage: PYTHONPATH=. python3 page_setting.py > page_setting.out"""
import re
from collections import Counter, defaultdict
from itertools import combinations

import numpy as np

from spell_key_without_x import LINES
from subject_or_habit import PAGE, group, leaf

SEED, DEALS, PLANTED, MIN_WORDS = 1, 200, (1, .6, .3), 12
WORD = re.compile(r"(?P<stem>.*[ktpf]h?)(?P<ending>a?iiin|aiin|ain|e?e?e?ed?y)$")
NEAR = ((0, "same line"), (1, "next line"), (3, "2-3 lines"), (8, "4-8 lines"), (999, "9+ lines"))


def collected():
    rows, line_no = [], Counter()
    for place, line in LINES.items():
        page = place[0]
        line_no[page] += 1
        for w in line:
            m = WORD.match(w)
            if m and page in PAGE and PAGE[page].L == "B":
                rows.append((group(page), page, line_no[page], m["stem"], int("i" in m["ending"]), w))
    return rows


def distance(a, b):
    if a[1] == b[1]:
        return next(name for limit, name in NEAR if abs(a[2] - b[2]) <= limit)
    return "other side of the leaf" if leaf(a[1]) == leaf(b[1]) else "other pages"


class Pairs:
    def __init__(self, rows):
        groups = defaultdict(list)
        for i, r in enumerate(rows):
            groups[r[0]].append(i)
        found = defaultdict(list)
        for members in groups.values():
            for i, j in combinations(members, 2):
                if rows[i][3] != rows[j][3]:
                    found[distance(rows[i], rows[j])].append((i, j))
        self.found = {k: np.array(v).T for k, v in found.items()}
        cells = defaultdict(list)
        for i, r in enumerate(rows):
            cells[r[0], r[3]].append(i)
        self.cells = [np.array(c) for c in cells.values()]

    def expected(self, y):
        share = np.empty(len(y))
        for c in self.cells:
            share[c] = y[c].mean()
        return share

    def lean(self, y):
        rest = y - self.expected(y)
        return {k: 200 * float((rest[i] * rest[j]).mean()) for k, (i, j) in self.found.items()}

    def dealt(self, y, rng):
        new = y.copy()
        for c in self.cells:
            new[c] = y[rng.permutation(c)]
        return new


def planted(rows, y, share, pairs, rng):
    """a page key sets the ending of a share of the words; how many pages are set to -aiin follows the group's own share"""
    keys = {p: rng.random() < y[[r[1] == p for r in rows]].mean() * .5 + y.mean() * .5 for p in {r[1] for r in rows}}
    base = pairs.dealt(y, rng)
    use = rng.random(len(y)) < share
    return np.where(use, [float(keys[r[1]]) for r in rows], base)


def main():
    rng = np.random.default_rng(SEED)
    rows = collected()
    y = np.array([float(r[4]) for r in rows])
    pairs = Pairs(rows)
    names = [n for _, n in NEAR] + ["other side of the leaf", "other pages"]
    own, chance = pairs.lean(y), [pairs.lean(pairs.dealt(y, rng)) for _ in range(DEALS)]
    print(f"{len(rows)} words, {y.mean():.0%} with -aiin/-ain\n\nlean in points (z)")
    print("  text       " + "  ".join(f"{n} {own[n]:.1f} ({(own[n] - np.mean([c[n] for c in chance])) / np.std([c[n] for c in chance]):.1f})" for n in names))
    for share in PLANTED:
        fake = pairs.lean(planted(rows, y, share, pairs, rng))
        print(f"  key {share:4.0%}   " + "  ".join(f"{n} {fake[n]:.1f}" for n in names))
    pages = defaultdict(lambda: defaultdict(Counter))
    for g, page, _, stem, a, _ in rows:
        front = "qo" if stem.startswith("qo") else "o" if stem.startswith("o") else "l" if stem.startswith("l") else "other"
        pages[g][page][front, a] += 1
    for g, found in pages.items():
        big = {p: c for p, c in found.items() if c.total() >= MIN_WORDS}
        if len(big) < 5:
            continue
        print(f"\n## section {g[0]} hand {g[1]}: -aiin/-ain against -(e)ey/-(e)edy, by stem")
        for p, c in sorted(big.items(), key=lambda x: sum(n for (_, a), n in x[1].items() if a) / x[1].total()):
            print(f"  {p:7} {sum(n for (_, a), n in c.items() if a) / c.total():4.0%}   " + "   ".join(f"{f}- {c[f, 1]:2}:{c[f, 0]:<2}" for f in ("qo", "o", "l", "other")))


if __name__ == "__main__":
    main()
