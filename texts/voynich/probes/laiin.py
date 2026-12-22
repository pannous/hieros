"""-laiin = lian, the Min sound of 年? Where words with this ending stand, with other endings as controls,
and what stands before it, against the words that come before 年 in a calendar."""
import re
from collections import Counter

import numpy as np

from homonyms import dialects, glyphs
from voynich_corpus import tokens
from year_spellings import CALENDAR_FOLIOS, collect, spellings

ENDINGS = "laiin raiin daiin taiin kaiin saiin lain rain lar ral lal rar ldy rdy ly ry lol lor".split()
ZODIAC = re.compile(r"f7(0v|1|2|3)")
BEFORE_YEAR = {"animals": "鼠牛虎兔龍蛇馬羊猴雞狗豬", "other": "今明去前每一二三四五六七八九十百千閏本新來豐"}

words = list(tokens())
groups = {"sky f67-f70r": lambda t: CALENDAR_FOLIOS.match(t.folio) and not ZODIAC.match(t.folio), "zodiac": lambda t: ZODIAC.match(t.folio),
          "zodiac labels": lambda t: ZODIAC.match(t.folio) and t.locus_type[0] == "L", "all labels": lambda t: t.locus_type[0] == "L", "other text": lambda t: not CALENDAR_FOLIOS.match(t.folio)}
part = {g: [t.word for t in words if f(t)] for g, f in groups.items()}
print("per 1000 words      " + "  ".join(f"{g} ({len(w)})" for g, w in part.items()))
for e in ENDINGS:
    hits = {g: sum(w.endswith(e) for w in ws) for g, ws in part.items()}
    print(f"-{e:6}{glyphs(e)}  " + "   ".join(f"{1000 * h / len(part[g]):5.1f} ({h})" for g, h in hits.items()))
print("\nlonger words only (something before the ending; without qo-, o- alone)")
for e in ENDINGS[:8]:
    print(f"-{e:6}" + "   ".join(f"{1000 * sum(w.endswith(e) and w[:-len(e)] not in ('', 'o', 'qo', 'y') for w in ws) / len(ws):5.1f}" for ws in part.values()))
everywhere = Counter(t.word for t in words)
print("\nevery -laiin word: " + ", ".join(f"{w} {n}" for w, n in everywhere.most_common() if w.endswith("laiin")))
print("\non the calendar pages, in order")
for t in words:
    if t.word.endswith("laiin") and CALENDAR_FOLIOS.match(t.folio):
        print(f"  {t.folio}.{t.line} {t.locus_type:3} {t.word} {glyphs(t.word)}")
print("\nwords that stand before 年 in Chinese")
varieties = dialects()
for label, characters in BEFORE_YEAR.items():
    for c in characters:
        print(f"  {c} " + " | ".join(v.get(c, "-") for v in varieties.values()))

print("\nfirst parts of the calendar -laiin words as animals (year of the …), against 12 random common characters")
random, sounds = np.random.default_rng(1), collect()
fits = {}  # character → {first part: share of dialect tables that would be spelled so}
stems = sorted({re.sub("^(qo|o|y)(?=[^aeiouy])", "", t.word[:-len("laiin")]) for t in words if t.word.endswith("laiin") and CALENDAR_FOLIOS.match(t.folio)} - {"", "o", "a"})
for c, forms in sounds.items():
    share = Counter()
    for form, n in forms.items():
        for s in spellings(form, {}) & set(stems):
            share[s] += n / sum(forms.values())
    fits[c] = share
animals = [c for c in BEFORE_YEAR["animals"] if c in fits]
for s in stems:
    print(f"  {s} {glyphs(s)}: " + ", ".join(f"{c} {fits[c][s]:.0%}" for c in sorted(animals, key=lambda c: -fits[c][s]) if fits[c][s] >= .05))
quality = lambda cs: sum(max(fits[c][s] for c in cs) for s in stems)
chance = [quality(random.choice(list(fits), len(animals), replace=False)) for _ in range(2000)]
print(f"  sum of best shares: animals {quality(animals):.2f}, random {np.mean(chance):.2f}, random at least as good {np.mean(np.array(chance) >= quality(animals)):.0%}; animals known: {''.join(animals)}")
