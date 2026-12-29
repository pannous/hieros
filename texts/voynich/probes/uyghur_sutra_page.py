#!/usr/bin/env python3
"""Running Chinese in Uyghur letters (Yuan-period sutras, probes/uyghur_sutras.txt: Kr IV 266 = Shōgaito, Gengo Kenkyu
Suppl. 1, p. 158-159, and the other Kyoto texts) against stretches of Voynich of the same length.
Undamaged words only, with the characters each word stands for (word breaks are the scribe's).
' = aleph, w = o/u, y = i/e or y, q/k = back/front k and g, nk = ng, c = ch; the dots on q and s are left out.
usage: PYTHONPATH=. python3 uyghur_sutra_page.py"""
import random
from pathlib import Path
from collections import Counter

import numpy as np

import table_coordinates as tc
from dialect_statistics import CUTS, MEDICAL, WHOLE, fingerprint, voynich_words
from entropy_languages import han
from key_fit import UNITS
from silk_road_scripts import spellings

SUTRAS = Path(__file__).with_name("uyghur_sutras.txt")  # typed off the Kyoto edition; holds the page above and more
NAMES = ["kinds", "used once", "top-10 share", "length", "length spread", "h1-h2", "h2", None, "same twice", "near-same neighbour"]
WINDOWS = 400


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
    tokens = [t for line in SUTRAS.read_text().splitlines() if not line.startswith("#") for t in line.split()]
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


if __name__ == "__main__":
    main()
