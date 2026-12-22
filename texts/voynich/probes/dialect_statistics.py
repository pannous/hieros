#!/usr/bin/env python3
"""Statistics without any key: which language, spelled how sloppily, has the syllable patterns of the Voynich text?
(user 2026-12-22: "various assumptions about sloppy spellings and forgotten dialects"; long Voynich words are split)

Every text is a sequence of syllables, each syllable a sequence of sounds or signs:
  Chinese     a medical classic (黃帝內經) in every dialect table of chinese_varieties.py, sounds a European would not
              keep apart merged; the core varieties also with a novel (紅樓夢)
  others      Latin, Turkish, Finnish, Basque, Japanese, Mongolian cut at the vowels, Tibetan at its own marks
  Voynich     A and B, cut in three ways (CUTS): by our reading, written in signs or in our sounds, or, free of
              our reading, by the same vowel rule as the other languages with a e i o y as vowels
Every text but Voynich is misspelled at all RATES (exchange, drop, double) and keeps its best one.
Distance = root mean square difference over MEASURES, each in standard deviations over all languages (each language
weighs the same, all Chinese together = one language); 0 = same statistics. Whole words stand below as controls.

usage: PYTHONPATH=. python3 dialect_statistics.py [WORKERS]"""
import random
import re
import sys
from collections import Counter, defaultdict
from multiprocessing import Pool

import numpy as np

import key_fit
import table_coordinates as tc
from chinese_varieties import CORE, HISTORICAL, european_ear, readings, respelled, tables
from entropy_languages import CHINESE, han, mongolian, tibetan
from voynich_corpus import tokens

SEED = 1
WORDS = 4_000
MEDICAL, NOVEL = "neijing.txt", CHINESE["紅樓夢"]
MIN_COVERAGE, MIN_SYLLABLES = 0.85, 150  # a dialect table must cover the text and be a real syllabary
CORE_COVERAGE = 0.75  # the historical tables are smaller
MIN_FIRST, MIN_LAST = 10, 5  # different first and last sounds; fewer = the table was misread
RATES = [0, 0.02, 0.05, 0.1, 0.15, 0.3]
MEASURES = ["kinds", "used once", "top-10 share", "length", "length spread", "h1-h2", "h2", "start-end",
            "same twice", "near-same neighbour"]
WHOLE = {"Latin": lambda: tc.alphabetic_words("Latin"), "Turkish": lambda: tc.file_words("turkish.txt"),
         "Finnish": lambda: tc.file_words("finnish.txt"), "Basque": lambda: tc.file_words("basque.txt"),
         "Japanese": lambda: tc.file_words("japanese_romaji.txt"),
         "Mongolian": lambda: [list(w) for w in "".join(mongolian()).split()],
         "Arabic": lambda: tc.alphabetic_words("Arabic"), "Hebrew": lambda: tc.alphabetic_words("Hebrew")}
UNCUT = ["Arabic", "Hebrew"]  # written without vowels: no syllables to cut
CUT_VOWELS = "aeiouyäöüıаэиоуөүыяеёюй"
SHOWN = 15
WHOLE_WORDS = " (whole words)"


def vowel_cut(units, vowels):
    """consonants + vowels + the consonants no following vowel needs (one consonant goes to the next syllable)"""
    kinds = "".join("v" if u in vowels else "c" for u in units)
    ends = [m.end() for m in re.finditer(r"c*v+(?:c+$|c(?=c))?", kinds)] or [len(units)]
    return [units[a:b] for a, b in zip([0, *ends], ends)]


def reading_cut(word):
    """(signs, our sounds) of each syllable of a Voynich word, cut by our reading; o-/qo- are syllables of their own"""
    pieces, onset = [], []
    for unit in key_fit.voynich_word(word, "syllables"):
        if unit == key_fit.BOUNDARY:
            pieces.append(onset)
            onset = []
        else:
            onset += list(unit[1:]) if unit.startswith(key_fit.RIME_MARK) else [unit.rstrip(key_fit.ARTICLE_MARK)]
    lengths = [len("".join(piece)) for piece in pieces[:-1]]  # a rhyme word (uaŋ …) only ends a word
    starts = np.cumsum([0, *lengths])
    signs = [key_fit.UNITS.findall(word[a:b]) for a, b in zip(starts, [*starts[1:], len(word)])]
    return list(zip(signs, pieces))


CUTS = {"our cut, signs": lambda word: [signs for signs, _ in reading_cut(word)],
        "our cut, our sounds": lambda word: [sounds for _, sounds in reading_cut(word)],
        "vowel cut, signs": lambda word: vowel_cut(key_fit.UNITS.findall(word), {"a", "e", "ee", "eee", "eo", "o", "y", "i"})}


def voynich_words(language):
    return [word for t in tokens() if t.L == language
            if re.fullmatch("[a-z]+", word := t.word.translate(key_fit.VARIANT_SIGNS))]


def one_edit_apart(a, b):
    if a == b or abs(len(a) - len(b)) > 1:
        return False
    i = 0
    while i < min(len(a), len(b)) and a[i] == b[i]:
        i += 1
    return a[i + 1:] == b[i + 1:] or a[i + 1:] == b[i:] or a[i:] == b[i + 1:]


def fingerprint(words, rng):
    words = [tuple(w) for w in words[:WORDS]]
    counts = Counter(words)
    lengths = np.array([len(w) for w in words])
    stream = [c for w in words for c in (*w, " ")]
    single, pairs = Counter(stream), Counter(zip(stream, stream[1:]))
    h1 = tc.entropy(single)
    h2 = tc.entropy(pairs) - h1
    neighbours = list(zip(words, words[1:]))
    return [len(counts), sum(n == 1 for n in counts.values()) / len(counts),
            sum(n for _, n in counts.most_common(10)) / len(words), lengths.mean(), lengths.std(), h1 - h2, h2,
            tc.measures(words, 1, rng, WORDS)[1], sum(a == b for a, b in neighbours) / len(neighbours),
            sum(one_edit_apart(a, b) for a, b in neighbours) / len(neighbours)]


def misspelled(label, syllables):
    """(label, rate) and fingerprint at every rate"""
    rng = random.Random(SEED)
    syllables = [s for s in syllables if s][:WORDS]
    return [((label, rate), fingerprint(respelled(syllables, rate, rng), rng)) for rate in RATES]


def chinese_rows(task):
    label, table, text, coverage = task
    sounds, characters = readings(table), han(text)[:2 * WORDS]
    syllables = [european_ear(sounds[c]) for c in characters if c in sounds]
    kinds = set(filter(None, syllables))
    if (len(syllables) < coverage * len(characters) or len(kinds) < MIN_SYLLABLES
            or len({s[0] for s in kinds}) < MIN_FIRST or len({s[-1] for s in kinds}) < MIN_LAST):
        return []
    return misspelled(label, map(list, syllables))


def other_rows(name):
    if name == "Tibetan":
        return misspelled(name, [list(re.sub("[^a-z]", "", w)) for w in "".join(tibetan()).lower().split()])
    words = WHOLE[name]()[:WORDS]
    rows = misspelled(name + WHOLE_WORDS, words)
    return rows if name in UNCUT else rows + misspelled(name, [s for w in words for s in vowel_cut(w, CUT_VOWELS)])


def main():
    workers = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    named = [(label, table, MEDICAL, CORE_COVERAGE) for label, table in (CORE | HISTORICAL).items()]
    named += [(f"{label}, novel", table, NOVEL, CORE_COVERAGE) for label, table in CORE.items()]
    dialects = [(table, table, MEDICAL, MIN_COVERAGE) for table in tables()]
    with Pool(workers) as pool:
        others = [row for rows in pool.map(other_rows, [*WHOLE, "Tibetan"], chunksize=1) for row in rows]
        chinese = [row for rows in pool.map(chinese_rows, named, chunksize=1) for row in rows]
        dialects = [row for rows in pool.imap_unordered(chinese_rows, dialects, chunksize=8) for row in rows]
    print(f"{len(dialects) // len(RATES)} dialect tables usable; unusable among the named: "
          f"{[task[0] for task in named if task[0] not in {name for (name, _), _ in chinese}]}")
    cut_languages = defaultdict(list)
    for (name, _), v in others + chinese:
        if not name.endswith(WHOLE_WORDS) and name not in UNCUT:
            cut_languages[name if (name, 0) in {label for label, _ in others} else "Chinese"].append(v)
    # variance of an equal-weight mixture of the languages
    means = np.array([np.mean(v, axis=0) for v in cut_languages.values()])
    spread = np.sqrt(means.var(axis=0) + np.mean([np.var(v, axis=0) for v in cut_languages.values()], axis=0))
    targets = {f"{language}: {cut}": fingerprint([s for w in voynich_words(language) for s in split(w)], random.Random(SEED))
               for cut, split in CUTS.items() for language in "AB"}
    distance = lambda v, target: float(np.sqrt((((np.array(v) - target) / spread) ** 2).mean()))

    print("\nstatistics\n" + " " * 34 + " ".join(m[:8].rjust(8) for m in MEASURES))
    line = lambda label, v: print(f"{label[:33]:34}" + " ".join(f"{x:8.3f}" for x in v))
    for label, v in targets.items():
        line(f"Voynich {label}", v)
    for (name, rate), v in others + chinese:
        if rate in (0, 0.05) and not name.endswith(WHOLE_WORDS):
            line(f"{name}, {rate:.0%}", v)

    print("\ndistance at the best misspelling rate (rate in %)\n" + " " * 34 + "".join(t.rjust(24) for t in targets))
    def best(rows, target):
        by_name = defaultdict(list)
        for (name, rate), v in rows:
            by_name[name].append((distance(v, target), rate))
        return {name: min(found) for name, found in by_name.items()}
    table = {label: best(others + chinese, v) for label, v in targets.items()}
    dialect_table = {label: best(dialects, v) for label, v in targets.items()}
    cell = lambda found: f"{found[0]:17.2f} ({found[1] * 100:3.0f})"
    print(f"{'Chinese, median dialect':34}" + "".join(cell(np.median(list(d.values()), axis=0)) for d in dialect_table.values()))
    print(f"{'Chinese, best dialect':34}" + "".join(cell(min(d.values())) for d in dialect_table.values()))
    mean_distance = lambda name: np.mean([d[name][0] for d in table.values()])
    for name in sorted(table["A: our cut, signs"], key=mean_distance):
        print(f"{name[:33]:34}" + "".join(cell(d[name]) for d in table.values()))
    for label, found in dialect_table.items():
        print(f"\nclosest dialects to {label}: " + ", ".join(
            f"{name.removesuffix('.tsv')} {d:.2f}" for name, (d, _) in sorted(found.items(), key=lambda x: x[1])[:SHOWN]))


if __name__ == "__main__":
    main()
