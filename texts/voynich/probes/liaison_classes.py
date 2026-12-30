#!/usr/bin/env python3
"""Do the endings of the Voynich act like the three kinds of Fuzhou Min endings (user's choice, 2026-12-29: "Fit the sound classes")?
In spoken Fuzhou an ending is of one of three kinds: a stop (or a pause) keeps the next first sound, a vowel changes it by one table,
a nasal by another (theories/fuzhou_first_sounds.md). So one stock of plain first sounds must lie behind the first signs after every
ending: after KEEP as it is, after the two CHANGE kinds with each plain sign turned into one fixed sign, in a share of the joints
(the rest of the joints are phrase breaks and keep the plain sign).
Learnt on the odd leaves: the kind of each ending, the two tables, the share. Judged on the even leaves: bits per joint saved against first
signs that ignore the ending, as a share of what a free table (one row per ending) saves.
Luck: the same rows with the first signs renamed separately for every ending: joints as strong, but no common stock behind them.
Check: Fuzhou readings of 西遊記 with the sound changes, as many joints, endings and first sounds treated the same way.
Joints whose two words also stand joined as one word (split words such as s aiin) are left out.
"with pauses": the first word of each line counts as standing after a KEEP ending.
"marks taken off" (user's choice, 2026-12-30): the same with d, s, t, y taken off the first word of a line, where the word with the mark is
rarer inside the lines than the word without it (dshedy → shedy, saiin → aiin, but daiin stays).
usage: PYTHONPATH=. python3 liaison_classes.py [marks] > liaison_classes.out | liaison_classes_marks.out"""
import random
import sys
from collections import Counter

import numpy as np

from chinese_varieties import readings
from entropy_languages import CHINESE, han
from far_phrases import hands
from free_spellings import eva, one_sign
from homonyms import glyphs
from word_edges import CHINESE_BOOK, FUZHOU, cut, liaison, one_letter_initial

SEED, RESTARTS, LUCK = 1, 6, 20
LEAST_ENDING, LEAST_FIRST = 0.01, 0.005  # rarer endings are left out, rarer first signs pooled
PHRASES = (1, 2, 3)
SHARES = np.linspace(0.1, 1, 10)
KEEP, ONE, TWO = 0, 1, 2
LINE_MARKS = "dsty"
PAUSE, OTHER = "pause", "rest"
SMOOTH = 0.5


def is_even(folio):
    return int("".join(c for c in folio if c.isdigit())[:3] or 0) % 2 == 0


def voynich_joints(lines):
    """(on an even leaf, ending or PAUSE, next first sign)"""
    joined = {w for line in lines.values() for w in line}
    out = []
    for (folio, _), line in lines.items():
        if line and line[0]:
            out.append((is_even(folio), PAUSE, one_sign(line[0])[0]))
        out += [(is_even(folio), one_sign(a)[-1], one_sign(b)[0]) for a, b in zip(line, line[1:]) if a and b and a + b not in joined]
    return out


def without_marks(lines):
    """the lines with a line-start mark taken off the first word"""
    inside = Counter(w for line in lines.values() for w in line[1:])

    def bare(w):
        return w[1:] if eva(w[:1]) in LINE_MARKS and inside[w[1:]] > inside[w] else w

    changed = {place: [bare(line[0]), *line[1:]] if line and line[0] else line for place, line in lines.items()}
    print(f"\nmarks taken off {sum(lines[p] != changed[p] for p in lines)} of {len(lines)} lines")
    return changed


def fuzhou_joints(size, rng):
    known = readings(FUZHOU)
    lines = cut([one_letter_initial(known[c]) for c in han(CHINESE[CHINESE_BOOK]) if c in known])
    out = []
    for k, line in enumerate(liaison(lines, PHRASES, rng)):
        out.append((k % 2 == 0, PAUSE, line[0][0]))
        out += [(k % 2 == 0, a[-1], b[0]) for a, b in zip(line, line[1:])]
        if len(out) >= size:
            return out


class Tables:
    def __init__(self, joints, pauses):
        inside = [j for j in joints if j[1] != PAUSE]
        endings, firsts = Counter(e for _, e, _ in inside), Counter(f for *_, f in inside)
        self.endings = [e for e, c in endings.most_common() if c >= LEAST_ENDING * len(inside)] + ([PAUSE] if pauses else [])
        self.firsts = [f for f, c in firsts.most_common() if c >= LEAST_FIRST * len(inside)] + [OTHER]
        self.odd, self.even = (self.count(joints, even) for even in (False, True))

    def count(self, joints, even):
        table = np.zeros((len(self.endings), len(self.firsts)))
        for on_even, ending, first in joints:
            if on_even == even and ending in self.endings:
                table[self.endings.index(ending), self.firsts.index(first if first in self.firsts else OTHER)] += 1
        return table

    def renamed(self, rng):
        """the same rows, first signs renamed separately for every ending (the same names on odd and even leaves)"""
        new = object.__new__(Tables)
        new.endings, new.firsts = self.endings, self.firsts
        orders = [rng.sample(range(len(self.firsts)), len(self.firsts)) for _ in self.endings]
        new.odd, new.even = (np.array([row[order] for row, order in zip(table, orders)]) for table in (self.odd, self.even))
        return new


def smooth(counts):
    return (counts + SMOOTH) / (counts + SMOOTH).sum(-1, keepdims=True)


def fit_change(counts, stock):
    """best table plain sign → written sign and share of changed joints for one kind of ending: (log-likelihood, first-sign shares, table, share)"""
    size = len(stock)
    best = (-np.inf, None, None, None)
    for share in SHARES:
        table = np.arange(size)
        arrived = stock.copy()
        moving = True
        while moving:
            moving = False
            for plain in np.argsort(-stock):
                rest = arrived.copy()
                rest[table[plain]] -= stock[plain]
                options = np.tile(rest, (size, 1)) + stock[plain] * np.eye(size)
                scores = np.log(np.maximum((1 - share) * stock + share * options, 1e-4)) @ counts
                target = scores.argmax()
                if scores[target] > scores[table[plain]] + 1e-9:
                    table[plain], arrived, moving = target, options[target], True
        shares = np.maximum((1 - share) * stock + share * arrived, 1e-4)
        shares /= shares.sum()
        score = np.log(shares) @ counts
        if score > best[0]:
            best = (score, shares, table.copy(), share)
    return best


def fit(tables, rng):
    """(log-likelihood on the odd leaves, kind of each ending, rows predicted for each ending, the two changes)"""
    counts, seen = tables.odd, {}

    def solve(kinds):
        key = tuple(kinds)
        if key not in seen:
            stock = smooth(counts[[k == KEEP for k in kinds]].sum(0))
            rows, score, changes = np.tile(stock, (len(kinds), 1)), np.log(stock) @ counts[[k == KEEP for k in kinds]].sum(0), {}
            for kind in (ONE, TWO):
                members = [k == kind for k in kinds]
                if any(members):
                    gain, rows[members], *changes[kind] = fit_change(counts[members].sum(0), stock)
                    score += gain
            seen[key] = (score, key, rows, changes)
        return seen[key]

    best = None
    for _ in range(RESTARTS):
        kinds = [rng.choice((KEEP, ONE, TWO)) for _ in tables.endings]
        if PAUSE in tables.endings:
            kinds[tables.endings.index(PAUSE)] = KEEP
        if KEEP not in kinds:
            kinds[rng.randrange(len(kinds))] = KEEP
        now, moving = solve(kinds), True
        while moving:
            moving = False
            for place, ending in enumerate(tables.endings):
                for kind in (KEEP, ONE, TWO):
                    trial = [*now[1][:place], kind, *now[1][place + 1:]]
                    if ending != PAUSE and KEEP in trial and solve(trial)[0] > now[0] + 1e-9:
                        now, moving = solve(trial), True
        if best is None or now[0] > best[0]:
            best = now
    return best


def held_out(tables, rows):
    """bits per joint on the even leaves above first signs that ignore the ending"""
    return (tables.even * np.log2(rows / smooth(tables.odd.sum(0)))).sum() / tables.even.sum()


def judged(tables, rng):
    found = fit(tables, rng)
    free = held_out(tables, smooth(tables.odd))
    return held_out(tables, found[2]), free, found


def show(name, tables, rng, sign=lambda s: s):
    ours, free, (_, kinds, _, changes) = judged(tables, rng)
    luck = sorted(a / b for a, b, _ in (judged(tables.renamed(rng), rng) for _ in range(LUCK)))
    print(f"\n## {name}: {int(tables.odd.sum())} joints learnt, {int(tables.even.sum())} judged")
    print(f"free table {1000 * free:.0f} millibits, three kinds {1000 * ours:.0f} = {ours / free:.0%} of it; "
          f"luck {luck[0]:.0%} … median {luck[LUCK // 2]:.0%} … {luck[-1]:.0%}, as good or better {sum(x >= ours / free for x in luck)} of {LUCK}")
    for kind, title in ((KEEP, "keep"), (ONE, "change one"), (TWO, "change two")):
        members = " ".join(sign(e) for e, k in zip(tables.endings, kinds) if k == kind)
        moved = ""
        if kind in changes:
            table, share = changes[kind]
            stock = tables.odd[[k == KEEP for k in kinds]].sum(0)
            moved = f"   in {share:.0%} of the joints: " + ", ".join(
                f"{sign(tables.firsts[p])} > {sign(tables.firsts[table[p]])}" for p in np.argsort(-stock) if table[p] != p and stock[p])
        print(f"  {title:10} after {members or '(none)'}{moved}")


def with_glyph(sign):
    return sign if sign in (PAUSE, OTHER) else f"{eva(sign)} {glyphs(eva(sign))}"


def main():
    rng = random.Random(SEED)
    if "marks" in sys.argv:
        for hand, lines in hands().items():
            show(f"Currier {hand}, with pauses, marks taken off", Tables(voynich_joints(without_marks(lines)), True), rng, with_glyph)
        return
    for hand, lines in hands().items():
        joints = voynich_joints(lines)
        for pauses in (False, True):
            label = ", with pauses" if pauses else ""
            show(f"Currier {hand}{label}", Tables(joints, pauses), rng, with_glyph)
            show(f"check: Fuzhou with its sound changes, as many joints as {hand}{label}", Tables(fuzhou_joints(len(joints), rng), pauses), rng)


if __name__ == "__main__":
    main()
