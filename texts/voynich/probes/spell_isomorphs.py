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
instead of one sign. PYTHONPATH=. python3 spell_isomorphs.py units > spell_isomorphs_units.out
"turning": the f57v ring with a shift that moves on by STEP places with every ring sign written, carried over the spaces (Isidore's next letter,
step 1; backwards writing = the other direction, steps up to 12). Only the ring signs of a line are kept (o l d r k m p t s n y c q, benches and
gallows as their ring sign); each is turned back by step × its place among the line's ring signs, and the spell's shape is looked for in what is
left, for every step. A spell planted into a line, written with step 3, is found as a check.
PYTHONPATH=. python3 spell_isomorphs.py turning > spell_isomorphs_turning.out
"turning words": the same, but the shift moves on once per Voynich word (the ending hands the shift to the next word), not per sign.
PYTHONPATH=. python3 spell_isomorphs.py turning words > spell_isomorphs_turning_words.out
"merged": the free variants of the Voynich (k/t, ch/sh, p/f, e-runs, i-runs) counted as one sign, so that a letter may be written either way.
PYTHONPATH=. python3 spell_isomorphs.py merged > spell_isomorphs_merged.out (and with prayers > spell_isomorphs_prayers_merged.out)
"ch_sh_apart" (with merged): ch and sh stay two signs (choice_memory.py).
"backwards": every spell (or prayer) written backwards, word by word and as a whole; combines with all the others.
PYTHONPATH=. python3 spell_isomorphs.py [prayers] backwards [turning] > spell_isomorphs[_prayers]_backwards[_turning].out
"prayers": instead of the spells, every stretch of FRAGMENT letters (starting at a word) of the common Latin prayers a book of charms carries
(Pater noster, Ave Maria, Gloria Patri, Credo, Sanctus, Agnus Dei, the start of John); combines with units / turning / words.
PYTHONPATH=. python3 spell_isomorphs.py prayers > spell_isomorphs_prayers.out (… prayers turning [words] > spell_isomorphs_prayers_turning[_words].out)"""
import csv
import sys
import random
import re
from pathlib import Path

import numpy as np

from far_phrases import hands
from couples import units
from free_spellings import one_sign
from choice_memory import VOYNICH_SAME, kind
from page_turn import RING, signs

SPELLS = Path(__file__).parent / "data/spells/charms.tsv"
SEED, DEALS, MIN_REPEATS, SHOWN = 1, 5, 4, 6
SPACE = 0
FRAGMENT = 24
PRAYERS = {
    "Pater noster": "pater noster qui es in celis sanctificetur nomen tuum adveniat regnum tuum fiat voluntas tua sicut in celo et in terra panem "
                    "nostrum cotidianum da nobis hodie et dimitte nobis debita nostra sicut et nos dimittimus debitoribus nostris et ne nos inducas "
                    "in temptationem sed libera nos a malo amen",
    "Ave Maria": "ave maria gratia plena dominus tecum benedicta tu in mulieribus et benedictus fructus ventris tui iesus christus amen",
    "Gloria Patri": "gloria patri et filio et spiritui sancto sicut erat in principio et nunc et semper et in secula seculorum amen",
    "Credo": "credo in deum patrem omnipotentem creatorem celi et terre et in iesum christum filium eius unicum dominum nostrum qui conceptus est "
             "de spiritu sancto natus ex maria virgine passus sub pontio pilato crucifixus mortuus et sepultus descendit ad inferos tertia die "
             "resurrexit a mortuis",
    "Sanctus": "sanctus sanctus sanctus dominus deus sabaoth pleni sunt celi et terra gloria tua osanna in excelsis benedictus qui venit in "
               "nomine domini osanna in excelsis",
    "Agnus Dei": "agnus dei qui tollis peccata mundi miserere nobis agnus dei qui tollis peccata mundi dona nobis pacem",
    "In principio": "in principio erat verbum et verbum erat apud deum et deus erat verbum hoc erat in principio apud deum omnia per ipsum "
                    "facta sunt et sine ipso factum est nihil quod factum est",
}
def merged(word):
    """the free variants written alike (k = t, sh = ch, p = f, e-runs and i-runs one sign): a letter may take any of its spellings"""
    return kind(one_sign(word), VOYNICH_SAME)


PIECES = units if "units" in sys.argv else merged if "merged" in sys.argv else one_sign  # what one letter of the spell is written as
BY_WORD = "words" in sys.argv  # turning: the shift moves on per word, not per sign


def spells():
    for name, text in forwards():
        if "backwards" in sys.argv:
            yield f"{name}, each word backwards", " ".join(w[::-1] for w in text.split())
            yield f"{name}, all backwards", text[::-1]
        else:
            yield name, text


def forwards():
    if "prayers" in sys.argv:
        yield from fragments()
        return
    with SPELLS.open(encoding="utf-8") as f:
        for row in csv.reader(f, delimiter="\t"):
            if len(row) >= 2 and row[0] != "name":
                words = re.sub(r"[^a-zäöüß ]", " ", row[1].lower()).split()
                if words:
                    yield row[0], " ".join(words)


def fragments():
    """every stretch of the prayers that starts at a word and holds FRAGMENT letters, cut at the word it ends in"""
    for name, text in PRAYERS.items():
        words = text.split()
        for i in range(len(words)):
            taken = []
            for w in words[i:]:
                taken.append(w)
                if len("".join(taken)) >= FRAGMENT:
                    yield f"{name} {i + 1}", " ".join(taken)
                    break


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


def ring_rows(lines, step):
    """ring places of the ring signs, each turned back by step × its place in the line; 1 … 13 so that 0 stays free"""
    row, line_of = [], []
    for n, words in enumerate(lines.values()):
        places = [(x, k) for k, w in enumerate(words) for x, _ in signs(w) if isinstance(x, int)]
        row += [(x - step * (k if BY_WORD else i)) % len(RING) + 1 for i, (x, k) in enumerate(places)]
        line_of += [n] * len(places)
    return np.array(row), np.array(line_of)


def planted(lines, text, step):
    """the spell written into the first line with the ring and the turning shift: letter i → ring place (key[letter] + step × i)"""
    key = {x: i for i, x in enumerate(dict.fromkeys(text))}
    first = next(iter(lines))
    words = [RING[(key[x] + step * i) % len(RING)] for i, x in enumerate(text)] if BY_WORD else \
        ["".join(RING[(key[x] + step * i) % len(RING)] for i, x in enumerate(text))]
    return {**lines, first: words}


def turning():
    rng = random.Random(SEED)
    chosen = [(name, text.replace(" ", "")) for name, text in spells()]
    chosen = [(n, t) for n, t in chosen if sum(b > 0 for b in shape(t)) >= MIN_REPEATS and len(set(t)) <= len(RING)]
    print(f"{len(chosen)} spells repeat a letter at least {MIN_REPEATS} times and have at most {len(RING)} different letters")
    for hand, lines in hands().items():
        check = planted(lines, "abracadabra", 3)
        print(f"\n## Voynich {hand}   check, abracadabra planted with step 3, found: {len(matches(*ring_rows(check, 3), 'abracadabra', False, True))}")
        chance = [dealt(lines, rng) for _ in range(DEALS)]
        for step in range(1, len(RING)):
            row, line_of = ring_rows(lines, step)
            dealt_rows = [ring_rows(c, step) for c in chance]
            for name, text in chosen:
                found = matches(row, line_of, text, False, True)
                base = sum(len(matches(r, l, text, False, True)) for r, l in dealt_rows) / DEALS
                if found:
                    places = sorted({line_of[f] for f in found})
                    shown_lines = [f"{k[0]}.{k[1]}: {' '.join(v)}" for i, (k, v) in enumerate(lines.items()) if i in places][:SHOWN]
                    print(f"step {step:2}  {name[:28]:28} {text[:30]:30} {len(found):3} against {base:5.1f}   " + " | ".join(shown_lines))


if __name__ == "__main__":
    turning() if "turning" in sys.argv else main()
