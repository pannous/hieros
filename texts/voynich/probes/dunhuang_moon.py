#!/usr/bin/env python3
"""Two predictions of the Dunhuang spelling 月 ɦgwar 'moon, month' (2026-12-22), k = g, final r = old -t:
1  the text around a Moon holds a word k…ar (okar, ykar, okardy) more often than other astronomical captions
2  the 12 sector labels of f67r1 as months 'X月' end in -r (or -ry) more often than other radial lines
Both ideas came after seeing the labels; the chances below do not know that.
usage: PYTHONPATH=. python3 dunhuang_moon.py"""
import re
from collections import Counter, defaultdict
from math import comb

from voynich_corpus import tokens

MOON_RINGS = {("f68r1", 37), ("f68r2", 6), ("f68r3", 22)}
SUN_TEXTS = {("f68r1", 5), ("f68r1", 6), ("f68r1", 7), ("f68r2", 31)}
MONTHS = ("f67r1", range(8, 20))
KAR = re.compile(r"(qo|o|y)?c?kh?e*ar.*")
SKY = "AC"


def at_least(hits, n, p):
    return sum(comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(hits, n + 1))


def share(words, pattern):
    return sum(bool(pattern.fullmatch(w)) for w in words), len(words)


def main():
    lines = defaultdict(list)
    for t in tokens():
        if t.I in SKY and t.locus != "P":
            lines[t.folio, t.line, t.locus].append(t.word)
    places = {"Moon rings": [], "Sun texts": [], "other captions": []}
    for (folio, line, _), words in lines.items():
        place = "Moon rings" if (folio, line) in MOON_RINGS else "Sun texts" if (folio, line) in SUN_TEXTS else "other captions"
        places[place] += words
    for place, words in places.items():
        print(place, share(words, KAR), [w for w in words if KAR.fullmatch(w)][:20])
    base = share(places["other captions"], KAR)
    hits, n = share(places["Moon rings"], KAR)
    print(f"1  Moon rings {hits} of {n}, elsewhere {base[0] / base[1]:.1%}: chance {at_least(hits, n, base[0] / base[1]):.3f}")
    months = [w[-1] for (f, l, _), w in lines.items() if f == MONTHS[0] and l in MONTHS[1]]
    others = [w[-1] for (f, l, locus), w in lines.items() if locus == "R" and f != MONTHS[0]]
    labels = [w[-1] for (f, l, locus), w in lines.items() if locus == "L"]
    for name, ending in (("-r", re.compile(".*r")), ("-r, -ry", re.compile(".*ry?"))):
        m, o, l = share(months, ending), share(others, ending), share(labels, ending)
        print(f"2  {name}: months {m[0]} of {m[1]}; other radial lines {o[0]} of {o[1]} = {o[0] / o[1]:.0%}, chance {at_least(*m, o[0] / o[1]):.4f}; "
              f"sky labels {l[0]} of {l[1]} = {l[0] / l[1]:.0%}, chance {at_least(*m, l[0] / l[1]):.4f}")
    print("   by page, radial lines ending -r/-ry:", {f: f"{sum(x)}/{len(x)}" for f, x in _by_page(lines).items() if len(x) > 5})
    print("   last words of the months:", months)
    sections = defaultdict(Counter)
    for t in tokens():
        sections[t.I]["all"] += 1
        sections[t.I]["kar"] += bool(KAR.fullmatch(t.word))
        sections[t.I]["ykar"] += t.word.startswith("ykar")
    print("k…ar words by section:", {s: f"{c['kar'] / c['all']:.1%}" for s, c in sections.items()})


def _by_page(lines):
    pages = defaultdict(list)
    for (folio, _, locus), words in lines.items():
        if locus == "R":
            pages[folio].append(bool(re.fullmatch(".*ry?", words[-1])))
    return pages


if __name__ == "__main__":
    main()
