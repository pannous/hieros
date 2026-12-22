#!/usr/bin/env python3
"""shedy read with its nasal (s/sh + e/i/a + ŋ/n): which Chinese words of that sound belong to bathing, and which Voynich words keep company with shedy? (user 2026-12-22)
1  characters of that sound in at least MIN_DIALECTS of the six dialects: how much more frequent within WINDOW characters of a bath word than elsewhere
2  neighbours of shedy against its own section, and against chedy (same rhyme, other onset)
usage: PYTHONPATH=. python3 shedy_partners.py"""
import re
from collections import Counter, defaultdict

from bath_homophones import TEXTS
from entropy_languages import HAN, body
from homonyms import dialects, glosses, glyphs, heard
from voynich_corpus import tokens

BATH_WORDS, WINDOW, MIN_DIALECTS, MIN_COUNT, MIN_NEAR, MIN_PAIR = "浴沐洗澡", 8, 3, 30, 4, 5
SOUND = re.compile("s[iuy]?[eia]+[ŋn]")
SHEDY, CHEDY = {"shedy", "sheedy"}, {"chedy", "cheedy"}


def chinese():
    varieties, meaning = dialects(), glosses()
    fits = Counter(c for sounds in varieties.values() for c, s in sounds.items() if SOUND.fullmatch(heard(s)))
    near, everywhere = Counter(), Counter()
    for file in TEXTS.values():
        text = "".join(HAN.findall(body(file)))
        everywhere.update(text)
        close = {j for m in re.finditer(f"[{BATH_WORDS}]", text) for j in range(m.start() - WINDOW, m.end() + WINDOW) if 0 <= j < len(text)}
        near.update(text[j] for j in close)
    scale = near.total() / everywhere.total()
    chosen = [c for c, n in fits.items() if n >= MIN_DIALECTS and everywhere[c] >= MIN_COUNT]
    print(f"1  {len(chosen)} characters sound like shedy; share of all characters {sum(everywhere[c] for c in chosen) / everywhere.total():.1%}, near bath words {sum(near[c] for c in chosen) / near.total():.1%}")
    for c in sorted((c for c in chosen if near[c] >= MIN_NEAR), key=lambda c: -near[c] / everywhere[c])[:16]:
        print(f"   {c} {meaning.get(c)}: near {near[c]}, expected {everywhere[c] * scale:.1f}; dialects {fits[c]}:", " ".join(sounds.get(c, "-") for sounds in varieties.values()))


def voynich():
    lines = defaultdict(list)
    for t in tokens():
        if t.locus == "P" and t.L == "B":
            lines[t.folio, t.line, t.I].append(t.word)
    for side, step in (("before", -1), ("after", 1)):
        seen, expected = {"shedy": Counter(), "chedy": Counter()}, {"shedy": Counter(), "chedy": Counter()}
        for section in {k[2] for k in lines}:
            chosen = [l for k, l in lines.items() if k[2] == section]
            count = Counter(w for l in chosen for w in l)
            for name, family in (("shedy", SHEDY), ("chedy", CHEDY)):
                found = Counter(l[i + step] for l in chosen for i, w in enumerate(l) if w in family and 0 <= i + step < len(l))
                seen[name] += found
                for w, n in count.items():
                    expected[name][w] += found.total() * n / count.total()
        ranked = sorted((w for w, n in seen["shedy"].items() if n >= MIN_PAIR), key=lambda w: -seen["shedy"][w] / expected["shedy"][w])
        print(f"2  {side} shedy: seen/expected [the same for chedy]")
        for w in ranked[:14]:
            print(f"   {w} {glyphs(w)} {seen['shedy'][w]}/{expected['shedy'][w]:.1f}  [{seen['chedy'][w]}/{expected['chedy'][w]:.1f}]")


if __name__ == "__main__":
    chinese()
    voynich()
