#!/usr/bin/env python3
"""Do lists in the Voynich progress steadily, like star tables, moon places or epacts? (user 2026-12-26) In such a list one part of the entry moves on
by nearly the same step each time (the moon 13 or 14 degrees a day, the epact 11 a year). No key for the numbers is assumed: every part of the word is
taken as a place on the f57v ring, or as a count of strokes. Measured: the largest share of neighbours with the same step or the next one (s or s + 1,
s not 0), beside the same lists stirred. Control: made-up lists of the same lengths that move on by 3 or 4 places, a third of the entries wrong.
usage: PYTHONPATH=. python3 steady_steps.py > steady_steps.out"""
import random
from collections import Counter, defaultdict

from gap_letters import signs
from ring_turns import PLACES, READINGS, RING
from voynich_corpus import tokens

STIRRED, SEED, SHORTEST, WRONG = 2000, 1, 6, 1 / 3
ON_RING = RING | READINGS["e left out, -iin at 14"]


def places(word):
    return [ON_RING[s] for s in signs(word) if s in ON_RING] or [0]


PARTS = {"first sign": lambda w: places(w)[0], "second sign": lambda w: places(w)[min(1, len(places(w)) - 1)], "last sign": lambda w: places(w)[-1],
         "sum of the signs": lambda w: sum(places(w)) % PLACES, "number of signs": lambda w: len(signs(w)), "strokes i": lambda w: w.count("i"), "strokes e": lambda w: w.count("e")}


def lists():
    out = {name: defaultdict(list) for name in ("zodiac labels, by page", "other sky labels, by page", "sky ring texts, by page", "first words of the lines, by page",
                                                "first words of the star paragraphs", "words of a line")}
    for t in tokens():
        sky = t.folio.startswith(("f67", "f68", "f69"))
        zodiac = t.folio.startswith(("f70v", "f71", "f72", "f73"))
        if t.locus == "L" and (zodiac or sky):
            out["zodiac labels, by page" if zodiac else "other sky labels, by page"][t.folio].append(t.word)
        if t.locus == "C" and (zodiac or sky):
            out["sky ring texts, by page"][t.folio, t.line].append(t.word)
        if t.locus == "P":
            out["words of a line"][t.folio, t.line].append(t.word)
            if t.line_pos == "first":
                out["first words of the lines, by page"][t.folio].append(t.word)
            if t.para_start and t.line_pos == "first" and int(t.folio[1:4] if t.folio[1:4].isdigit() else 0) >= 103:
                out["first words of the star paragraphs"][t.folio].append(t.word)
    return {name: [row for row in rows.values() if len(row) >= SHORTEST] for name, rows in out.items()}


def steadiest(rows):
    steps = Counter((b - a) % PLACES for row in rows for a, b in zip(row, row[1:]))
    return max((steps[s] + steps[(s + 1) % PLACES], s) for s in range(1, PLACES - 1))


def judged(rows, rng):
    here, step = steadiest(rows)
    pairs = sum(len(row) - 1 for row in rows)
    chance = [steadiest([rng.sample(row, len(row)) for row in rows])[0] for _ in range(STIRRED if pairs < 5000 else STIRRED // 20)]
    return here / pairs, step, sum(chance) / len(chance) / pairs, sum(c >= here for c in chance) / len(chance)


def made_up(rows, rng):
    out = []
    for row in rows:
        at, new = rng.randrange(PLACES), []
        for _ in row:
            at = (at + rng.choice((3, 4))) % PLACES
            new.append(rng.randrange(PLACES) if rng.random() < WRONG else at)
        out.append(new)
    return out


def main():
    rng = random.Random(SEED)
    for name, rows in lists().items():
        print(f"\n## {name}: {len(rows)} lists, {sum(map(len, rows))} entries")
        cases = {part: [[value(w) for w in row] for row in rows] for part, value in PARTS.items()} | {"made-up steady list": made_up(rows, rng)}
        for part, numbers in cases.items():
            here, step, stirred, chance = judged(numbers, rng)
            print(f"  {part:20} commonest step {step:2} or {step + 1:2}: {here:.0%} of the neighbours   stirred {stirred:.0%}, as many in {chance:.1%}")


if __name__ == "__main__":
    main()
