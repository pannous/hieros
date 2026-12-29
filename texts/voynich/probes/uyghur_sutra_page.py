#!/usr/bin/env python3
"""Running Chinese in Uyghur letters (Yuan-period sutras, probes/uyghur_sutras.txt: Kr IV 266 = Shōgaito, Gengo Kenkyu
Suppl. 1, p. 158-159, and the other Kyoto texts) against stretches of Voynich of the same length.
Undamaged words only, with the characters each word stands for (word breaks are the scribe's).
' = aleph, w = o/u, y = i/e or y, q/k = back/front k and g, nk = ng, c = ch; the dots on q and s are left out.
"eye" (user's choice 2026-12-29): Voynich lines spelt in Uyghur letters by a sign-to-letter guess and split into attested
syllable spellings, to be read by eye across neighbouring words, once with final -l/-r as the final vowel w (o/u: 23 % of the
sutra words end so, Voynich words almost never in o) and once as written. No score: substitution output is judged only by eye.
usage: PYTHONPATH=. python3 uyghur_sutra_page.py [eye]"""
import random
import re
import sys
import unicodedata
from collections import Counter

import numpy as np

import table_coordinates as tc
from dialect_statistics import CUTS, MEDICAL, WHOLE, fingerprint, voynich_words
from entropy_languages import han
from key_fit import UNITS
from homonyms import glyphs
from silk_road_scripts import NO_DOTS, spellings, sutra_tokens
from voynich_corpus import tokens

NAMES = ["kinds", "used once", "top-10 share", "length", "length spread", "h1-h2", "h2", None, "same twice", "near-same neighbour"]
WINDOWS = 400
EYE_PAGES, EYE_LINES, CHOICES_SHOWN = ("f1r", "f58r", "f103r", "f89v1"), 6, 2
# Voynich sign groups → Uyghur letters, tried longest first; ^ only at the start of a word, $ only at its end (theories/uyghur.md 4, 6, 7)
SIGN_TO_LETTER = {"^qo": "'w", "dy$": "nk", "iin": "n", "in": "n", "ckh": "k", "cth": "t", "cph": "p", "cfh": "p", "ch": "c",
                  "sh": "s", "o": "w", "a": "'", "y": "y", "e": "y", "i": "y", "d": "t", "k": "k", "t": "t", "p": "p", "f": "p",
                  "m": "m", "s": "s", "n": "n", "q": "q", "r": "r", "l": "l", "g": "q", "x": "s"}
FINAL_VOWEL = {"l$": "w", "r$": "w"}
# other sign keys tried by eye (user's choice 2026-12-29): each changes a few entries of SIGN_TO_LETTER
KEY_CHANGES = {"as written": {}, "final -l/-r = w": FINAL_VOWEL, "o = ', a = w": {"o": "'", "a": "w", "^qo": "q'"},
               "d = n": {"d": "n"}, "o = ', a = w, d = n": {"o": "'", "a": "w", "^qo": "q'", "d": "n"}}
UYGHUR_LETTERS = {"ALEPH": "'", "BETH": "v", "GIMEL-HETH": "q", "WAW": "w", "ZAYIN": "z", "FINAL HETH": "q", "YODH": "y",
                  "KAPH": "k", "LAMEDH": "l", "MEM": "m", "NUN": "n", "SAMEKH": "s", "PE": "p", "SADHE": "c", "RESH": "r",
                  "SHIN": "s", "TAW": "t", "LESH": "t"}
SAME_LETTER = str.maketrans("dv", "tp")  # Shōgaito's d and v are taw and beth


def summary(words):
    """the measures that mean something on so few words"""
    values = fingerprint(words, random.Random(1))
    starts = len({tuple(w[:2]) for w in words}) / len(words)
    return [v for v, name in zip(values, NAMES) if name] + [starts]


def joined_chinese(sizes, rng):
    """name → medical text in every spelling, its syllables joined into words as long as those of the page"""
    tables = spellings()
    text = [c for c in han(MEDICAL) if all(c in table for table in tables.values())]
    for name, table in tables.items():
        words, position = [], 0
        while position < len(text) - max(sizes):
            size = rng.choice(sizes)
            words.append([letter for c in text[position:position + size] for letter in rng.choice(table[c])])
            position += size
        yield f"{name[:20]}, joined", words


def main():
    tokens = sutra_tokens()
    words, characters = tokens[::2], tokens[1::2]
    per_word = np.bincount([len(c) for c in characters])[1:] / len(words)
    print(f"{len(words)} words, {sum(map(len, characters))} syllables; words of 1, 2, 3 … syllables: "
          + " ".join(f"{share:.0%}" for share in per_word))
    for language in "AB":
        for cut, split in CUTS.items():
            sizes = np.bincount([len(split(w)) for w in voynich_words(language)])[1:6]
            print(f"  Voynich {language}, {cut:20} " + " ".join(f"{n / sizes.sum():.0%}" for n in sizes))
    endings = Counter("nk" if w.endswith("nk") else w[-1] for w in words)
    print("endings of the sutras: " + "  ".join(f"-{e} {n / len(words):.0%}" for e, n in endings.most_common()))
    page = summary([list(w) for w in words])
    texts = {f"Voynich {l}": [UNITS.findall(w) for w in voynich_words(l)] for l in "AB"} | {n: list(map(list, f())) for n, f in WHOLE.items()}
    rows, rng = {}, random.Random(1)
    texts |= dict(joined_chinese([len(c) for c in characters], rng))
    for name, text in texts.items():
        starts = [rng.randrange(len(text) - len(words)) for _ in range(WINDOWS)]
        rows[name] = np.array([summary(text[s:s + len(words)]) for s in starts])
    spread = np.sqrt(np.mean([r.var(axis=0) for r in rows.values()], axis=0) + np.var([r.mean(axis=0) for r in rows.values()], axis=0))
    labels = [n for n in NAMES if n] + ["starts"]
    print(f"\nmeans over {WINDOWS} stretches of {len(words)} words; last column: distance from the Uyghur sutras\n" + " " * 29
          + " ".join(n[:8].rjust(8) for n in labels) + " distance")
    row = lambda name, v, d="": print(f"{name:29}" + " ".join(f"{x:8.3f}" for x in v) + f" {d}")
    row("Uyghur sutras", page)
    distance = lambda r: np.sqrt((((r.mean(axis=0) - page) / spread) ** 2).mean())
    for name, r in sorted(rows.items(), key=lambda item: distance(item[1])):
        row(name, r.mean(axis=0), f"{distance(r):8.2f}")



def latin(spelling):
    return "".join(UYGHUR_LETTERS[unicodedata.name(c).split("LETTER ")[-1]] for c in spelling)


def syllable_spellings():
    """Uyghur-letter spelling → characters: the attested table, then the single-character words of the sutras first"""
    table, sutra = {}, Counter()
    words = sutra_tokens()
    for spelling, characters in zip(words[::2], words[1::2]):
        sutra.update(characters)
        if len(characters) == 1:
            table.setdefault(spelling.translate(SAME_LETTER), []).append(characters)
    for character, forms in spellings()[NO_DOTS].items():
        for form in forms:
            table.setdefault(latin(form), []).append(character)
    return {s: sorted(set(c), key=lambda c: -sutra[c]) for s, c in table.items()}


def uyghur_letters(word, rules):
    out, position = "", 0
    while position < len(word):
        for key, letters in rules:
            sign = key.strip("^$")
            if (key[0] != "^" or position == 0) and word.startswith(sign, position) and (key[-1] != "$" or position + len(sign) == len(word)):
                out, position = out + letters, position + len(sign)
                break
        else:
            out, position = out + "?", position + 1
    return out


def split(letters, table):
    """fewest attested syllables that spell the letters, or None"""
    best = {0: []}
    for end in range(1, len(letters) + 1):
        options = [best[start] + [letters[start:end]] for start in range(end) if start in best and letters[start:end] in table]
        if options:
            best[end] = min(options, key=len)
    return best.get(len(letters))


def eye():
    table = syllable_spellings()
    order = lambda rules: sorted(rules.items(), key=lambda kv: (-len(kv[0].strip("^$")), -len(kv[0])))
    variants = {name: order(SIGN_TO_LETTER | change) for name, change in KEY_CHANGES.items()}
    shown = {name: [0, 0] for name in variants}
    words = [(t.folio, t.line, t.word) for t in tokens() if t.folio in EYE_PAGES and t.locus == "P" and re.fullmatch("[a-z]+", t.word)]
    for page in EYE_PAGES:
        numbers = sorted({n for f, n, _ in words if f == page})[:EYE_LINES]
        for number in numbers:
            line = [w for f, n, w in words if f == page and n == number]
            print(f"\n{page}.{number}  " + " ".join(line) + "\n" + " " * (len(page) + len(str(number)) + 3) + " ".join(map(glyphs, line)))
            for name, rules in variants.items():
                spelt = [uyghur_letters(w, rules) for w in line]
                read = []
                for letters in spelt:
                    pieces = split(letters, table)
                    read.append("".join("/".join(table[p][:CHOICES_SHOWN]) + "·" for p in pieces).rstrip("·") if pieces else "□")
                shown[name][0] += sum(r != "□" for r in read)
                shown[name][1] += len(read)
                print(f"  {name:20} " + " ".join(spelt) + "\n  " + " " * 21 + "  ".join(read))
    print("\nwords spelt in attested syllables: " + ", ".join(f"{name} {n} of {total}" for name, (n, total) in shown.items()))


if __name__ == "__main__":
    eye() if "eye" in sys.argv else main()
