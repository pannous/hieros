#!/usr/bin/env python3
"""Final y as a weak nasal (ẽ, ĩ) instead of an open end? (user 2026-12-22)
1  天 東 星 宮 水 in all dialect tables: full nasal, nasalised vowel, none
2  share of nasal endings in Voynich if final -y (all, or only after ee / e / o …) counts as nasal, against the Chinese texts
usage: PYTHONPATH=. python3 weak_nasal.py"""
import re
import unicodedata
from collections import Counter

import chinese_varieties as cv
from bath_homophones import TEXTS
from entropy_languages import HAN, body
from homonyms import dialects
from voynich_corpus import tokens

CHARACTERS = "天先千星東宮水"
FULL = re.compile("[mnŋɲɳ]$")
MARK = "\u0303"


def tilde_kept(syllable):
    marked = unicodedata.normalize("NFD", syllable.strip().split(",")[0].split("/")[0].replace("'", "ʰ"))
    return cv.TONES.sub("", "".join(c for c in marked if c == MARK or not unicodedata.combining(c)).replace(MARK, "Q")).lower()


def in_dialects():
    cv.without_tone = tilde_kept
    cv.SYLLABLE = re.compile(r"^[^\W\d_]{1,9}$")
    kinds, forms = {c: Counter() for c in CHARACTERS}, Counter()
    for table in cv.tables():
        try:
            known = cv.table_readings(table)
        except (ValueError, UnicodeDecodeError, IndexError):
            continue
        for c in CHARACTERS:
            if s := known.get(c):
                kind = "nasalised vowel" if "q" in s else "full nasal" if FULL.search(s) else "no nasal"
                kinds[c][kind] += 1
                if c == "天":
                    forms[kind, s.replace("q", "~")] += 1
    print("1  dialect tables")
    for c, n in kinds.items():
        print(f"   {c} ({n.total()}): " + ", ".join(f"{k} {v / n.total():.0%}" for k, v in n.most_common()))
    for kind in ("nasalised vowel", "no nasal"):
        print(f"   天, {kind}: " + " ".join(f"{s} {n}" for (k, s), n in forms.most_common() if k == kind)[:230])


def share():
    words = [t.word for t in tokens() if re.fullmatch("[a-z]+", t.word)]
    n = len(words)
    now = {"-dy, -g": "(.*[^d])?dy|.*g", "-ain, -aiin …": ".*n", "-m": ".*m"}
    rate = lambda pattern: sum(bool(re.fullmatch(pattern, w)) for w in words) / n
    base = sum(rate(p) for p in now.values())
    print(f"2  Voynich words ending nasal by our key: {base:.1%} (" + ", ".join(f"{k} {rate(p):.1%}" for k, p in now.items()) + ")")
    for label, pattern in (("-eey", ".*eey"), ("-ey", ".*[^e]ey"), ("-hy, -ky, -ty … (y after a consonant)", ".*[^aeod]y"), ("-oy, -ay", ".*[ao]y"), ("y alone", "y"), ("every -y", ".*[^d]y|y")):
        extra = rate(pattern)
        print(f"   + {label}: {extra:.1%} → {base + extra:.1%}")
    varieties = dialects()
    for name, file in TEXTS.items():
        text = Counter(HAN.findall(body(file))) if len(HAN.findall(body(file))[0]) == 1 else Counter("".join(HAN.findall(body(file))))
        cells = []
        for v, sounds in varieties.items():
            known = sum(k for c, k in text.items() if c in sounds)
            cells.append(f"{v.split()[0]} {sum(k for c, k in text.items() if c in sounds and FULL.search(sounds[c])) / known:.0%}")
        print(f"   Chinese {name}: " + " ".join(cells))


if __name__ == "__main__":
    share()
    in_dialects()
