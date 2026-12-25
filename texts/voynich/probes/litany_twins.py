#!/usr/bin/env python3
"""Magic name litanies and Lull's letter table: do they give equal words and near twins side by side, as the Voynich lines do,
and does the likeness fade with distance (each word made from the one before) or stay level (a pool)?
Ars notoria (Latin and English text of 1657) and Liber Juratus from esotericarchives.com, saved as text in data/litanies: every run of at least
RUN single words set off by punctuation is one line. Lull: the full table of the Ars generalis, 84 columns of 20 cells, read down the columns."""
import random
import re
import sys
from itertools import combinations
from pathlib import Path

from recipe_repetition import near_twins
from repeat_pool import SEED, rates, stirred_rates, timm_sample
from voynich_corpus import tokens

LITANIES = Path(__file__).parent / "data/litanies"
RUN, SHOWN, LULL_LETTERS, DISTANCES = 10, 25, "bcdefghik", (1, 2, 3, 4, 5, 6)
SINGLE_WORDS = re.compile(r"(?:[A-Za-zęæœ]{3,}\s*[,.;:]\s*){%d,}" % RUN)
MARKS = re.compile(r"\[[^\]]*\]|[|*]|-\|\s*")
PLAIN = {"god", "lord", "holy", "deus", "dominus", "amen", "sanctus", "and", "the"}


def litanies(name):
    text = MARKS.sub("", (LITANIES / name).read_text().replace("-| ", ""))
    runs = [[w.lower() for w in re.findall(r"[A-Za-zęæœ]+", run)] for run in SINGLE_WORDS.findall(text)]
    return [[w for w in run if w not in PLAIN] for run in runs]


def lull_table():
    """each column: all 20 triples from three letters of figure A and the same three of figure T; t stands before the letters of T"""
    columns = []
    for letters in combinations(LULL_LETTERS, 3):
        cells = combinations([("a", x) for x in letters] + [("t", x) for x in letters], 3)
        columns.append(["".join(x for f, x in c if f == "a") + ("t" + "".join(x for f, x in c if f == "t") if any(f == "t" for f, _ in c) else "")
                        for c in cells])
    return columns


def voynich_lines():
    lines = {}
    for t in tokens():
        if t.locus == "P":
            lines.setdefault((t.folio, t.line), []).append(t.word)
    return list(lines.values())


def twins_at(runs, distance):
    pairs = [pair for run in runs for pair in zip(run, run[distance:])]
    return 100 * sum(near_twins(a, b) for a, b in pairs) / len(pairs)


def main():
    rng = random.Random(SEED)
    texts = {"Voynich": voynich_lines(), "Timm's sample": timm_sample()[1], "Ars notoria": litanies("notoria.txt"), "Liber Juratus": litanies("juratus.txt"), "Lull's table": lull_table()}
    print(f"{'':15}{'runs':>6}{'words':>7}{'different':>11}   equal neighbours % / near twins %: real order, stirred in run, stirred everywhere")
    for name, runs in texts.items():
        words = [w for run in runs for w in run]
        cells = [rates(words), stirred_rates(runs, rng), stirred_rates([words], rng)]
        print(f"{name:15}{len(runs):6}{len(words):7}{len(set(words)):11}   " + "   ".join(f"{a:5.2f} / {b:5.2f}" for a, b in cells))
    print(f"\nnear twins % by distance inside a run or line\n{'':15}" + "".join(f"{d:7}" for d in DISTANCES))
    for name, runs in texts.items():
        print(f"{name:15}" + "".join(f"{twins_at(runs, d):7.2f}" for d in DISTANCES))
    for name in ("Ars notoria", "Liber Juratus", "Lull's table"):
        print(f"\n{name}, longest runs:")
        for run in sorted(texts[name], key=len, reverse=True)[:4]:
            print("  " + " ".join(run[:SHOWN]))


if __name__ == "__main__":
    sys.exit(main())
