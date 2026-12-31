#!/usr/bin/env python3
"""Magic name litanies and Lull's letter table: do they give equal words and near twins side by side, as the Voynich lines do,
and does the likeness fade with distance (each word made from the one before) or stay level (a pool)?
Liber Juratus from esotericarchives.com, saved as text in data/litanies: every run of at least RUN single words set off by punctuation is one line.
Ars notoria: the prayers of invented words that Liber Juratus takes over from it (Peterson's edited text, words set off by +), one prayer = one paragraph;
written to data/litanies/ars_notoria_prayers.txt, one prayer per line. Lull: the full table of the Ars generalis, 84 columns of 20 cells, read down the columns."""
import random
import re
import sys
from collections import Counter
from itertools import combinations
from math import log2
from pathlib import Path

from recipe_repetition import near_twins
from repeat_pool import SEED, rates, stirred_rates, timm_sample
from voynich_corpus import tokens

LITANIES = Path(__file__).parent / "data/litanies"
PRAYER_LINES, PRAYER_LENGTH, FAR = (1000, 1660), 20, 10  # lines of juratus.txt; shortest prayer; words this far apart share only the pool
RUN, SHOWN, LULL_LETTERS, DISTANCES = 10, 25, "bcdefghik", (1, 2, 3, 4, 5, 6)
SINGLE_WORDS = re.compile(r"(?:[A-Za-zęæœ]{3,}\s*[,.;:]\s*){%d,}" % RUN)
MARKS = re.compile(r"\[[^\]]*\]|[|*]|-\|\s*")
PLANT_HEADING, EDIT_LINK = re.compile(r"^##H .*$", re.M), "recensere"
SHAPE_WORDS, SHAPE_OUT, COMMON_ENDINGS, SHAPE_STIRS = (1200, 5000), Path(__file__).with_name("litany_twins_shape.out"), 12, 20
PLAIN = {"god", "lord", "holy", "deus", "dominus", "amen", "sanctus", "and", "the"}


def litanies(name):
    text = MARKS.sub("", (LITANIES / name).read_text().replace("-| ", ""))
    runs = [[w.lower() for w in re.findall(r"[A-Za-zęæœ]+", run)] for run in SINGLE_WORDS.findall(text)]
    return [[w for w in run if w not in PLAIN] for run in runs]


def prayers():
    """a segment between two + that holds more than one word is prose and is left out"""
    found = []
    for line in (LITANIES / "juratus.txt").read_text().splitlines()[slice(*PRAYER_LINES)]:
        segments = [re.findall(r"[a-zęæœ]+", part.lower()) for part in MARKS.sub("", line).replace("*", "").split("+")]
        words = [segment[0] for segment in segments if len(segment) == 1 and segment[0] not in PLAIN]
        if len(words) >= PRAYER_LENGTH:
            found.append(words)
    (LITANIES / "ars_notoria_prayers.txt").write_text("\n".join(" ".join(prayer) for prayer in found) + "\n")
    return found


def macer():
    """Macer Floridus, Latin herbal in verse (la.wikisource.org), one plant = one paragraph"""
    parts = PLANT_HEADING.split((LITANIES / "macer.txt").read_text())[1:]
    plants = [re.findall(r"[a-zë]+", part.lower()) for part in parts]
    return [words[1:] for words in plants if words[0] == EDIT_LINK]


def lull_table():
    """each column: all 20 triples from three letters of figure A and the same three of figure T; t stands before the letters of T"""
    columns = []
    for letters in combinations(LULL_LETTERS, 3):
        cells = combinations([("a", x) for x in letters] + [("t", x) for x in letters], 3)
        columns.append(["".join(x for f, x in c if f == "a") + ("t" + "".join(x for f, x in c if f == "t") if any(f == "t" for f, _ in c) else "")
                        for c in cells])
    return columns


def voynich(by_paragraph):
    groups, paragraph = {}, 0
    for t in tokens():
        if t.locus == "P":
            paragraph += t.para_start and t.line_pos in ("first", "only")
            groups.setdefault((t.folio, paragraph if by_paragraph else t.line), []).append(t.word)
    return list(groups.values())


def twins_at(runs, distance):
    pairs = [pair for run in runs for pair in zip(run, run[distance:])]
    return 100 * sum(near_twins(a, b) for a, b in pairs) / len(pairs)


def likeness(pairs):
    pairs = list(pairs)
    return tuple(100 * sum(test(a, b) for a, b in pairs) / len(pairs) for test in (str.__eq__, near_twins))


def pool_table(texts, rng):
    print(f"\npairs of words, equal % / near twins %: neighbours, {FAR} or more apart in the same paragraph, in different paragraphs")
    for name, groups in texts.items():
        words = [w for g in groups for w in g]
        far = (pair for g in groups for i in range(FAR, len(g)) for pair in zip(g, g[i:]))
        cells = likeness(p for g in groups for p in zip(g, g[1:])), likeness(far), likeness(zip(words, rng.sample(words, len(words))))
        print(f"{name:15}{len(groups):5} paragraphs   " + "   ".join(f"{a:5.2f} / {b:5.2f}" for a, b in cells))


def bits(pairs):
    """how much the first of a pair tells about the second, and how unsure the second is with and without it"""
    both, first, second, n = Counter(pairs), Counter(a for a, _ in pairs), Counter(b for _, b in pairs), len(pairs)
    alone = -sum(c / n * log2(c / n) for c in second.values())
    known = -sum(c / n * log2(c / first[a]) for (a, _), c in both.items())
    return alone - known, known


def shape():
    """word shape at equal length of text: how easy the signs are to guess, how few endings do the work, how far an ending chooses the next first sign"""
    from ring_syllables import LATIN_WORDS
    from seed_words import SIGN
    rng, lines = random.Random(SEED), {}
    for t in tokens():
        if t.locus == "P" and t.word.isalpha():
            lines.setdefault((t.L, t.folio, t.line), []).append(t.word)
    latin = [w.lower() for w in LATIN_WORDS]
    texts = {f"Voynich {language}": ([row for key, row in lines.items() if key[0] == language], SIGN.findall) for language in "AB"}
    texts |= {"Timm, text made by a rule": (timm_sample()[1], SIGN.findall), "names, Liber Juratus": (litanies("juratus.txt"), list), "invented prayers, Ars notoria": (prayers(), list),
              "Latin herbal, Macer": (macer(), list), "Latin Bible": ([latin[i:i + RUN] for i in range(0, len(latin), RUN)], list)}
    out = [f"{'text':32}{'words':>7}{'length':>8}{'h2':>6}{f'{COMMON_ENDINGS} endings':>12}{'link':>7}{'stirred':>9}{'same next':>11}"]
    for size in SHAPE_WORDS:
        for name, (rows, cut) in texts.items():
            taken, words = [], 0
            for row in rows:
                if words < size:
                    taken.append([cut(w) for w in row])
                    words += len(row)
            if words < size:
                continue
            flat = [w for row in taken for w in row]
            _, h2 = bits([pair for w in flat for pair in zip([" ", *w], [*w, " "])])
            endings = Counter("".join(w[-2:]) for w in flat)

            def link(some):
                return bits([(a[-1], b[0]) for row in some for a, b in zip(row, row[1:])])[0]
            stirred = sum(link([rng.sample(row, len(row)) for row in taken]) for _ in range(SHAPE_STIRS)) / SHAPE_STIRS
            joints = [(a, b) for row in taken for a, b in zip(row, row[1:])]
            out.append(f"{name:32}{len(flat):7}{sum(map(len, flat)) / len(flat):8.1f}{h2:6.2f}{sum(c for _, c in endings.most_common(COMMON_ENDINGS)) / len(flat):12.0%}{link(taken):7.2f}{stirred:9.2f}{sum(a == b for a, b in joints) / len(joints):11.2%}")
        out.append("")
    SHAPE_OUT.write_text("\n".join(out).rstrip() + "\n", encoding="utf8")
    print("\n".join(out))


def main():
    rng = random.Random(SEED)
    texts = {"Voynich": voynich(by_paragraph=False), "Timm's sample": timm_sample()[1], "Ars notoria": prayers(), "Liber Juratus": litanies("juratus.txt"), "Lull's table": lull_table()}
    print(f"{'':15}{'runs':>6}{'words':>7}{'different':>11}   equal neighbours % / near twins %: real order, stirred in run, stirred everywhere")
    for name, runs in texts.items():
        words = [w for run in runs for w in run]
        cells = [rates(words), stirred_rates(runs, rng), stirred_rates([words], rng)]
        print(f"{name:15}{len(runs):6}{len(words):7}{len(set(words)):11}   " + "   ".join(f"{a:5.2f} / {b:5.2f}" for a, b in cells))
    print(f"\nnear twins % by distance inside a run or line\n{'':15}" + "".join(f"{d:7}" for d in DISTANCES))
    for name, runs in texts.items():
        print(f"{name:15}" + "".join(f"{twins_at(runs, d):7.2f}" for d in DISTANCES))
    pool_table({"Voynich": voynich(by_paragraph=True), "Ars notoria": texts["Ars notoria"], "Liber Juratus": texts["Liber Juratus"],
                "Timm's pages": timm_sample()[2], "Macer": macer()}, rng)
    for name in ("Ars notoria", "Liber Juratus", "Lull's table"):
        print(f"\n{name}, longest runs:")
        for run in sorted(texts[name], key=len, reverse=True)[:4]:
            print("  " + " ".join(run[:SHOWN]))


if __name__ == "__main__":
    if "--shape" in sys.argv:
        sys.exit(shape())
    sys.exit(main())
