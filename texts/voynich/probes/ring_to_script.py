#!/usr/bin/env python3
"""Reads the text letter by letter with the 17 letters of the f57v ring (notes/theories/ring_to_script.md).
Every sign gets the letter of the line before it (shift) or of its own line (own); the signs missing from the ring
take the user's homes. "loose" is the user's wiggle room: weak places may take their second letter and vowels are
filled in, so that a word of the Latin word list comes out. The f1r keys are the two alphabets in the margin of f1r.

usage: ring_to_script.py            passages from every section, labels and f57v in all readings
       ring_to_script.py --best     the lines that come closest to Latin
       ring_to_script.py --chance   how often a shuffled ring does as well"""

import argparse
import html
import itertools
import random
import re
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path

from read_aloud import eva_to_unicode
from ring_mapping import HOMES, LATIN_TEXTS, PEN_GROUPS, RING
from voynich_corpus import tokens

HERE = Path(__file__).parent
HERBAL_LATIN = HERE / "data/ring_to_script/latin"
# letters of each ring place counted by its own line (Latin first, then the Greek or second letter)
LINES = ["A", "B", "CG", "D", "E", "FZ", "GI", "IC", "L", "M", "N", "O", "P", "R", "SC", "T", "UFT"]
# margin of f1r after Davis 2024 (multispectral photographs): sign beside the left alphabet, one letter further in the right one
F1R_ALPHABET = "abcdefghiklmnopqrstuxyz"
F1R_LEFT = {"d": "a", "a": "b", "r": "c", "o": "e", "n": "g", "e": "h", "c": "i", "y": "k", "l": "l", "p": "o", "s": "p",
            "q": "r", "f": "s", "k": "u", "m": "u", "t": "x"}  # q, k, m are marked as doubtful there
READINGS = ("shift", "own", "f1r left", "f1r right")
VOWELS = "AEIOU"
SHORTEST, ATTESTED = 2, 2  # Latin word list: letters, occurrences
RUN_SHORTEST = 4  # Latin words counted in the strict search that ignores spaces
MAX_FILLED = 3  # vowels that may be filled in per word
PASSAGES = [("herbal A", "f2r", "P"), ("herbal B", "f26r", "P"), ("bath", "f78r", "P"), ("sky text", "f68r1", "P"),
            ("pharma", "f99r", "P"), ("recipes", "f103r", "P"), ("last page", "f116r", "P"), ("the ring page", "f57v", "CR"),
            ("star labels", "f68r1", "L"), ("zodiac labels", "f72r1", "L"), ("jar labels", "f88r", "L"), ("ring page labels", "f57v", "L")]
PASSAGE_LINES, BEST, SHUFFLES, SEED = 5, 12, 200, 1
GLYPH = re.compile(r"@\d+;|.")


def latin_text(folders=(HERBAL_LATIN, LATIN_TEXTS)):
    pages = (p for folder in folders for p in sorted(folder.glob("*.html")))
    text = " ".join(html.unescape(re.sub(r"<[^>]+>", " ", p.read_text(errors="replace"))) for p in pages).upper()
    for old, new in (("Æ", "E"), ("Œ", "E"), ("AE", "E"), ("OE", "E"), ("J", "I"), ("V", "U"), ("PH", "F"), ("Y", "I")):
        text = text.replace(old, new)
    return re.findall(r"[A-Z]+", text)


@lru_cache
def lexicon():
    counts = Counter(latin_text())
    return {w: n for w, n in counts.items() if n >= ATTESTED and len(w) >= SHORTEST and set(w) & set(VOWELS)}


@lru_cache
def by_consonants():
    index = defaultdict(list)
    for word, n in lexicon().items():
        index[re.sub(f"[{VOWELS}]", "", word)].append((word, n))
    return index


def units(word, join_ch=True):
    groups = PEN_GROUPS if join_ch else PEN_GROUPS[1:]
    for group, sign in groups:
        word = re.sub(group, sign, word)
    return GLYPH.findall(word)


def ring_table(shift, lines=LINES):
    """sign -> possible letters, the first one is the strict reading"""
    table = {}
    for place, signs in enumerate(RING):
        for sign in [signs] if signs.startswith("@") else signs:
            table.setdefault(sign, lines[(place - shift) % len(lines)])
    return table | {sign: lines[(place - 1 - shift) % len(lines)] for sign, place in HOMES.items()}


def table_for(reading):
    if reading in ("shift", "own"):
        return ring_table(int(reading == "shift"))
    step = int(reading == "f1r right")
    return {s: F1R_ALPHABET[(F1R_ALPHABET.index(a) + step) % len(F1R_ALPHABET)].upper() for s, a in F1R_LEFT.items()}


def strict(word, table, join_ch=True):
    return "".join(table.get(sign, "?")[0] for sign in units(word, join_ch))


def fits(spelling, latin):
    """latin is the spelling with nothing changed except vowels added"""
    pattern = f"[{VOWELS}]*".join(["", *spelling, ""])
    return len(latin) - len(spelling) <= MAX_FILLED and re.fullmatch(pattern, latin)


def loose(word, table, scribal=False):
    """Latin words for a Voynich word, those with the fewest filled-in vowels first, then the commonest.
    scribal: 9-shaped y read as Latin scribes used it, con- at the start and -us at the end"""
    options = [table.get(sign, "?") for sign in units(word)]
    if scribal and len(options) > 1:
        ends = units(word)
        options[0] = ["CON", "COM"] if ends[0] == "y" else options[0]
        options[-1] = ["US"] if ends[-1] == "y" else options[-1]
    found = {}
    for letters in itertools.product(*options):
        spelling = "".join(letters)
        for latin, n in by_consonants().get(re.sub(f"[{VOWELS}]", "", spelling), ()):
            if fits(spelling, latin):
                found[latin] = (len(latin) - len(spelling), -n)
    return sorted(found, key=found.get)


def lines_of(folio, loci):
    lines = defaultdict(list)
    for t in tokens():
        if t.folio == folio and t.locus in loci:
            lines[t.line].append(t.word)
    return lines


def show(title, words, glyph=eva_to_unicode()):
    print(f"\n{title}\n  signs      {' '.join(''.join(glyph.get(s, s) for s in GLYPH.findall(w)) for w in words)}\n  EVA        {' '.join(words)}")
    for reading in READINGS:
        table = table_for(reading)
        print(f"  {reading:10} {' '.join(strict(w, table) for w in words)}")
        if reading in ("shift", "own"):
            print(f"   ch apart  {' '.join(strict(w, table, join_ch=False) for w in words)}")
            print(f"   loose     {' '.join('/'.join(loose(w, table)[:2]).lower() or '-' for w in words)}")
    print(f"   us, con   {' '.join('/'.join(loose(w, table_for('shift'), scribal=True)[:2]).lower() or '-' for w in words)}")


def passages():
    for name, folio, loci in PASSAGES:
        for number, words in list(lines_of(folio, loci).items())[:PASSAGE_LINES if "labels" not in name else 12]:
            show(f"{name}, {folio}.{number}", words)


@lru_cache
def long_words():
    return {w for w, n in lexicon().items() if len(w) >= RUN_SHORTEST and n >= 3}


def latin_runs(text):
    """best cover of a line of letters, spaces ignored, by Latin words: (letters covered, words)"""
    best = [(0, [])]
    for end in range(1, len(text) + 1):
        options = [best[end - 1]]
        for length in range(RUN_SHORTEST, min(end, 14) + 1):
            if (word := text[end - length:end]) in long_words():
                covered, words = best[end - length]
                options.append((covered + length, words + [word]))
        best.append(max(options, key=lambda o: o[0]))
    return best[-1]


def text_lines():
    lines = defaultdict(list)
    for t in tokens():
        lines[t.folio, t.line].append(t.word)
    return lines


def best_lines():
    lines = text_lines()
    glyph = eva_to_unicode()
    for reading in READINGS:
        table = table_for(reading)
        ranked = sorted(((latin_runs("".join(strict(w, table) for w in ws)), k, ws) for k, ws in lines.items()), key=lambda r: -r[0][0])
        words = Counter(w for (_, found), _, _ in ranked for w in found)
        print(f"\n== {reading}: spaces ignored, Latin words of {RUN_SHORTEST}+ letters: {words.total()} finds, "
              f"{sum(r[0][0] for r in ranked)} letters\n  commonest: {' '.join(f'{w} {n}x' for w, n in words.most_common(30))}\n"
              f"  longest: {' '.join(sorted(words, key=len, reverse=True)[:20])}")
        for (covered, found), (folio, line), ws in ranked[:BEST]:
            print(f"  {folio}.{line} {covered} letters: {' '.join(found)}\n     {''.join(''.join(glyph.get(s, s) for s in GLYPH.findall(w)) + ' ' for w in ws)}\n"
                  f"     {' '.join(ws)}\n     {' '.join(strict(w, table) for w in ws)}")
    counts = Counter(t.word for t in tokens())
    for reading, scribal in (("shift", False), ("shift", True), ("own", False)):
        table = table_for(reading)
        print(f"\n== {reading}, loose{', y = con-/-us' if scribal else ''}: commonest words")
        for word, n in counts.most_common(60):
            print(f"  {''.join(glyph.get(s, s) for s in word)} {word:9} {n:4} {strict(word, table):8} {' '.join(loose(word, table, scribal)[:6]).lower()}")


def shuffled_table(rng, shift=0):
    return ring_table(shift, rng.sample(LINES, len(LINES)))


def chance():
    counts = Counter(t.word for t in tokens())
    common = dict(counts.most_common(400))
    lines = ["".join(units(" ".join(ws))) for ws in list(text_lines().values())[::8]]
    measures = {
        "tokens of the 400 commonest words that can be read loosely": lambda t: sum(n for w, n in common.items() if loose(w, t)),
        "the same with y = con-/-us": lambda t: sum(n for w, n in common.items() if loose(w, t, True)),
        "tokens that are a Latin word of 3+ letters as they stand": lambda t: sum(n for w, n in counts.items() if len(s := strict(w, t)) > 2 and s in lexicon()),
        "letters in Latin words of 4+ letters, spaces ignored, every 8th line": lambda t: sum(latin_runs("".join(t.get(s, "?")[0] for s in GLYPH.findall(line) if s != " "))[0] for line in lines),
    }
    rng = random.Random(SEED)
    shuffles = [shuffled_table(rng) for _ in range(SHUFFLES)]
    for name, measure in measures.items():
        luck = sorted(measure(t) for t in shuffles)
        print(f"{name} (of {sum(common.values())} / {counts.total()} tokens)")
        for reading in ("shift", "own"):
            value = measure(table_for(reading))
            print(f"  {reading:6} {value:6}   shuffled rings: middle {luck[len(luck) // 2]}, best {luck[-1]}; "
                  f"{sum(x >= value for x in luck)} of {SHUFFLES} do as well")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--best", action="store_true")
    parser.add_argument("--chance", action="store_true")
    options = parser.parse_args()
    best_lines() if options.best else chance() if options.chance else passages()


if __name__ == "__main__":
    main()
