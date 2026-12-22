#!/usr/bin/env python3
"""Statistics without any key: which Chinese dialect, spelled how sloppily, has the word patterns of the Voynich text?
(user 2026-12-22: "various assumptions about sloppy spellings and forgotten dialects")

A medical classic (黃帝內經) is spelled in every dialect table of chinese_varieties.py:
  exact   IPA, one sign per sound
  ear     sounds a European would not keep apart merged (EAR)
  ear r   the same, then every letter changed with probability r: exchanged for one of its class, dropped or doubled
with one or two syllables per word. Other languages (letters) with the same r stand beside. Measures, all blind to
what a sign means; distance = root mean square difference to the Voynich text, each measure in standard deviations
over all texts (0 = same statistics); nolen = the same without the two word-length measures.

usage: PYTHONPATH=. python3 dialect_statistics.py [WORKERS]
       PYTHONPATH=. python3 dialect_statistics.py split   kinds of syllables: long Voynich words cut by our reading"""
import random
import re
import sys
from collections import Counter, defaultdict
from multiprocessing import Pool

import numpy as np

import key_fit
import table_coordinates as tc
from chinese_varieties import CORE, european_ear, readings, respelled, tables
from entropy_languages import han, tibetan
from voynich_corpus import tokens

SEED = 1
WORDS = 4_000
TEXT = "neijing.txt"
MIN_COVERAGE, MIN_SYLLABLES = 0.85, 150  # a dialect table must cover the text and be a real syllabary
MIN_FIRST, MIN_LAST = 10, 5  # different first and last sounds; fewer = the table was misread
SETTINGS = [("exact", None, 1), ("ear", 0, 1), ("ear 0.15", 0.15, 1), ("ear 0.3", 0.3, 1), ("ear 0.5", 0.5, 1),
            ("ear", 0, 2), ("ear 0.15", 0.15, 2)]
MEASURES = ["kinds of words", "words used once", "top-10 share", "length", "length spread", "h1-h2", "h2", "start-end",
            "same word twice", "near-same neighbour"]
OTHERS = {"Latin": lambda: tc.alphabetic_words("Latin"), "Arabic": lambda: tc.alphabetic_words("Arabic"),
          "Hebrew": lambda: tc.alphabetic_words("Hebrew"), "Turkish": lambda: tc.file_words("turkish.txt"),
          "Finnish": lambda: tc.file_words("finnish.txt"), "Basque": lambda: tc.file_words("basque.txt"),
          "Japanese": lambda: tc.file_words("japanese_romaji.txt"), "Trithemius": lambda: tc.trithemius_words(132)}
# the control for "short words match": the same languages with every syllable written as a word
CUT = ["Latin", "Turkish", "Finnish", "Basque", "Japanese"]
SYLLABLE = re.compile(r"[^{v}]*[{v}]+(?:[^{v}]+$|[^{v}](?=[^{v}]))?".format(v="aeiouyäöüı"))


def cut_words(name):
    return [list(s) for w in OTHERS[name]() for s in SYLLABLE.findall("".join(w)) or ["".join(w)]]


OTHERS |= {f"{name} syllables": lambda name=name: cut_words(name) for name in CUT}
OTHERS["Tibetan syllables"] = lambda: [list(re.sub("[^a-z]", "", w)) for w in "".join(tibetan()).lower().split() if re.search("[a-z]", w)]
SHOWN = 15
SPLIT_RATES = [0, 0.02, 0.05, 0.1, 0.15]
NO_LENGTH = [i for i, m in enumerate(MEASURES) if not m.startswith("length")]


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


def dialect_rows(table):
    rng = random.Random(SEED)
    text = han(TEXT)[:3 * WORDS]
    sounds = readings(table)
    syllables = [sounds[c] for c in text if c in sounds]
    kinds = set(filter(None, syllables))
    if (len(syllables) < MIN_COVERAGE * len(text) or len(kinds) < MIN_SYLLABLES
            or len({s[0] for s in kinds}) < MIN_FIRST or len({s[-1] for s in kinds}) < MIN_LAST):
        return []
    rows = []
    for spelling, rate, size in SETTINGS:
        spelled = syllables if rate is None else list(map(european_ear, syllables))
        words = [list("".join(spelled[i:i + size])) for i in range(0, min(len(spelled), WORDS * size), size)]
        rows.append(((table, spelling, size), fingerprint(respelled([w for w in words if w], rate, rng), rng)))
    return rows


def other_rows(name):
    rng = random.Random(SEED)
    words = OTHERS[name]()
    return [((name, f"spelling {rate}", 0), fingerprint(respelled(words[:WORDS], rate, rng), rng)) for rate in (0, 0.15, 0.3)]


def kinds_line(label, words):
    counts = Counter(map(tuple, words[:WORDS]))
    print(f"{label:44} {len(counts):5} kinds, {sum(n == 1 for n in counts.values()) / len(counts):.0%} once, "
          f"top ten {sum(n for _, n in counts.most_common(10)) / WORDS:.0%}")


def split_counts():
    """kinds of units in WORDS units: Voynich whole and cut into syllables, core varieties at rising misspelling"""
    for language in "AB":
        words = [w for t in tokens() if t.L == language
                 if re.fullmatch("[a-z]+", w := t.word.translate(key_fit.VARIANT_SIGNS))]
        parts = [s for w in words for s in key_fit.whole_syllables(key_fit.voynich_word(w, "syllables"))]
        kinds_line(f"Voynich {language}, whole words", words)
        kinds_line(f"Voynich {language}, syllables", parts)
        kinds_line(f"Voynich {language}, syllables without o-/qo-", [s for s in parts if not s.endswith(key_fit.ARTICLE_MARK)])
    for name, table in CORE.items():
        sounds = readings(table)
        syllables = [list(european_ear(sounds[c])) for c in han(TEXT)[:3 * WORDS] if c in sounds]
        for rate in SPLIT_RATES:
            kinds_line(f"{name}, {rate:.0%} misspelled", respelled(syllables, rate, random.Random(SEED)))


def main():
    if sys.argv[1:] == ["split"]:
        return split_counts()
    workers = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    names = tables() + [t for t in CORE.values() if t.startswith("db:")]
    with Pool(workers) as pool:
        others = [row for rows in pool.map(other_rows, OTHERS) for row in rows]
        dialects = [row for rows in pool.imap_unordered(dialect_rows, names, chunksize=8) for row in rows]
    voynich = tc.voynich_words()
    by_language = defaultdict(list)
    for token, word in zip(tokens(), voynich):
        by_language[token.L].append(word)
    rng = random.Random(SEED)
    parts = {"Voynich A": fingerprint(by_language["A"], rng), "Voynich B": fingerprint(by_language["B"], rng)}
    target = np.mean(list(parts.values()), axis=0)
    rows = dialects + others
    values = np.array([v for _, v in rows])
    spread = values.std(axis=0)
    distance = lambda v, chosen=slice(None): float(np.sqrt((((np.array(v) - target) / spread)[chosen] ** 2).mean()))
    show = lambda label, v: print(f"{label[:58]:58} {distance(v):5.2f} {distance(v, NO_LENGTH):5.2f} " + " ".join(f"{x:8.3f}" for x in v))
    print(f"{len(dialects) // len(SETTINGS)} dialects of {len(names)} tables\n{'':58} dist. nolen " + " ".join(m[:8].rjust(8) for m in MEASURES))
    for name, v in parts.items():
        show(name, v)
    print("\nmedian dialect per setting (best and worst distance)")
    for spelling, _, size in SETTINGS:
        group = [v for (_, s, n), v in dialects if (s, n) == (spelling, size)]
        d = sorted(map(distance, group))
        show(f"{size} syllable(s), {spelling}  [{d[0]:.2f} … {d[-1]:.2f}]", np.median(group, axis=0))
    print("\nother languages")
    for (name, spelling, _), v in others:
        show(f"{name}, {spelling}", v)
    print("\nclosest dialects")
    for (name, spelling, size), v in sorted(dialects, key=lambda r: distance(r[1]))[:SHOWN]:
        show(f"{name.removesuffix('.tsv')} | {spelling} | {size}", v)
    print("\ncore varieties at their best setting")
    for label, table in CORE.items():
        mine = [r for r in dialects if r[0][0] == table]
        if mine:
            (_, spelling, size), v = min(mine, key=lambda r: distance(r[1]))
            show(f"{label} | {spelling} | {size}", v)


if __name__ == "__main__":
    main()
