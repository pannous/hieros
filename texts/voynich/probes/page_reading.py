#!/usr/bin/env python3
"""One page that reads as Chinese? (user 2026-12-26: "the best thing would be one page where much of the content makes sense in
a Chinese reading") Every page is scored alone with one key fixed for the whole book: bits per syllable the syllable before saves
under a model of real Chinese texts written with that key (sequence_fit.py). Luck: the same readings dealt to the characters at
random, which also may keep their best page and best dialect. The best pages are then written out in characters, to be read by eye.
"marks_off": the front marks qo-, o-, y- taken off every word first, as joint marks set by the word before (user's choice, 2026-12-28).
usage: PYTHONPATH=. python3 page_reading.py [marks_off] > page_reading[_marks_off].out"""
import math
import random
import re
import sys
from collections import Counter, defaultdict

from freq_candidates import TESTED_NAMES, character_classes, setup, voynich_classes
from sequence_fit import MIN_CLASS_COUNT, OLD_VARIETIES, Model, encoded, shuffled, text_runs
from read_aloud import O_SOUND, is_foreign, syllable_split
from sound_similarity import ours
from voynich_corpus import tokens

GENRES = ("medical", "all")
MIN_PAIRS, DEALS, SEED = 40, 30, 1
SHOWN_PAGES, SHOWN_LINES = 3, 8
FRONT_MARK = re.compile(r"^(qo|o|y)(?=[a-z])")


def page_lines(vocabulary):
    """page → lines of syllables; an unreadable word breaks the line"""
    pages, last = defaultdict(list), None
    for t in tokens():
        if t.locus != "P":
            continue
        word = FRONT_MARK.sub("", t.word) if "marks_off" in sys.argv else t.word
        readable = re.fullmatch("[a-z]+", word) and not is_foreign(word)
        syllables = [s.strip("·") for _, s in syllable_split(word) if s != O_SOUND and not s.startswith("(") and ours(s)] if readable else []
        if (t.folio, t.line) != last or not syllables or any(s not in vocabulary for s in syllables):
            pages[t.folio].append([])
        if all(s in vocabulary for s in syllables):
            pages[t.folio][-1] += syllables
        last = t.folio, t.line
    return {p: [run for run in lines if run] for p, lines in pages.items()}


def characters(line, choices, singles, pairs):
    """the most likely characters for a line of syllables (bigram path); □ = a syllable no character of the texts has"""
    if not line:
        return ""
    gap = next((i for i, s in enumerate(line) if not choices[s]), None)
    if gap is not None:
        return characters(line[:gap], choices, singles, pairs) + "□" + characters(line[gap + 1:], choices, singles, pairs)
    best = {c: (math.log(singles[c]), c) for c in choices[line[0]]}
    for s in line[1:]:
        best = {c: max((score + math.log((pairs[path[-1], c] + singles[c] / singles.total() * 5) / (singles[path[-1]] + 5)), path + c)
                       for score, path in best.values()) for c in choices[s]}
    return max(best.values())[1]


def main():
    _, sounds, *_ = setup()
    counts = voynich_classes()
    vocabulary = {s for s, n in counts.items() if n >= MIN_CLASS_COUNT}
    ordered = sorted(vocabulary, key=lambda s: -counts[s])
    pages = page_lines(vocabulary)
    page_pairs = {p: [pair for run in runs for pair in zip(run, run[1:])] for p, runs in pages.items()}
    page_pairs = {p: pairs for p, pairs in page_pairs.items() if len(pairs) >= MIN_PAIRS}
    rng = random.Random(SEED)
    for genre in GENRES:
        runs = [r for half in text_runs(genre) for r in half]
        known = {c for r in runs for c in r} & set(sounds)
        maps = {v: character_classes(v, sounds, known, ordered) for v in OLD_VARIETIES}

        def gains(mapping):
            model = Model(encoded(runs, mapping), vocabulary)
            return {p: model.gain(pairs) for p, pairs in page_pairs.items()}

        real = {v: gains(m) for v, m in maps.items()}
        dealt = {v: [gains(shuffled(m, rng)) for _ in range(DEALS)] for v, m in maps.items()}

        def lead(v, p, value, left_out=None):
            own = [d[p] for i, d in enumerate(dealt[v]) if i != left_out]  # a dealt key is not measured against itself
            mean = sum(own) / len(own)
            return (value - mean) / ((sum((x - mean) ** 2 for x in own) / (len(own) - 1)) ** .5 or 1e-9)

        table = sorted(((lead(v, p, g), v, p) for v in maps for p, g in real[v].items()), reverse=True)
        luck = sorted((max(lead(v, p, dealt[v][i][p], i) for v in maps for p in page_pairs) for i in range(DEALS)), reverse=True)
        print(f"\n## {genre} texts, {len(page_pairs)} pages: best leads over luck (in spreads)")
        print("  real key:  " + ", ".join(f"{z:.1f} {p} {TESTED_NAMES[v]}" for z, v, p in table[:8]))
        print("  dealt keys, best page of each: " + ", ".join(f"{z:.1f}" for z in luck[:10]))
        singles, pairs = Counter(c for r in runs for c in r), Counter(q for r in runs for q in zip(r, r[1:]))
        shown = []
        for z, v, p in table:
            if p in shown:
                continue
            shown.append(p)
            choices = defaultdict(list)
            for c, s in maps[v].items():
                choices[s].append(c)
            print(f"\n  {p}, {TESTED_NAMES[v]}")
            for line in [r for r in pages[p] if len(r) > 3][:SHOWN_LINES]:
                print(f"    {characters(line, choices, singles, pairs)}   {' '.join(line)}")
            if len(shown) == SHOWN_PAGES:
                break


if __name__ == "__main__":
    main()
