#!/usr/bin/env python3
"""Is the free choice of spelling set by something two units back? (night shift 2026-12-27) couples.py showed that the free variants
(k/t, ch/sh, e/ee, aiin/ain, p/f) are not chosen by the unit before. A shift that carries over with a longer memory would choose them by the unit
two back. For every unit with a free variant: bits that the unit two back tells about which variant is written, beyond what the unit before (and the
page) already tell. The triples do not overlap (every unit in one triple only), else the dealing is not fair. Chance: the units two back dealt among the places with the same unit before, the same page and the same kind of unit (DEALS deals).
Beside it Latin and Bavarian with two spellings for every letter, chosen freely, by the letter before, or by the letter two back.
"ch_sh_apart": ch and sh counted as two signs, not as free variants of one (user's choice, 2026-12-28: in Currier A sh- calls a q- word
after it and ch- does not); also read by spell_isomorphs.py merged.
usage: PYTHONPATH=. python3 choice_memory.py [ch_sh_apart] > choice_memory[_ch_sh_apart].out"""
import math
import random
import re
import sys
from collections import Counter, defaultdict

from couples import spellings, units
from letter_per_word import LANGUAGE
from own_or_next import FULL, LANGUAGES, spelled
from spell_key_without_x import LINES

SEED, DEALS, LINE_LENGTH, LINES_A_PAGE, TEXT_LENGTH = 1, 200, 30, 20, 60000
VOYNICH_SAME = [("k", "t"), ("K", "T"), ("S", "C"), ("f", "p"), ("F", "P"), ("e+", "e"), ("i+", "i")]
if "ch_sh_apart" in sys.argv:
    VOYNICH_SAME.remove(("S", "C"))
MARKED_SAME = [("'+", "")]  # the controls' second spelling


def kind(unit, same):
    for variant, base in same:
        unit = re.sub(variant, base, unit)
    return unit


def information(rows):
    """bits the second value tells about the variant within each stratum, summed over the rows"""
    joint, by_pair, by_variant, by_stratum = Counter(), Counter(), Counter(), Counter()
    for stratum, back, variant in rows:
        joint[stratum, back, variant] += 1
        by_pair[stratum, back] += 1
        by_variant[stratum, variant] += 1
        by_stratum[stratum] += 1
    return sum(n * math.log2(n * by_stratum[s] / (by_pair[s, b] * by_variant[s, v])) for (s, b, v), n in joint.items()) / len(rows)


def rows_of(lines, pages, with_page, same):
    rows = []
    for line, page in zip(lines, pages):
        for i in range(0, len(line) - 2, 3):
            back, before, unit = line[i:i + 3]
            rows.append(((page if with_page else 0, kind(unit, same), before), back, unit))
    variants = defaultdict(set)
    for (_, k, _), _, unit in rows:
        variants[k].add(unit)
    return [r for r in rows if len(variants[r[0][1]]) > 1]


def dealt(rows, rng):
    places = defaultdict(list)
    for i, (stratum, back, _) in enumerate(rows):
        places[stratum].append(i)
    backs = [r[1] for r in rows]
    for spots in places.values():
        moved = [backs[i] for i in spots]
        rng.shuffle(moved)
        for i, b in zip(spots, moved):
            backs[i] = b
    return [(s, b, v) for (s, _, v), b in zip(rows, backs)]


def measured(name, lines, pages, same=MARKED_SAME):
    rng = random.Random(SEED)
    out = []
    for with_page in (True, False):
        rows = rows_of(lines, pages, with_page, same)
        found = information(rows)
        chance = [information(dealt(rows, rng)) for _ in range(DEALS)]
        mean = sum(chance) / DEALS
        out.append(f"{found - mean:+.4f} bits ({sum(c >= found for c in chance):3}/{DEALS})")
    print(f"{name:52} {len(rows):6} places   with page {out[0]}   without page {out[1]}")


def chosen_by(text, rng, back):
    """two spellings for every letter; the letter `back` places before chooses which (0 = free)"""
    out = []
    for i, x in enumerate(text):
        second = rng.random() < .5 if not back else (FULL.index(text[i - back]) % 2 if i >= back else 0)
        out.append(x + "'" * second)
    return out


def main():
    print("bits the unit two back tells about the free variant, beyond the unit before; chance = dealt among the same unit before (and page)")
    for hand in "AB":
        chosen = [(folio, [u for w in line for u in units(w)]) for (folio, _), line in LINES.items() if LANGUAGE.get(folio) == hand]
        measured(f"Voynich {hand}", [line for _, line in chosen], [folio for folio, _ in chosen], VOYNICH_SAME)
    rng = random.Random(SEED)
    for language, words in LANGUAGES.items():
        text = spelled(words, FULL)[:TEXT_LENGTH]
        cuts = [text[i:i + LINE_LENGTH] for i in range(0, len(text), LINE_LENGTH)]
        pages = [i // LINES_A_PAGE for i in range(len(cuts))]
        for back, label in ((0, "free"), (1, "chosen by the letter before"), (2, "chosen by the letter two back")):
            measured(f"{language}, two spellings {label}", [chosen_by(c, rng, back) for c in cuts], pages)


if __name__ == "__main__":
    main()
