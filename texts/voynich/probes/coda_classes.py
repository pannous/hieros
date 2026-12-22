#!/usr/bin/env python3
"""Do dialects that keep the final stops (-p -t -k) come closer to Voynich? (user 2026-12-22)
Dialect tables grouped by their final stops in the medical text; distance as in dialect_statistics.py at 5 % misspelling,
the parts of the distance for Japanese, and the key-fit bits per group from key_fit_sweep-style fits on a sample.
usage: PYTHONPATH=. python3 coda_classes.py [WORKERS]
       PYTHONPATH=. python3 coda_classes.py endings   final stops and nasals per variety; where l and r stand in Voynich words"""
import random
import re
import sys
from collections import defaultdict
from multiprocessing import Pool

import numpy as np

import dialect_statistics as d
import key_fit as k
import key_fit_repeat as r
from chinese_varieties import CORE, readings, tables
from entropy_languages import han

RATE = 0.05
FIT_STEP = 5  # every n-th table also gets a key fit
STOPS = 0.03  # a class needs this share of syllables


def coda_class(table):
    raw = [readings(table)[c] for c in han(d.MEDICAL)[:8000] if readings(table).get(c)]
    share = lambda ends: sum(bool(re.search(f"[{ends}]$", s)) for s in raw) / len(raw)
    if share("ptkbdg") > STOPS:
        return "-p -t -k kept" if min(share("pb"), share("td"), share("kg")) > 0.01 else "some of -p -t -k"
    return "only -ʔ" if share("ʔ") > STOPS else "no stops"


def task(item):
    table, voynich = item
    d.RATES = [RATE]
    rows = d.chinese_rows((table, table, d.MEDICAL, d.MIN_COVERAGE))
    if not rows:
        return None
    return coda_class(table), rows[0][1], r.sweep_fit((table, None, voynich))[1] if voynich else None


def endings():
    for label, table in {**CORE, "Beijing": "北京.tsv"}.items():
        raw = [readings(table)[c] for c in han(d.MEDICAL)[:12_000] if readings(table).get(c)]
        print(f"{label:24}" + ", ".join(f"{name} {sum(s[-1] in ends for s in raw) / len(raw):.1%}" for name, ends in
              (("-p", "pb"), ("-t", "td"), ("-k", "kg"), ("-ʔ", "ʔh"), ("-r -l", "rl"), ("nasal", "mnŋ"))))
    words = [k.UNITS.findall(w) for language in "AB" for w in d.voynich_words(language)]
    for sign in "lr":
        total = sum(w.count(sign) for w in words)
        start, end = (sum(len(w) > 1 and w[i] == sign for w in words) / total for i in (0, -1))
        print(f"{sign}: {total} times, start {start:.0%}, end {end:.0%}, middle or alone {1 - start - end:.0%}; "
              f"ends {sum(w[-1] == sign for w in words) / len(words):.1%} of all words")


def main():
    if "endings" in sys.argv:
        return endings()
    workers = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    halves = k.voynich_halves("letters")
    items = [(t, halves if i % FIT_STEP == 0 else None) for i, t in enumerate([*tables(), "db:mn", "db:ct"])]
    d.RATES = [RATE]
    names = ["Latin", "Turkish", "Finnish", "Basque", "Japanese", "Mongolian", "Tibetan"]
    with Pool(workers) as pool:
        found = [x for x in pool.imap_unordered(task, items, chunksize=4) if x]
        others = dict(zip(names, (rows[-1][1] for rows in pool.map(d.other_rows, names))))
    groups = defaultdict(list)
    for name, v, bits in found:
        groups[name].append((v, bits))
    chinese = np.array([v for _, v, _ in found])
    means = np.array([*others.values(), chinese.mean(axis=0)])
    spread = np.sqrt(means.var(axis=0) + chinese.var(axis=0) / len(means))
    for label, split in d.CUTS.items():
        for language in "AB":
            target = d.fingerprint([s for w in d.voynich_words(language) for s in split(w)], random.Random(d.SEED))
            distance = lambda v: np.sqrt((((np.array(v) - target) / spread) ** 2).mean())
            print(f"Voynich {language}, {label}: Japanese {distance(others['Japanese']):.2f}; " + ", ".join(
                f"{g} {np.median([distance(v) for v, _ in rows]):.2f}" for g, rows in sorted(groups.items())))
            for name, v in (("Japanese", others["Japanese"]), ("Chinese median", np.median(chinese, axis=0))):
                print(f"    {name:15} off by " + ", ".join(f"{m} {x:+.1f}" for m, x in zip(d.MEASURES, (v - np.array(target)) / spread)))
    print("\nkey fit, bits per unit (lower = better)")
    for g, rows in sorted(groups.items()):
        bits = [b for _, b in rows if b]
        print(f"{g:18} {len(rows):4} tables, {len(bits):3} fitted: median {np.median(bits):.3f}, best tenth {np.quantile(bits, .1):.3f}")


if __name__ == "__main__":
    main()
