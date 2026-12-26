#!/usr/bin/env python3
"""One Voynich word = one (or two) Latin syllables: front + opening + strokes + ending, each piece learned by heart.
Reads the text with keys made by hand (ring table, dot vowels, abbreviations), then searches the key that looks most Latin.
Checks of the search: Latin written in the same system with a random key (must be found again) and the text with stirred word order."""
import difflib
import html
import math
import random
import re
import sys
from collections import Counter
from multiprocessing import Pool

from ring_mapping import LATIN_TEXTS
from voynich_corpus import tokens

SYLLABLE = re.compile(r"(qo|o|y)?(c[ktpf]h|[ktpf][cs]h|[cs]h|[ktpfdslr])?(e{0,3}[ao]?)(dy|y|i*n|i*r|l|r|m|s|d)?")
MERGE = {"ksh": "kch", "tsh": "tch", "psh": "pch", "fch": "pch", "fsh": "pch", "cfh": "cph", "iiin": "iin", "iir": "ir", "iiir": "ir"}
FRONTS = ["qo", "o", "y"]
OPENINGS = ["", "k", "t", "p", "f", "ch", "sh", "cth", "ckh", "cph", "kch", "tch", "pch", "d", "s", "l", "r"]
STROKES = ["", "e", "ee", "eee", "a", "o", "ea", "eo", "eea", "eeo", "eeea", "eeeo"]
ENDINGS = ["", "y", "dy", "n", "in", "iin", "r", "ir", "l", "m", "s", "d"]
POOLS = [["", "ET", "IN", "CON", "NE", "A", "E", "I", "O"],
         ["", "B", "C", "D", "F", "G", "L", "M", "N", "P", "QU", "R", "S", "T", "U", "PR", "TR", "ST", "GR", "CR", "SP", "H"],
         ["A", "E", "I", "O", "U", "AE", "IA", "IO", "IU", "AU", "UI", "EU", ""],
         ["", "S", "M", "T", "R", "N", "NT", "L", "C", "X", "UM", "US", "UR", "BUS", "TUR", "B", "D"]]
PIECES = [FRONTS, OPENINGS, STROKES, ENDINGS]
FIT, HELD, STEPS, STARTS, SEED, SHOWN = 2500, 2500, 5000, 4, 1, 28
SAMPLES = [("f1r", 1), ("f3r", 1), ("f78r", 1), ("f103r", 1)]

RING_OPEN = {"": "", "k": "F", "t": "M", "p": "I", "f": "I", "ch": "S", "sh": "SC", "cth": "SM", "ckh": "SF", "cph": "SI",
             "kch": "FS", "tch": "MS", "pch": "IS", "d": "B", "s": "N", "l": "A", "r": "C"}
VOWEL_SHIFT = RING_OPEN | {"k": "E", "t": "T", "p": "P", "f": "PR", "cth": "ST", "ckh": "SE", "cph": "SP", "kch": "ES", "tch": "TS", "pch": "PS"}
DOTS = {"": "", "e": "I", "ee": "A", "eee": "E", "o": "O", "a": "U", "ea": "IU", "eo": "IO", "eea": "AU", "eeo": "AO", "eeea": "EU", "eeeo": "EO"}
SOUND = {"": "", "e": "E", "ee": "I", "eee": "IE", "o": "O", "a": "A", "ea": "EA", "eo": "EO", "eea": "IA", "eeo": "IO", "eeea": "IEA", "eeeo": "IEO"}
RING_END = {"": "", "y": "R", "dy": "BR", "n": "N", "in": "N", "iin": "M", "r": "C", "ir": "C", "l": "A", "m": "G", "s": "N", "d": "B"}
SCRIBE_END = {"": "", "y": "US", "dy": "BUS", "n": "N", "in": "N", "iin": "M", "r": "R", "ir": "R", "l": "L", "m": "M", "s": "S", "d": "D"}
SILENT, SPOKEN = dict.fromkeys(FRONTS, ""), {"qo": "CON", "o": "", "y": "CON"}
# h is Latin's 18th letter, a breathing mark written only joined: the bench adds H to what it holds (ch = H, cth = TH, ckh = CH, cph = PH)
ASPIRATE_OPEN = RING_OPEN | {"ch": "H", "sh": "SH", "cth": "TH", "ckh": "CH", "cph": "PH", "kch": "FH", "tch": "MH", "pch": "PH"}
HAND = {"ring openings, dot vowels, ring endings": [SILENT, RING_OPEN, DOTS, RING_END],
        "ring openings, dot vowels, y = -us, dy = -bus": [SILENT, RING_OPEN, DOTS, SCRIBE_END],
        "ring openings, e/i/a/o vowels, y = -us, dy = -bus": [SILENT, RING_OPEN, SOUND, SCRIBE_END],
        "same, y- and qo- = con-": [SPOKEN, RING_OPEN, SOUND, SCRIBE_END],
        "only vowels shifted (k = E), t = T, p = P": [SILENT, VOWEL_SHIFT, SOUND, SCRIBE_END],
        "benches = aspirates (ch = H, cth = TH, ckh = CH, cph = PH), y = -us": [SILENT, ASPIRATE_OPEN, SOUND, SCRIBE_END],
        "benches = aspirates, ring endings": [SILENT, ASPIRATE_OPEN, DOTS, RING_END]}


SILENT_END = dict.fromkeys(ENDINGS, "")
# night shift: front marks and endings are partly joining forms chosen by the neighbours, so read the body alone
BODY_KEYS = {"body only: ring openings, e/i/a/o vowels": [SILENT, RING_OPEN, SOUND, SILENT_END],
             "body only: ring openings, dot vowels": [SILENT, RING_OPEN, DOTS, SILENT_END],
             "body only: benches = aspirates, e/i/a/o vowels": [SILENT, ASPIRATE_OPEN, SOUND, SILENT_END],
             "body only: only vowels shifted (k = E)": [SILENT, VOWEL_SHIFT, SOUND, SILENT_END]}
BODY_LINES = 6


def bodies():
    """Read by eye only: the first lines of the sample pages through the body-only keys, word by word and run
    together (one Voynich word is not one Latin word)."""
    lines = {}
    for t in tokens():
        if t.locus == "P" and (parts := cut(t.word)):
            lines.setdefault((t.folio, t.line), []).append((t.word, parts))
    for name, key in BODY_KEYS.items():
        print(f"\n### {name}")
        for folio, _ in SAMPLES:
            for (page, number), line in [(k, v) for k, v in lines.items() if k[0] == folio][:BODY_LINES]:
                read = ["".join(sound(p, key) for p in parts) for _, parts in line]
                print(f"  {page}.{number:<3} {' '.join(r or '-' for r in read)}\n  {'':8}{''.join(read).lower()}")


# Isidore's 17 Latin letters in ring order (o = start/zero), and Augustus' recipe "pro a b": each stroke e or i written
# after a sign moves it one letter on, so a fluent scribe reaches the letters that have no sign of their own
ISIDORE_LATIN = "ABCDEFGILMNOPRSTU"
# Augustus shifted in the full alphabet of his day, so the shift may step over letters the ring has no sign for
FULL_LATIN = "ABCDEFGHIKLMNOPQRSTVXYZ".replace("V", "U")
RING_LETTERS = dict(zip(["l", "d", "r", "v", "x", "k", "m", "f", "t", "s", "@170;", "@171;", "y", "c", "@172;"],
                        "ABCDEFGIMNOPSTU")) | {"p": "I"}
STROKES_ON, STROKES_BACK, E_ON = {"e": 1, "i": 1}, {"e": -1, "i": -1}, {"e": 1}
GALLOWS_BACK = STROKES_BACK | {"k": -1, "t": -2, "p": -3, "f": -4}
STROKE_KEYS = {"strokes e and i shift the letter before; o = O, a = A, n = N, h and q silent": (STROKES_ON, False),
               "only e shifts; i = I": (E_ON, False),
               "e and i shift one letter back": (STROKES_BACK, False),
               "e and i shift the next letter, carried over word ends": (STROKES_ON, True),
               "e shifts the next letter, carried over; i = I": (E_ON, True),
               "e and i shift the next letter back, carried over": (STROKES_BACK, True),
               "same, gallows k t p f are shifts back by 1 2 3 4 too, word-initial o silent": (GALLOWS_BACK, True, "o"),
               "full 23-letter alphabet: e and i shift the letter before": (STROKES_ON, False, "", FULL_LATIN),
               "full alphabet: e and i shift the next letter, carried over": (STROKES_ON, True, "", FULL_LATIN),
               "full alphabet: e and i shift the next letter back, carried over": (STROKES_BACK, True, "", FULL_LATIN)}
STROKE_SIGNS = {"o": "O", "a": "A", "n": "N", "i": "I", "h": "", "q": ""}
GLYPH = re.compile(r"@\d+;|.")


def shifted(letter, steps, alphabet):
    if letter not in alphabet or not steps:
        return letter
    return alphabet[(alphabet.index(letter) + steps) % len(alphabet)]


def backwards(word):
    return "".join(GLYPH.findall(word)[::-1])


# how a fluent scribe might run the pen: plain, each word mirrored, every second word mirrored (boustrophedon by word),
# or the whole line from the right (the carried shift then runs from the line's end)
DIRECTIONS = {"forwards": lambda line: line,
              "each word backwards": lambda line: [backwards(w) for w in line],
              "every second word backwards": lambda line: [backwards(w) if i % 2 else w for i, w in enumerate(line)],
              "whole line from the right": lambda line: [backwards(w) for w in line[::-1]]}


def stroke_line(words, shifters, forward, alphabet):
    """Strokes shift the letter before them, or (forward) the next letter, a shift left at a word's end carrying over
    into the next word, as a scribe would hold it in mind while writing on."""
    read, pending = [], 0
    for word in words:
        letters = []
        for sign in GLYPH.findall(word):
            if sign in shifters:
                if forward:
                    pending += shifters[sign]
                elif letters:
                    letters[-1] = shifted(letters[-1], shifters[sign], alphabet)
            elif letter := RING_LETTERS.get(sign, STROKE_SIGNS.get(sign, "?")):
                letters.append(shifted(letter, pending, alphabet) if forward else letter)
                pending = 0 if forward and letter in alphabet else pending
        read.append("".join(letters))
    return read


def ending_key_line(words, direction, first_only=False):
    """Tabula along the ring: the last ring letter of the word before is the key; every ring letter of this word moves
    back (or on) by that key's place, like Augustus' shift but with the step set by the previous ending."""
    read, key = [], 0
    for word in words:
        letters = [RING_LETTERS.get(sign, STROKE_SIGNS.get(sign, "")) for sign in GLYPH.findall(word)]
        letters = [x for x in letters if x]
        moved = next((i for i, x in enumerate(letters) if x in ISIDORE_LATIN), len(letters)) if first_only else None
        read.append("".join(shifted(x, direction * key, ISIDORE_LATIN) if moved in (None, i) else x
                            for i, x in enumerate(letters)))
        key = next((ISIDORE_LATIN.index(x) + 1 for x in reversed(letters) if x in ISIDORE_LATIN), key)
    return read


# Cadmus' 17 Greek letters in Isidore's order, written in Latin: the ring may be Greek, not Latin
CADMUS_GREEK = "ABGDEZIKLMNOPRSTF"
CONSTANT_SHIFTS = (-2, -1, 1, 2)


def constant_shifts(lines):
    """Augustus undone: every ring sign stands for a letter a fixed number of places away, in Latin or Greek."""
    for alphabet, language in ((ISIDORE_LATIN, "Latin"), (CADMUS_GREEK, "Greek")):
        for steps in CONSTANT_SHIFTS:
            for pen in ("forwards", "whole line from the right"):
                print(f"\n### every ring letter {steps:+d} in Isidore's {language} 17, {pen}")
                for folio, _ in SAMPLES:
                    for (page, number), line in [(k, v) for k, v in lines.items() if k[0] == folio][:BODY_LINES]:
                        print(f"  {page}.{number:<3} " + " ".join("".join(
                            alphabet[(ISIDORE_LATIN.index(RING_LETTERS[x]) + steps) % 17] if x in RING_LETTERS
                            else STROKE_SIGNS.get(x, "").lower() for x in GLYPH.findall(w)) for w in DIRECTIONS[pen](line)))


# each ring sign spoken by its Latin letter name, so one sign gives a syllable (a rebus like "LMNO" for elemeno);
# a syllabic reading keeps the low sign entropy that rules out letters
LATIN_NAMES = dict(zip(ISIDORE_LATIN, ["a", "be", "ce", "de", "e", "ef", "ge", "i", "el", "em", "en", "o", "pe", "er",
                                       "es", "te", "u"]))

# one rule for "y = x" (back) and "d = e" (on): neighbours on the ring change places; the vowel signs o a e i stay as they are
GREEK_SYLLABLES = dict(zip(CADMUS_GREEK, ["al", "be", "ga", "de", "e", "ze", "io", "ka", "la", "mi", "ni", "o", "pi", "ro", "si", "ta", "fi"]))
SPOKEN_ALONE = {x: x.lower() for x in ISIDORE_LATIN}


def exchanged(first):
    """place -> place, with pairs starting at index first (0: 1-2, 3-4 ...; 1: 2-3, 4-5 ...)"""
    order = list(range(17))
    for i in range(first, 16, 2):
        order[i], order[i + 1] = order[i + 1], order[i]
    return order


def neighbours():
    """Read by eye only: neighbours exchanged, letters or first syllables of the Greek letter names."""
    lines = {}
    for t in tokens():
        if t.locus == "P":
            lines.setdefault((t.folio, t.line), []).append(t.word)
    orders = {"as they stand": list(range(17)), "pairs 1-2, 3-4 ...": exchanged(0), "pairs 2-3, 4-5 ...": exchanged(1),
              "one back": [(i - 1) % 17 for i in range(17)], "one on": [(i + 1) % 17 for i in range(17)]}
    for alphabet, spoken, what in ((ISIDORE_LATIN, SPOKEN_ALONE, "Latin letters"), (CADMUS_GREEK, SPOKEN_ALONE | {"K": "k", "Z": "z"}, "Greek letters"),
                                   (CADMUS_GREEK, GREEK_SYLLABLES, "first syllables of the Greek names")):
        for name, order in orders.items():
            if name == "as they stand" and spoken is not GREEK_SYLLABLES or name.startswith("one") and spoken is not GREEK_SYLLABLES:
                continue  # already read in constant_shifts
            for pen in ("forwards", "each word backwards"):
                print(f"\n### {what}, {name}, {pen}")
                for folio, _ in SAMPLES:
                    for (page, number), line in [(k, v) for k, v in lines.items() if k[0] == folio][:BODY_LINES]:
                        print(f"  {page}.{number:<3} " + " ".join("".join(
                            spoken[alphabet[order[ISIDORE_LATIN.index(RING_LETTERS[x])]]] if x in RING_LETTERS
                            else STROKE_SIGNS.get(x, x).lower() for x in GLYPH.findall(w)) for w in DIRECTIONS[pen](line)))


# a spell like "marix morix vix" keeps the ending and changes the front: the scribe copies a word and alters it, and the message is the change
MODELS = {"the word before": lambda line, above, i: line[i - 1] if i else None,
          "the word above": lambda line, above, i: above[i] if above and i < len(above) else None,
          "the most similar of the word before and the line above": lambda line, above, i: max(
              [*line[max(0, i - 1):i], *(above or [])], key=lambda w: difflib.SequenceMatcher(None, w, line[i], False).ratio(), default=None)}


def change(model, word):
    """(signs taken out, signs put in) when a word is made from its model; ch and sh count as one sign"""
    one = [GLYPH.findall(w.replace("ch", "C").replace("sh", "S")) for w in (model, word)]
    out, put = [], []
    for kind, a, b, c, d in difflib.SequenceMatcher(None, *one, False).get_opcodes():
        if kind != "equal":
            out += one[0][a:b]
            put += one[1][c:d]
    return out, put


def changes():
    """Read by eye: only what each word changes against its model, as ring letters or as steps along the ring; then how much one
    change tells about the next, beside the same words stirred within their lines."""
    lines = {}
    for t in tokens():
        if t.locus == "P" and t.word.isalpha():
            lines.setdefault((t.folio, t.line), []).append(t.word)
    letters = RING_LETTERS | {"o": "O", "a": "A", "n": "N", "i": "I", "e": "E", "C": "S", "S": "S", "q": "Q"}
    ways = {"signs put in": lambda out, put: "".join(letters.get(x, "") for x in put),
            "signs taken out": lambda out, put: "".join(letters.get(x, "") for x in out),
            "ring signs put in, one letter back": lambda out, put: "".join(shifted(RING_LETTERS[x], -1, ISIDORE_LATIN) for x in put if x in RING_LETTERS),
            "steps on the ring from old to new sign": lambda out, put: "".join(
                ISIDORE_LATIN[(ISIDORE_LATIN.index(RING_LETTERS[b]) - ISIDORE_LATIN.index(RING_LETTERS[a]) - 1) % 17]
                for a, b in zip([x for x in out if x in RING_LETTERS], [x for x in put if x in RING_LETTERS]))}

    def read(text, model, way):
        found, before = {}, (None, None)
        for (page, number), line in text.items():
            above = before[1] if before[0] == page else None
            pairs = [(model(line, above, i), w) for i, w in enumerate(line)]
            found[page, number] = [way(*change(m, w)) if m else "" for m, w in pairs]
            before = page, line
        return found

    def told(found):
        """bits a letter tells about the next one"""
        run = "".join("".join(line) for line in found.values())
        single, pairs = Counter(run), Counter(zip(run, run[1:]))
        return sum(n / len(run) * math.log2(n * len(run) / single[a] / single[b]) for (a, b), n in pairs.items()), len(run)

    rng = random.Random(SEED)
    stirred = {k: rng.sample(v, len(v)) for k, v in lines.items()}
    for source, model in MODELS.items():
        for name, way in ways.items():
            found = read(lines, model, way)
            (real, size), (chance, _) = told(found), told(read(stirred, model, way))
            print(f"\n### {name}, against {source}: {size} letters; one tells {real:.3f} bits about the next, stirred {chance:.3f}")
            for folio, _ in SAMPLES:
                for key in [k for k in lines if k[0] == folio][:BODY_LINES]:
                    print(f"  {key[0]}.{key[1]:<3} {' '.join(x or '-' for x in found[key])}")


def letter_names(lines):
    for steps in (0, -1, 1):
        for pen in ("forwards", "each word backwards", "whole line from the right"):
            print(f"\n### ring signs read as Latin letter names, shifted {steps:+d}, {pen}")
            for folio, _ in SAMPLES:
                for (page, number), line in [(k, v) for k, v in lines.items() if k[0] == folio][:BODY_LINES]:
                    print(f"  {page}.{number:<3} " + " ".join("".join(
                        LATIN_NAMES[ISIDORE_LATIN[(ISIDORE_LATIN.index(RING_LETTERS[x]) + steps) % 17]]
                        if x in RING_LETTERS else STROKE_SIGNS.get(x, "").lower() for x in GLYPH.findall(w))
                        for w in DIRECTIONS[pen](line)))


# the ring's Greek number values as the Arabic letters of the same value (abjad); o- = al-, qo- = wa-l- "and the"
ABJAD = dict(zip([*range(1, 10), *range(10, 100, 10), *range(100, 1001, 100)],
                 "ʾ b j d h w z ḥ ṭ y k l m n s ʿ f ṣ q r š t ṯ ḫ ḏ ḍ ẓ ġ".split()))
SIGN_VALUES = {"l": 1, "d": 2, "r": 3, "v": 4, "x": 5, "k": 7, "m": 10, "f": 20, "p": 20, "@169;": 30, "t": 40, "s": 50,
               "@170;": 70, "@171;": 80, "y": 100, "c": 200, "@172;": 300}
ARTICLES = (("qo", "wa-l-"), ("o", "al-"))
SKY_FOLIOS = ("f67", "f68", "f69", "f70", "f71", "f72", "f73")
# moon mansions and bright stars, consonants only, without the article
STAR_NAMES = {"dbrn": "Aldebaran", "ṯry": "Thurayya", "nṭḥ": "Nath", "hqʿ": "Haqʿa", "hnʿ": "Hanʿa", "ḏrʿ": "Dhiraʿ",
              "nṯr": "Nathra", "ṭrf": "Tarf", "jbh": "Jabha", "zbr": "Zubra", "ṣrf": "Sarfa", "ʿwʾ": "ʿAwwa", "smk": "Simak",
              "ġfr": "Ghafr", "zbn": "Zubana", "kll": "Iklil", "qlb": "Qalb", "šwl": "Shawla", "nʿm": "Naʿaim", "bld": "Balda",
              "sʿd": "Saʿd", "frġ": "Fargh", "ršʾ": "Risha", "bṭn": "Butayn", "šrṭn": "Sharatan", "rjl": "Rijl", "ġwl": "Ghul",
              "nsr": "Nasr", "ṭʾr": "Tair", "wqʿ": "Waqiʿ", "fkk": "Fakka", "ḏnb": "Dhanab", "frs": "Faras", "ʿyq": "ʿAyyuq",
              "šʿr": "Shiʿra", "shyl": "Suhail", "rdf": "Ridf", "rʾs": "Raʾs", "ḥwʾ": "Hawwa", "kf": "Kaff", "mnkb": "Mankib",
              "jnb": "Janb", "db": "Dubb", "qmr": "Qamar moon", "šms": "Shams sun", "njm": "Najm star", "brj": "Burj sign",
              "ḥml": "Hamal", "ṯwr": "Thawr", "jwzʾ": "Jawza", "srṭn": "Saratan", "ʾsd": "Asad", "mzn": "Mizan",
              "ʿqrb": "ʿAqrab", "qws": "Qaws", "jdy": "Jady", "dlw": "Dalw", "ḥwt": "Hut"}
RANDOM_KEYS = 1000


def abjad_shifted(steps):
    values = list(ABJAD)
    return {sign: ABJAD[values[(values.index(v) + steps) % len(values)]] for sign, v in SIGN_VALUES.items()}


def abjad_read(word, key, pen=lambda signs: signs):
    article, rest = next(((a, word[len(front):]) for front, a in ARTICLES if word.startswith(front) and len(word) > len(front)),
                         ("", word))
    return article, "".join(key.get(sign, "") for sign in pen(GLYPH.findall(rest)))


def abjad():
    """Read by eye: sky labels and sample lines; then star names hit, against the same letters dealt to the signs at random."""
    labels = [(t.folio, t.word) for t in tokens() if t.locus == "L" and t.folio.startswith(SKY_FOLIOS)]
    pens = {"forwards": lambda signs: signs, "backwards": lambda signs: signs[::-1]}
    rng = random.Random(SEED)
    for steps in (0, -1, 1):
        key = abjad_shifted(steps)
        for pen, turn in pens.items():
            def hits(k):
                return Counter((w, STAR_NAMES[r]) for _, w in labels if (r := abjad_read(w, k, turn)[1]) in STAR_NAMES)
            found = hits(key)
            letters, chance = list(key.values()), []
            for _ in range(RANDOM_KEYS):
                rng.shuffle(letters)
                chance.append(sum(hits(dict(zip(key, letters))).values()))
            print(f"\n### abjad, shifted {steps:+d}, {pen}: {sum(found.values())} of {len(labels)} sky labels are star names, "
                  f"random keys {sum(chance) / RANDOM_KEYS:.1f}, as many or more in {sum(c >= sum(found.values()) for c in chance) / RANDOM_KEYS:.0%}")
            print("  hits:", ", ".join(f"{w} = {name}" + (f" x{n}" if n > 1 else "") for (w, name), n in found.items()) or "none")
            for folio in dict.fromkeys(f for f, _ in labels):
                print(f"  {folio:6} " + " ".join("".join(abjad_read(w, key, turn)) for f, w in labels if f == folio)[:230])
            for folio, _ in SAMPLES:
                line = [t.word for t in tokens() if t.locus == "P" and t.folio == folio][:24]
                print(f"  {folio:6} text: " + " ".join("".join(abjad_read(w, key, turn)) or "-" for w in line))


def ending_keys(lines):
    for first_only, what in ((False, "this word"), (True, "only this word's first ring letter")):
        for direction, label in ((-1, "back"), (1, "on")):
            for pen, turn in DIRECTIONS.items():
                print(f"\n### previous word's last ring letter shifts {what} {label} by its place, {pen}")
                for folio, _ in SAMPLES:
                    for (page, number), line in [(k, v) for k, v in lines.items() if k[0] == folio][:BODY_LINES]:
                        print(f"  {page}.{number:<3} {' '.join(ending_key_line(turn(line), direction, first_only))}")


def strokes():
    """Read by eye only: sample lines with the strokes as next-letter shifts, forwards and with each word backwards."""
    lines = {}
    for t in tokens():
        if t.locus == "P":
            lines.setdefault((t.folio, t.line), []).append(t.word)
    for name, key in STROKE_KEYS.items():
        shifters, forward, silent_front, alphabet = key + ("", ISIDORE_LATIN)[len(key) - 2:]
        for direction, turn in DIRECTIONS.items():
            print(f"\n### {name}, {direction}")
            for folio, _ in SAMPLES:
                for (page, number), line in [(k, v) for k, v in lines.items() if k[0] == folio][:BODY_LINES]:
                    read = stroke_line([w.removeprefix(silent_front) for w in turn(line)], shifters, forward, alphabet)
                    print(f"  {page}.{number:<3} {' '.join(read)}\n  {'':8}{''.join(read).lower()}")
    ending_keys(lines)
    constant_shifts(lines)
    letter_names(lines)


def cut(word):
    """word -> [(front, opening, strokes, ending)], None if a sign is left over"""
    parts, at = [], 0
    while at < len(word):
        m = SYLLABLE.match(word, at)
        if m.end() == at:
            return None
        parts.append(tuple(MERGE.get(x or "", x or "") for x in m.groups()))
        at = m.end()
    return parts


def latin():
    text = " ".join(html.unescape(re.sub(r"<[^>]+>", " ", p.read_text(errors="replace"))) for p in LATIN_TEXTS.glob("*.html")).upper()
    return re.findall(r"[A-Z]+", text.replace("J", "I").replace("V", "U"))


LATIN_WORDS = latin()
RUN = "".join(LATIN_WORDS)
INTERPOLATION_WEIGHT = 50  # pseudo-counts given to the shorter context


def trigram_chance(run):
    """log2 chance of the third letter after the first two, learnt from one running text"""
    tri, bi, memo = Counter(zip(run, run[1:], run[2:])), Counter(zip(run, run[1:])), {}

    def chance(a, b, c):
        key = (a, b, c)
        if key not in memo:
            memo[key] = math.log2((tri[key] + 0.05) / (bi[a, b] + 1.2))
        return memo[key]
    return chance


def interpolated_chance(run, weight=INTERPOLATION_WEIGHT):
    """log2 chance of a unit after two others, falling back to the pair and the single unit when contexts are rare;
    unlike trigram_chance it never favours rare units, so it suits large unit sets such as syllables"""
    tri, bi, uni = Counter(zip(run, run[1:], run[2:])), Counter(zip(run, run[1:])), Counter(run)
    total, kinds, memo = len(run), len(uni), {}

    def chance(a, b, c):
        key = (a, b, c)
        if key not in memo:
            single = (uni[c] + 0.5) / (total + 0.5 * kinds)
            pair = (bi[b, c] + weight * single) / (uni[b] + weight)
            memo[key] = math.log2((tri[key] + weight * pair) / (bi[a, b] + weight))
        return memo[key]
    return chance


chance = trigram_chance(RUN)


def sound(part, key):
    return "".join([key[0].get(part[0], ""), key[1][part[1]], key[2][part[2]], key[3][part[3]]])


def score(parts, key):
    text = "".join(sound(p, key) for p in parts)
    return sum(map(chance, text, text[1:], text[2:])) / max(1, len(text) - 2) if len(text) > len(parts) else -99


def random_key(rng):
    return [dict(zip(piece, rng.sample(pool, len(piece)))) for piece, pool in zip(PIECES, POOLS)]


def search(job):
    name, seed, parts = job
    rng = random.Random(seed)
    fit, held = parts[:FIT], parts[FIT:FIT + HELD]
    key, now = random_key(rng), None
    now, best = score(fit, key), (-99, None)
    for step in range(STEPS):
        heat = 0.06 * (1 - step / STEPS) + 1e-4
        i = rng.choices(range(4), [1, 5, 3, 4])[0]
        piece, value = rng.choice(PIECES[i]), rng.choice(POOLS[i])
        table = dict(key[i])
        other = next((p for p, v in table.items() if v == value), None)
        if other is not None:
            table[other] = table[piece]
        table[piece] = value
        new = key[:i] + [table] + key[i + 1:]
        value = score(fit, new)
        if value > now or rng.random() < math.exp((value - now) / heat):
            key, now = new, value
        if now > best[0]:
            best = (now, key)
    return name, best[0], score(held, best[1]), best[1]


def latin_in_system(rng):
    """Latin cut into the same kind of syllables, written with a random key"""
    key = random_key(rng)
    back = [{v: k for k, v in table.items()} for table in key]
    opens, vowels, ends = (sorted((v for v in t if v), key=len, reverse=True) for t in back[1:])
    cutter = re.compile(f"({'|'.join(opens)})?({'|'.join(vowels)})(?:({'|'.join(ends)})(?![AEIOU]))?")
    return [("", back[1].get(o or "", ""), back[2][v], back[3].get(e or "", "")) for o, v, e in cutter.findall("".join(LATIN_WORDS[20000:32000]))], key


def main():
    rng = random.Random(SEED)
    lines, words = {}, []
    for t in tokens():
        if t.locus == "P" and (parts := cut(t.word)):
            words.append(parts)
            lines.setdefault((t.folio, t.line), []).append((t.word, parts))
    print(f"words cut into 1 / 2 / 3+ syllables: {[sum(len(w) == n for w in words) for n in (1, 2)]} {sum(len(w) > 2 for w in words)}")

    def show(key):
        for spot in SAMPLES:
            line = next(v for k, v in lines.items() if k[0] == spot[0])
            print(f"  {spot[0]:6}" + " ".join("".join(sound(p, key) for p in parts) or "-" for _, parts in line[:SHOWN]))

    print("  EVA:")
    for spot in SAMPLES:
        print(f"  {spot[0]:6}" + " ".join(w for w, _ in next(v for k, v in lines.items() if k[0] == spot[0])))
    text = [p for w in words for p in w]
    start = len(text) // 2
    real = latin_in_system(rng)
    print(f"\nreal Latin scores {score(real[0][:FIT], real[1]):.2f} (0 is best)")
    for name, key in HAND.items():
        print(f"\n### by hand: {name}: {score(text[start:start + FIT], key):.2f}")
        show(key)
    stirred = words[:]
    rng.shuffle(stirred)
    texts = {"Latin in this system": real[0], "Voynich": text[start:start + FIT + HELD],
             "Voynich backwards": text[start:start + FIT + HELD][::-1],
             "Voynich, words stirred": [p for w in stirred for p in w][:FIT + HELD],
             "Voynich, fronts silent": [("", *p[1:]) for p in text[start:start + FIT + HELD]]}
    with Pool(5) as pool:
        found = pool.map(search, [(n, SEED + s, t) for n, t in texts.items() for s in range(STARTS)], chunksize=1)
    for name in texts:
        tries = sorted((f for f in found if f[0] == name), key=lambda f: -f[1])
        _, fitted, held, key = tries[0]
        print(f"\n### searched: {name}: {fitted:.2f}, on unseen words {held:.2f}; all starts {[round(t[1], 2) for t in tries]}")
        if name.startswith("Latin"):
            right = [f"{sum(key[i][p] == real[1][i][p] for p in PIECES[i])}/{len(PIECES[i])}" for i in (1, 2, 3)]
            print("  pieces found again (openings, vowels, endings):", *right)
            print("  " + "".join(sound(p, key) for p in real[0][:60]))
        else:
            print("  " + "  ".join(f"{k or '-'}={v or '-'}" for table in key for k, v in table.items()))
            show(key)


if __name__ == "__main__":
    sys.exit(changes() if "--changes" in sys.argv else bodies() if "--bodies" in sys.argv else strokes() if "--strokes" in sys.argv else abjad() if "--abjad" in sys.argv else neighbours() if "--neighbours" in sys.argv else main())
