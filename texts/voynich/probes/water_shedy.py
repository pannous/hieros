#!/usr/bin/env python3
"""shedy (shey, sheey …) = 水 "water"? (user 2026-12-22: "maybe it appears in places where it's specifically significant")
1  水 in all dialect tables: onset, ending
2  bath pages: distance of every word of the running text to the nearest painted water (word boxes and photographs of the local viewer).
   Control: words shuffled within their page and place in the line (first, middle, last); all other common words for comparison
3  bath pages: share of the page painted as water against the frequency of the word
4  zodiac: water signs (Cancer, Scorpio, Pisces) against the others
5  water in Chinese medical texts: frequency, neighbours, doubling, against shedy
usage: PYTHONPATH=. python3 water_shedy.py"""
import json
import re
from collections import Counter, defaultdict

import cv2
import numpy as np
from PIL import Image

from bath_homophones import TEXTS
from chinese_varieties import FOLDER, readings
from entropy_languages import HAN, body
from voynich_corpus import tokens

VIEWER = FOLDER.parents[2] / "voynichviewer" / "data"
WATER = "水"
WORDS = ["shedy", "shey", "sheey", "sheedy", "shy", "chedy", "chey", "qol", "ol", "qokedy", "qokeedy", "qokain", "qokaiin", "qokal", "daiin", "dal", "dar", "qokeey", "lchedy", "qoky"]
FAMILY = {"shey", "sheey", "shedy", "sheedy"}
SCALE = 600  # pixel height for the paint masks
MIN_SPOT = 60  # pixels of a painted patch at that height
SHUFFLES = 2000
NEAR = 0.03  # of the page height
MIN_COUNT = 40
SIGNS = {"f70v2": "Pisces", "f70v1": "Aries", "f71r": "Aries", "f71v": "Taurus", "f72r1": "Taurus", "f72r2": "Gemini", "f72r3": "Cancer", "f72v3": "Leo", "f72v2": "Virgo",
         "f72v1": "Libra", "f73r": "Scorpio", "f73v": "Sagittarius"}
WATER_SIGNS = {"Pisces", "Cancer", "Scorpio"}


def dialects():
    sounds = Counter()
    for table in sorted(FOLDER.glob("*.tsv")):
        try:
            if s := readings(table.name).get(WATER):
                sounds[s] += 1
        except (ValueError, UnicodeDecodeError, IndexError):
            continue
    n = sounds.total()
    group = lambda pattern: f"{sum(c for s, c in sounds.items() if re.search(pattern, s)) / n:.0%}"
    print(f"1  水 in {n} dialect tables: starts with s/sh {group('^[sɕʂʃθɬ]')}, f/p {group('^[fɸp]')}, x/h {group('^[xhχ]')}, ts {group('^t')};  "
          f"ends in -i or -e {group('[iɪeɛᴇəɿʅjy]$')}, -u/-o/-a {group('[uoɔɑaɯʯʮ]$')}, nasal {group('[mnŋ]$')}, stop {group('[ptkʔ]$')}")
    print("   commonest:", "  ".join(f"{s} {c}" for s, c in sounds.most_common(24)))


def painted(page):
    """masks of blue and of green paint, height scaled to SCALE"""
    image = Image.open(VIEWER / "panels" / f"{page}_l.jpg").convert("RGB")
    size = round(image.width * SCALE / image.height), SCALE
    lab = np.asarray(image.resize(size).convert("LAB"))
    light, (red, yellow) = lab[..., 0], np.moveaxis(lab[..., 1:].astype(np.int8), 2, 0)  # parchment: red +4…+6, yellow +10…+12
    red, yellow = (cv2.blur(x.astype(float), (3, 3)) for x in (red, yellow))
    ok = (light > 70) & (light < 215)
    blue = ok & (yellow <= 3) & (red <= 3)
    masks = {"blue": blue, "green": ok & ~blue & (red <= -2)}
    masks["water"] = masks["blue"] | masks["green"]
    for name, mask in masks.items():
        _, spots = cv2.connectedComponents(mask.astype(np.uint8))
        sizes = np.bincount(spots.ravel())
        sizes[0] = 0
        masks[name] = sizes[spots] >= MIN_SPOT
    return masks


def boxes(page):
    loci = json.loads((VIEWER / "text" / "pages" / f"{page}.json").read_text())["loci"]
    for line, k, x, y, w, h, *_ in json.loads((VIEWER / "text" / "boxes" / f"{page}.json").read_text())["words"]:
        words = loci[line]["c"].split(".")
        if k < len(words):
            place = "first" if k == 0 else "last" if k == len(words) - 1 else "middle"
            yield words[k], loci[line]["t"][0], place, x + w / 2, y + h / 2


def spearman(x, y):
    ranks = [[np.mean([u < v for u in a]) + np.mean([u == v for u in a]) / 2 for v in a] for a in (x, y)]
    return np.corrcoef(*ranks)[0, 1]


def near_water():
    pages = sorted({t.folio for t in tokens() if t.I == "B"})
    rows, paint, frequency = [], {}, {}
    for page in pages:
        masks = painted(page)
        paint[page] = {name: m.mean() for name, m in masks.items()}
        listed = list(boxes(page))
        frequency[page] = Counter(w for w, kind, *_ in listed if kind == "P")
        far = {name: cv2.distanceTransform((~m).astype(np.uint8), cv2.DIST_L2, 5) / SCALE if m.any() else None for name, m in masks.items()}
        height, width = masks["blue"].shape
        for word, kind, place, x, y in listed:
            at = min(int(y / 1000 * height), height - 1), min(int(x / 1000 * width), width - 1)
            rows.append((page, place, kind, word, *(f[at] if f is not None else np.nan for f in far.values())))
    print("2  share of the page painted (blue, green):", "  ".join(f"{p} {v['blue']:.1%} {v['green']:.1%}" for p, v in paint.items()))
    text = [r for r in rows if r[2] == "P"]
    words = np.array([r[3] for r in text])
    strata = defaultdict(list)
    for i, r in enumerate(text):
        strata[r[0], r[1]].append(i)
    rng = np.random.default_rng(1)
    shuffles = []
    for _ in range(SHUFFLES):
        order = np.arange(len(text))
        for members in strata.values():
            order[members] = rng.permutation(members)
        shuffles.append(order)
    shuffles = np.array(shuffles)
    count = Counter(words)
    for k, colour in ((4, "blue"), (5, "green"), (6, "water")):
        close = np.array([r[k] < NEAR for r in text])  # nan compares false
        print(f"   {colour}: words within {NEAR:.0%} of the page height: {close.mean():.0%} of all")
        results = []
        for w in [w for w, n in count.items() if n >= MIN_COUNT] + ["shedy-family"]:
            here = np.isin(words, list(FAMILY)) if w == "shedy-family" else words == w
            real = close[here].sum()
            null = here[shuffles][:, close].sum(axis=1)
            results.append(((null >= real).mean(), w, real, null.mean(), here.sum()))
        results.sort()
        print("     ", "  ".join(f"{w} {a}/{b:.1f} (p {p:.3f})" for p, w, a, b, n in results))
    print("3  painted share against frequency over the pages (Spearman):")
    for colour in ("blue", "green", "water"):
        x = [paint[p][colour] for p in pages]
        cells = [(spearman(x, [sum(frequency[p][v] for v in (FAMILY if w == "family" else {w})) / frequency[p].total() for p in pages]), w) for w in [w for w in WORDS if count[w] >= MIN_COUNT] + ["family"]]
        print(f"   {colour:6}", "  ".join(f"{w} {r:+.2f}" for r, w in sorted(cells, reverse=True)))


def zodiac():
    print("4  zodiac, words of the family per sign (words on the page)")
    total, hits = Counter(), Counter()
    for t in tokens():
        if t.folio in SIGNS:
            total[SIGNS[t.folio]] += 1
            hits[SIGNS[t.folio]] += t.word in FAMILY
    print("  ", "  ".join(f"{s}{'*' if s in WATER_SIGNS else ''} {hits[s]}/{total[s]}" for s in dict.fromkeys(SIGNS.values())))
    rate = lambda signs: sum(hits[s] for s in signs) / sum(total[s] for s in signs)
    print(f"   water signs {rate(WATER_SIGNS):.1%}, others {rate(set(SIGNS.values()) - WATER_SIGNS):.1%}")


def in_chinese():
    print("5  水 in Chinese texts, per 1000 characters; before; after; doubled")
    for name, file in TEXTS.items():
        text = "".join(HAN.findall(body(file)))
        at = [m.start() for m in re.finditer(WATER, text)]
        print(f"   {name:6} {1000 * len(at) / len(text):5.1f}  before {Counter(text[i - 1] for i in at if i).most_common(8)}  after {Counter(text[i + 1] for i in at if i + 1 < len(text)).most_common(8)}  水水 {text.count(WATER * 2)}")
    lines = defaultdict(list)
    for t in tokens():
        if t.locus == "P":
            lines[t.folio, t.line, t.I, t.L].append(t.word)
    print("   shedy family per 1000 words, doubled (family member next to family member) and expected")
    for (i, l) in (("B", "B"), ("S", "B"), ("H", "B"), ("T", "B"), ("H", "A"), ("P", "A")):
        chosen = [line for key, line in lines.items() if key[2:] == (i, l)]
        n = sum(map(len, chosen))
        f = sum(w in FAMILY for line in chosen for w in line)
        doubled = sum(a in FAMILY and b in FAMILY for line in chosen for a, b in zip(line, line[1:]))
        print(f"   {i} {l}: {1000 * f / n:5.1f} (shedy {1000 * sum(w == 'shedy' for line in chosen for w in line) / n:.1f})  doubled {doubled}, expected {(f / n) ** 2 * (n - len(chosen)):.1f}")


if __name__ == "__main__":
    dialects()
    near_water()
    zodiac()
    in_chinese()
