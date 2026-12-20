#!/usr/bin/env python3
"""Numbering patterns: where in the text do f57v alphabet signs follow each other in ring order (o l d r v x …)?
Streams: isolated single glyphs per page (in reading order), first glyphs of successive words in a line,
first glyphs of successive labels per page. A run = consecutive ring successors; compared with shuffles of the
same stream. f57v itself is excluded (it is the ring)."""
import random
from collections import defaultdict
from voynich_corpus import GLYPH, tokens

RING = ["o", "l", "d", "r", "v", "x", "k", "m", "p", "@169;", "t", "r", "@170;", "i", "n", "y", "c", "@172;"]
VARIANTS = {"f": "p"}  # copies 1–2 of the ring have f where 3–4 have p
EXCLUDED_FOLIOS = {"f57v"}
MIN_RUN = 3
SHUFFLES = 200
SHOWN = 25

SUCCESSORS = defaultdict(set)
for i, sign in enumerate(RING):
    SUCCESSORS[sign].add(RING[(i + 1) % len(RING)])


def first_glyph(word):
    glyphs = GLYPH.findall(word)
    return VARIANTS.get(glyphs[0], glyphs[0]) if glyphs else None


def streams():
    """(name, folio, [(glyph, locus-line)]) for each stream kind."""
    isolated, word_starts, labels = defaultdict(list), defaultdict(list), defaultdict(list)
    for t in tokens():
        if t.folio in EXCLUDED_FOLIOS:
            continue
        g = first_glyph(t.word)
        if g is None:
            continue
        where = f"{t.folio}.{t.line}"
        if len(GLYPH.findall(t.word)) == 1:
            isolated[t.folio].append((g, where))
        word_starts[where].append((g, where))
        if t.locus == "L":
            labels[t.folio].append((g, where))
    for name, table in (("isolated", isolated), ("word-start", word_starts), ("label", labels)):
        for key, seq in table.items():
            yield name, key, seq


def runs(seq):
    found, start = [], 0
    for i in range(1, len(seq) + 1):
        if i == len(seq) or seq[i][0] not in SUCCESSORS[seq[i - 1][0]]:
            if i - start >= MIN_RUN:
                found.append(seq[start:i])
            start = i
    return found


def main():
    observed, expected, examples = defaultdict(int), defaultdict(float), defaultdict(list)
    for name, key, seq in streams():
        for run in runs(seq):
            observed[name] += 1
            examples[name].append(run)
        glyphs = [g for g, _ in seq]
        for _ in range(SHUFFLES):
            random.shuffle(glyphs)
            expected[name] += len(runs([(g, "") for g in glyphs])) / SHUFFLES
    for name in observed.keys() | expected.keys():
        print(f"{name:10} runs ≥{MIN_RUN}: observed {observed[name]}, shuffled {expected[name]:.1f}")
        for run in sorted(examples[name], key=len, reverse=True)[:SHOWN]:
            print("   ", " ".join(g for g, _ in run), "  @", run[0][1], "…", run[-1][1])


if __name__ == "__main__":
    main()
