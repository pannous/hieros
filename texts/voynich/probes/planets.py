#!/usr/bin/env python3
"""The labels X + chedy (otochedy, dolchedy, darchedy): planets X + 星? (user's words.md: 土星 Saturn, 木星 Jupiter; 2026-12-22)
1  how likely is it that such labels stand in neighbouring pairs?
2  which X in 'X星' does each label sound like: all Chinese characters before 星 in the texts and the five elements, tolerant edit distance, six dialects
usage: PYTHONPATH=. python3 planets.py"""
import re
from collections import Counter

import numpy as np

from bath_fuzzy import classes
from bath_homophones import TEXTS
from dunhuang_labels import distance, label_classes
from entropy_languages import HAN, body
from homonyms import dialects
from voynich_corpus import tokens

STEMS = {"otochedy": "oto", "dolchedy": "dol", "darchedy": "dar"}
ELEMENTS = "土木火金水日月"
OLD_NAMES = {"歲星": "Jupiter", "熒惑": "Mars", "鎮星": "Saturn", "太白": "Venus", "辰星": "Mercury"}
SHUFFLES, MIN_STAR = 20000, 3


def pairs():
    labels, at = [], []
    for t in tokens():
        if t.locus != "P" and t.locus_type[0] == "L" and (not labels or labels[-1][:2] != (t.folio, t.line)):
            labels.append((t.folio, t.line, t.word))
    at = [i for i, (*_, w) in enumerate(labels) if w.endswith("chedy")]
    neighbours = lambda places: sum(b - a == 1 for a, b in zip(places, places[1:]))
    rng = np.random.default_rng(1)
    null = np.array([neighbours(np.sort(rng.choice(len(labels), len(at), replace=False))) for _ in range(SHUFFLES)])
    print(f"1  {len(labels)} labels, X+chedy: {[labels[i] for i in at]}; neighbouring pairs {neighbours(at)}, by chance {null.mean():.4f}, p {(null >= neighbours(at)).mean():.5f}")


def pair_control():
    """other groups of 3-6 labels sharing their last five letters: how often do they stand in two neighbouring pairs?"""
    labels, seen = [], set()
    for t in tokens():
        if t.locus != "P" and t.locus_type[0] == "L" and (t.folio, t.line) not in seen:
            seen.add((t.folio, t.line))
            labels.append(t.word)
    groups = {}
    for i, w in enumerate(labels):
        if len(w) > 5:
            groups.setdefault(w[-5:], []).append(i)
    chosen = {e: at for e, at in groups.items() if 3 <= len(at) <= 6}
    good = {e: [labels[i] for i in at] for e, at in chosen.items() if sum(b - a == 1 for a, b in zip(at, at[1:])) >= 2}
    one = sum(any(b - a == 1 for a, b in zip(at, at[1:])) for at in chosen.values())
    print(f"   control: {len(chosen)} endings with 3-6 labels; one neighbouring pair {one}, two pairs {good}")


def random_stems():
    """first syllables of all labels against the same characters before 星: how often is a planet element the best (or joint best) match in at least four dialects?"""
    text = ["".join(HAN.findall(body(f))) for f in TEXTS.values()]
    before = Counter(t[m.start() - 1] for t in text for m in re.finditer("星", t) if m.start())
    candidates = list(dict.fromkeys(ELEMENTS[:5] + "".join(c for c, n in before.most_common() if n >= MIN_STAR)))
    tables = {name: {c: classes(t[c]) for c in candidates if c in t} for name, t in dialects().items()}
    def winner(stem):
        reads = set(label_classes(stem, "ours")) | {re.sub("[lL]$", "k", r) for r in label_classes(stem, "ours")}
        wins = Counter()
        for table in tables.values():
            d = {c: min(distance(s, r) for r in reads) for c, s in table.items()}
            wins.update(c for c in ELEMENTS[:5] if c in d and d[c] <= min(d.values()) + 1e-9)
        return [c for c, n in wins.items() if n >= 4]
    stems = Counter(m[0] for t in tokens() if t.locus_type[0] == "L" and (m := re.match("[oy]?(?:t|k|p|f|d|s|l|r)?(?:ee|eo|[aoe])(?:l|r|iin|in)?", t.word)) and len(m[0]) > 1)
    result = {s: winner(s) for s in stems}
    hit = {s: w for s, w in result.items() if w}
    print(f"3  {len(stems)} different first syllables of labels: planet element best in 4+ dialects for {len(hit)} ({sum(stems[s] for s in hit) / stems.total():.0%} of labels): " + " ".join(f"{s}={''.join(w)}({stems[s]})" for s, w in sorted(hit.items(), key=lambda x: -stems[x[0]])))


def sounds():
    text = [''.join(HAN.findall(body(f))) for f in TEXTS.values()]
    before = Counter(t[m.start() - 1] for t in text for m in re.finditer("星", t) if m.start())
    candidates = list(dict.fromkeys(ELEMENTS + "".join(c for c, n in before.most_common() if n >= MIN_STAR)))
    print(f"2  {len(candidates)} characters stand before 星; distance of the stem (0 = same), rank among them")
    for name, table in dialects().items():
        for word, stem in STEMS.items():
            reads = set(label_classes(stem, "ours")) | {re.sub("[lL]$", "k", r) for r in label_classes(stem, "ours")}
            row = sorted((min(distance(classes(table[c]), r) for r in reads), c) for c in candidates if c in table)
            ranks = {c: sum(d < own for d, _ in row) + 1 for own, c in row}
            print(f"   {name:22} {word}: elements " + " ".join(f"{c} {ranks[c]}" for c in ELEMENTS if c in ranks) + f"  of {len(row)};  best " + " ".join(f"{c}{d:.1f}" for d, c in row[:7]))


if __name__ == "__main__":
    pairs()
    pair_control()
    sounds()
    random_stems()
