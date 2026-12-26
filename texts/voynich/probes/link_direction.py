#!/usr/bin/env python3
"""Forwards or backwards: which side of the word space gives way? (night shift 2026-12-26)
A word = front mark (qo, o, y or none) + body + ending. The ending of one word and the front mark of the next know each other.
Written forwards, the front mark is chosen after the ending: the ending then knows nothing of the next body. Written backwards, the ending is
chosen after the front mark at its right: that front mark then knows nothing of the body at its left. So two numbers are compared:
  A = what the ending knows of the next body         (about 0 if written forwards)
  B = what the front mark knows of the body before   (about 0 if written backwards)
Bits beyond chance; chance = right-hand words dealt again among the gaps of the same page. Beside it the Voynich words dealt inside their
page and then given one of the two rules on purpose, with the strengths of the real text.
Words two apart share the line but not the word space: what they know of each other is likeness inside a line, not a link.
The first sign of the next body is also measured alone: does it hold the whole link?
usage: PYTHONPATH=. python3 link_direction.py > link_direction.out"""
import random
from collections import Counter, defaultdict

import numpy as np

from free_spellings import eva, one_sign
from letter_per_word import LANGUAGE
from spell_key_without_x import LINES
from turn_back import FRONT_MARK, OWN_ENDING

SEED, DEALS, COMMON_BODIES, SHOWN = 1, 300, 40, 8


def parts(word):
    front = (m := FRONT_MARK.match(word)) and m[0] or ""
    rest = word[len(front):]
    ending = (m := OWN_ENDING.search(rest)) and m[0] or ""
    return front, rest[:len(rest) - len(ending)] if ending else rest, ending


def told(a, b):
    """bits that a tells about b"""
    table = np.zeros((a.max() + 1, b.max() + 1))
    np.add.at(table, (a, b), 1)
    p = table / table.sum()
    outer = p.sum(1, keepdims=True) * p.sum(0, keepdims=True)
    return (p[p > 0] * np.log2(p[p > 0] / outer[p > 0])).sum()


def numbered(values, common=None):
    kept = [v for v, _ in Counter(values).most_common(common)]
    index = {v: i for i, v in enumerate(kept)}
    return np.array([index.get(v, len(kept)) for v in values])


class Gaps:
    """all word spaces inside lines; endings by their last sign, which is what the next word follows"""
    def __init__(self, pages, lines, apart=1):
        gaps = [(p, a, b) for p, line in zip(pages, lines) for a, b in zip(line, line[apart:])]
        self.pages = [p for p, _, _ in gaps]
        self.ending, self.front = numbered([(a[0] + a[1] + a[2])[-1] for _, a, _ in gaps]), numbered([b[0] for _, _, b in gaps])
        self.left, self.right = numbered([a[1] for _, a, _ in gaps], COMMON_BODIES), numbered([b[1] for _, _, b in gaps], COMMON_BODIES)
        self.opening = numbered([b[1][:1] for _, _, b in gaps])
        spots = defaultdict(list)
        for i, p in enumerate(self.pages):
            spots[p].append(i)
        self.spots = [np.array(s) for s in spots.values()]

    def measures(self, order):
        return np.array([told(self.ending, self.front[order]), told(self.ending, self.right[order]), told(self.ending, self.opening[order]), told(self.left, self.front[order]), told(self.left, self.right[order])])

    def beyond_chance(self, rng):
        real, chance = self.measures(np.arange(len(self.pages))), []
        for _ in range(DEALS):
            order = np.arange(len(self.pages))
            for s in self.spots:
                order[s] = rng.permutation(s)
            chance.append(self.measures(order))
        chance = np.array(chance)
        return real - chance.mean(0), (real - chance.mean(0)) / chance.std(0)


def dealt(pages, lines, rng):
    """words dealt inside their page: no link left"""
    words = defaultdict(list)
    for p, line in zip(pages, lines):
        words[p] += line
    for w in words.values():
        rng.shuffle(w)
    return [[words[p].pop() for _ in line] for p, line in zip(pages, lines)]


def ruled(pages, lines, direction, rng):
    """a dealt text whose front marks follow the ending before, or whose endings follow the front mark after; choices drawn from the real text"""
    forwards, choices, wider = direction == "forwards", defaultdict(list), defaultdict(list)
    for line in lines:
        for a, b in zip(line, line[1:]):
            last = "".join(a)[-1]
            key, body, chosen = (last, b[1], b[0]) if forwards else (b[0], a[1], a[2])
            choices[key, body].append(chosen)
            wider[key].append(chosen)
    out = []
    for line in dealt(pages, lines, rng):
        line = list(line)
        for i in (range(1, len(line)) if forwards else range(len(line) - 2, -1, -1)):
            front, body, ending = line[i]
            key = "".join(line[i - 1])[-1] if forwards else line[i + 1][0]
            chosen = rng.choice(choices.get((key, body)) or wider[key] or [front if forwards else ending])
            new = (chosen, body, ending) if forwards else (front, body, chosen)
            line[i] = new if "".join(new) else line[i]
        out.append(line)
    return out


def main():
    print(f"{'':34}{'ending–front':>16}{'A ending–next body':>22}{'its first sign':>22}{'B front–body before':>22}{'body–body':>14}     bits beyond chance (z)")
    for hand in "AB":
        kept = [(place[0], [parts(one_sign(w)) for w in line]) for place, line in LINES.items() if LANGUAGE[place[0]] == hand and len(line) > 1]
        pages, lines = [p for p, _ in kept], [line for _, line in kept]
        rng = random.Random(SEED)
        texts = {"as it stands": lines, "dealt, no rule": dealt(pages, lines, rng), "dealt, rule forwards": ruled(pages, lines, "forwards", rng), "dealt, rule backwards": ruled(pages, lines, "backwards", rng)}
        for name, text in texts.items():
            for apart in (1, 2) if name == "as it stands" else (1,):
                bits, z = Gaps(pages, text, apart).beyond_chance(np.random.default_rng(SEED))
                print(f"Currier {hand}, {name + (', two apart' if apart == 2 else ''):23}" + "".join(f"{b:{w}.4f} ({s:5.1f})" for b, s, w in zip(bits, z, (8, 14, 14, 14, 9))))
        counts, endings = Counter(), Counter()
        nexts = Counter(b[1] for line in lines for b in line[1:])
        for line in lines:
            for a, b in zip(line, line[1:]):
                last = "".join(a)[-1]
                counts[last, b[1]] += 1
                endings[last] += 1
        total = sum(nexts.values())
        far = sorted(((n - endings[e] * nexts[b] / total) / (endings[e] * nexts[b] / total) ** .5, e, b, n, endings[e] * nexts[b] / total) for (e, b), n in counts.items() if endings[e] * nexts[b] / total > 8)
        print("   next body sought by an ending:  " + ", ".join(f"-{eva(e)} [{eva(b) or 'none'}] {n} for {x:.0f}" for _, e, b, n, x in far[::-1][:SHOWN]))
        print("   next body avoided by an ending: " + ", ".join(f"-{eva(e)} [{eva(b) or 'none'}] {n} for {x:.0f}" for _, e, b, n, x in far[:SHOWN]))


if __name__ == "__main__":
    main()
