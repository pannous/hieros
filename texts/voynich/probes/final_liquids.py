#!/usr/bin/env python3
"""Dialects that pronounce the old final -t as -r or -l (user 2026-12-22: a dialect, not a spelling habit)
Old -t words: characters with -t in the Tang table. Lists tables where at least MIN_SHARE of them end in -r/-l.
usage: PYTHONPATH=. python3 final_liquids.py"""
from multiprocessing import Pool

from chinese_varieties import CORE, readings, tables
from dialect_statistics import MEDICAL
from entropy_languages import han

MIN_SHARE, MIN_WORDS = 0.3, 60
EXAMPLES = "月日一八七不"
LIQUIDS = "rlɹɻɾɭʎ"


def liquid_share(table):
    tang, known = readings(CORE["Tang"]), readings(table)
    old_t = [c for c in set(han(MEDICAL)) if tang.get(c, "").endswith("t") and c in known]
    old_n = [c for c in set(han(MEDICAL)) if tang.get(c, "").endswith("n") and c in known]
    share = lambda group: sum(known[c][-1] in LIQUIDS for c in group) / max(len(group), 1)
    text = [known[c] for c in han(MEDICAL)[:12_000] if c in known]
    return (table, len(old_t), share(old_t), share(old_n),
            sum(s[-1] in LIQUIDS for s in text) / max(len(text), 1), [known.get(c, "–") for c in EXAMPLES])


def main():
    with Pool(6) as pool:
        rows = [r for r in pool.map(liquid_share, tables(), chunksize=10) if r[1] >= MIN_WORDS]
    found = sorted((r for r in rows if r[2] >= MIN_SHARE and r[3] < 0.1), key=lambda r: -r[2])
    print(f"{len(found)} of {len(rows)} tables; share of old -t words in -r/-l | of all syllables of the text | {' '.join(EXAMPLES)}")
    for table, _, share, _, everywhere, examples in found:
        print(f"{table.removesuffix('.tsv')[:32]:34} {share:4.0%} {everywhere:6.1%}  {' '.join(examples)}")


if __name__ == "__main__":
    main()
