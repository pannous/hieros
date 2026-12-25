#!/usr/bin/env python3
"""Verbose cipher: one Voynich word = one Latin letter (night shift 2026-12-25). The letter is taken from the ring
(Isidore's 17 letters, user's 17.md table) by one of RULES: the word's first sign, its last sign before the stop y,
or the two added as ring places (the shift carried inside the word); unshifted and shifted (Isidore's line before);
lines read left to right and right to left. Prints the f67v1/f57v/f70v2 lists by eye, then the longest Latin words
in all lines beside the same words shuffled inside each line (the control).
--junction: one letter per word space: the last sign of a word (before the stop y) and the first sign of the next,
added (or subtracted) as ring places, so the ending carries into the next opening; n words give n-1 letters."""
import random
import re
import sys
from collections import defaultdict

from eyeball_lists import ISIDORE, SCHEMA_LISTS, SCHEMA_UNSHIFTED, WORD_SPLIT, lines, schema_spell
from ring_mapping import latin_words
from voynich_corpus import CORPUS, LINE, clean

MIN_LENGTH, SHOWN, SEED = 5, 8, 1
FRONT = re.compile(r"^(qo|q|o|y)(?=.)")
STOP = re.compile(r"(?<=.)y$")
DIRECTIONS = {"left to right": 1, "right to left": -1}


def places(word):
    body = schema_spell(STOP.sub("", FRONT.sub("", word)), {})
    return [ISIDORE.index(SCHEMA_UNSHIFTED[s]) for s in body if len(SCHEMA_UNSHIFTED.get(s, "")) == 1
            and SCHEMA_UNSHIFTED[s] in ISIDORE and s not in "ehi"]


RULES = {"first sign": lambda p: p[0], "last sign": lambda p: p[-1], "first + last": lambda p: p[0] + p[-1]}


def letter(word, rule, shift):
    p = places(word)
    return ISIDORE[(RULES[rule](p) - shift) % 17].lower() if p else ""


def corpus_lines():
    for raw in CORPUS.read_text().splitlines():
        if m := LINE.match(raw):
            words = [w for w in WORD_SPLIT.split(clean(m.group(6))) if w and w.isalpha()]
            if len(words) >= MIN_LENGTH:
                yield f"{m.group(1)}.{m.group(2)}", words


def longest(runs, latin):
    found = defaultdict(list)
    for locus, run in runs:
        for a in range(len(run)):
            for b in range(a + MIN_LENGTH, len(run) + 1):
                if run[a:b] in latin:
                    found[run[a:b]].append(locus)
    return sorted(found, key=lambda w: (-len(w), -len(found[w])))[:SHOWN], found


def main():
    latin = {w.lower() for w, n in latin_words().items() if len(w) >= MIN_LENGTH and n >= 2}
    all_lines = list(corpus_lines())
    shuffle = random.Random(SEED)
    for rule in RULES:
        for shift in (0, 1):
            for direction_name, direction in DIRECTIONS.items():
                name = f"{rule}, {'shifted' if shift else 'unshifted'}, {direction_name}"
                print(f"\n# {name}")
                for title, folio, numbers in SCHEMA_LISTS[:2]:
                    for number, locus, words in lines(folio, numbers):
                        print(f"  {folio}.{number:<3} {''.join(letter(w, rule, shift) for w in words[::direction]):20} {' '.join(words)[:60]}")
                runs = [(locus, "".join(letter(w, rule, shift) for w in words[::direction])) for locus, words in all_lines]
                shuffled = []
                for locus, words in all_lines:
                    mixed = words[:]
                    shuffle.shuffle(mixed)
                    shuffled.append((locus, "".join(letter(w, rule, shift) for w in mixed)))
                top, found = longest(runs, latin)
                top_c, found_c = longest(shuffled, latin)
                print("  longest:", ", ".join(f"{w} {len(found[w])}x {found[w][0]}" for w in top))
                print("  control:", ", ".join(f"{w} {len(found_c[w])}x" for w in top_c))


JUNCTIONS = {"end + next start": lambda a, b: a + b, "next start - end": lambda a, b: b - a,
             "end - next start": lambda a, b: a - b}


def junction_run(words, combine, shift):
    p = [places(w) for w in words]
    return "".join(ISIDORE[(combine(a[-1], b[0]) - shift) % 17].lower() for a, b in zip(p, p[1:]) if a and b)


def junction():
    import sys as _
    latin = {w.lower() for w, n in latin_words().items() if len(w) >= MIN_LENGTH and n >= 2}
    all_lines = list(corpus_lines())
    shuffle = random.Random(SEED)
    for name, combine in JUNCTIONS.items():
        for shift in (0, 1):
            for direction_name, direction in DIRECTIONS.items():
                print(f"\n# {name}, {'shifted' if shift else 'unshifted'}, {direction_name}")
                for title, folio, numbers in SCHEMA_LISTS[:2]:
                    for number, locus, words in lines(folio, numbers):
                        if len(words) > 1:
                            print(f"  {folio}.{number:<3} {junction_run(words[::direction], combine, shift):16} {' '.join(words)[:60]}")
                runs = [(locus, junction_run(words[::direction], combine, shift)) for locus, words in all_lines]
                shuffled = [(locus, junction_run(shuffle.sample(words, len(words))[::direction], combine, shift))
                            for locus, words in all_lines]
                top, found = longest(runs, latin)
                top_c, found_c = longest(shuffled, latin)
                print("  longest:", ", ".join(f"{w} {len(found[w])}x {found[w][0]}" for w in top))
                print("  control:", ", ".join(f"{w} {len(found_c[w])}x" for w in top_c))


if __name__ == "__main__":
    {"--junction": junction}.get(sys.argv[-1], main)()
