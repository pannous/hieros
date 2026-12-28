#!/usr/bin/env python3
"""Medieval spells searched in the Voynich by shape only, no key (user, 2026-12-28). A spell's shape is where it says a letter again: abracadabra =
a b r a c a d a b r a, hax pax max = the same two letters closing three words. Wherever a stretch of Voynich signs repeats its signs at exactly the
same places, it may be the spell written in any one-sign-a-letter key ("strict": the same number of different signs too; "loose": the Voynich may
also repeat a sign where the spell does not, as when two letters share one sign). Searched with the spaces (they must fall where the spell's fall)
and without them (Voynich spaces are not reliable), benches and gallows as one sign, never across a line. Beside every count: the same with the
words dealt inside their line (chance). Spells: probes/data/spells/charms.tsv (name, formula, language, date, purpose, source); only spells that
repeat a letter at least MIN_REPEATS times, so that the shape says something. Shown: the lines of strict hits, and of loose hits where chance
gives less than one.
usage: PYTHONPATH=. python3 spell_isomorphs.py > spell_isomorphs.out
"units": a wordy cipher, every letter of the spell written as one unit (couples.py: an o/a/y/e-run held with the next sign, ok, ol, ed, aiin, ch …)
instead of one sign. PYTHONPATH=. python3 spell_isomorphs.py units > spell_isomorphs_units.out"""
import csv
import sys
import random
import re
from pathlib import Path

import numpy as np

from far_phrases import hands
from couples import units
from free_spellings import one_sign

SPELLS = Path(__file__).parent / "data/spells/charms.tsv"
SEED, DEALS, MIN_REPEATS, SHOWN = 1, 5, 4, 6
SPACE = 0
PIECES = units if "units" in sys.argv else one_sign  # what one letter of the spell is written as


def spells():
    with SPELLS.open(encoding="utf-8") as f:
        for row in csv.reader(f, delimiter="\t"):
            if len(row) >= 2 and row[0] != "name":
                words = re.sub(r"[^a-zäöüß ]", " ", row[1].lower()).split()
                if words:
                    yield row[0], " ".join(words)


def shape(text):
    """for every place: how far back the same letter stood last (0 = new), spaces kept as spaces"""
    last, out = {}, []
    for i, x in enumerate(text):
        out.append(i - last[x] if x in last and x != " " else 0)
        last[x] = i
    return out


def stream(lines, spaces):
    """all lines as one row of sign numbers; a line number for every place"""
    codes, signs, line_of, where = {" ": SPACE}, [], [], []
    for n, (place, words) in enumerate(lines.items()):
        text = [x for k, w in enumerate(words) for x in [" "] * (spaces and k > 0) + list(PIECES(w))]
        for k, x in enumerate(text):
            signs.append(codes.setdefault(x, len(codes)))
            line_of.append(n)
            where.append((place, k))
    return np.array(signs), np.array(line_of), where


def matches(row, line_of, text, spaces, strict):
    pattern, size = shape(text), len(text)
    starts = len(row) - size + 1
    if starts <= 0:
        return []
    ok = line_of[:starts] == line_of[size - 1:]
    for j, (x, back) in enumerate(zip(text, pattern)):
        window = row[j:j + starts]
        if spaces:
            ok &= (window == SPACE) if x == " " else (window != SPACE)
        if back:
            ok &= window == row[j - back:j - back + starts]
    found = np.flatnonzero(ok)
    if strict:
        letters = len(set(text) - {" "})
        found = [s for s in found if len(set(row[s:s + size].tolist()) - {SPACE}) == letters]
    return list(found)


def dealt(lines, rng):
    return {k: rng.sample(v, len(v)) for k, v in lines.items()}


def shown(lines, where, start, size):
    place = where[start][0]
    return f"{place[0]}.{place[1]}: {' '.join(lines[place])}"


def main():
    rng = random.Random(SEED)
    chosen = [(name, text) for name, text in spells() if sum(b > 0 for b in shape(text.replace(" ", ""))) >= MIN_REPEATS]
    print(f"{len(chosen)} spells repeat a letter at least {MIN_REPEATS} times")
    for hand, lines in hands().items():
        print(f"\n## Voynich {hand}")
        rows = {spaces: stream(lines, spaces) for spaces in (True, False)}
        chance = {spaces: [stream(dealt(lines, rng), spaces) for _ in range(DEALS)] for spaces in (True, False)}
        for name, text in chosen:
            out, hits = [], []
            for spaces in (True, False):
                target = text if spaces else text.replace(" ", "")
                for strict in (True, False):
                    found = matches(*rows[spaces][:2], target, spaces, strict)
                    base = sum(len(matches(r, l, target, spaces, strict)) for r, l, _ in chance[spaces]) / DEALS
                    out.append(f"{len(found):4}/{base:6.1f}")
                    if found and (strict or base < 1):
                        hits += [("" if strict else "loose ") + shown(lines, rows[spaces][2], s, len(target)) for s in found[:SHOWN]]
            print(f"{name[:28]:28} {text[:44]:44} spaces strict {out[0]} loose {out[1]}   no spaces strict {out[2]} loose {out[3]}")
            for h in dict.fromkeys(hits):
                print(f"      {h}")


if __name__ == "__main__":
    main()
