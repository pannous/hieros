"""Do the f57v ring and the f49v column count 1-8 with the sounds of our key? Slot 3 = d = n, and 三 is 'an' in some dialects (user 2026-12-22).
Control: all orders of the numbers. usage: PYTHONPATH=. python3 ring_numbers.py"""
import json
import re
from collections import Counter
from itertools import permutations

import numpy as np

import chinese_varieties as cv
from homonyms import DATA, glyphs
from weak_nasal import tilde_kept

CACHE = DATA / "number_sounds.json"
NUMBERS = "一二三四五六七八九"
LISTS = {
    "f57v ring": ["o", "l", "d", "r", "v", "x", "k", "m", "p"],  # slots 1-9; slot 9 is f or p
    "f57v ring without the rare x": ["o", "l", "d", "r", "v", "k", "m", "p"],
    "f49v column": ["o", "r", "y", "e", "v", "k", "s", "p"],  # Arabic 1-5 stand beside the first five
}
# sounds of our key as patterns (beliefs.md, read_aloud.py); v from the Latin u/v, x = variant of s
ONSET = {"o": "[øʔ0]?[ijyɪvw]", "l": "l|ɭ", "d": "[mnɲȵɳɱ]", "r": "[rɹɻɾʐʑzʒ]", "v": "[øʔ0]?[uvwʊ]", "x": "[sʂɕʃɬ]", "k": "[kgɡ]|t[sɕʂʃ]ʰ?|[cʨꭧ]", "m": "m", "p": "[pbfɸ]", "s": "[sʂɕʃɬ]|t[sɕʂʃ]|[ʨꭧ]", "e": "[sʂɕʃɬ]|t[sɕʂʃ]|[ʨꭧ]", "y": "(?!)"}
CODA = {"o": "i$", "l": "[lɭ]$", "d": "[nqm]$", "r": "[rɹɻɚɝɾ]$", "v": "[uʊ]$", "x": "s$", "k": "[kgɡ]$", "m": "m$", "p": "[pb]$", "s": "s$", "e": "s$", "y": "q$"}  # final y = weak nasal
SHOWN = 8


def collect():
    if CACHE.exists():
        return json.loads(CACHE.read_text())
    cv.without_tone, cv.SYLLABLE = tilde_kept, re.compile(r"^[^\W\d_]{1,9}$")
    out = {}
    for table in cv.tables():
        try:
            known = cv.table_readings(table)
        except (ValueError, UnicodeDecodeError, IndexError):
            continue
        if all(c in known for c in NUMBERS):
            out[str(getattr(table, "stem", table))] = [known[c] for c in NUMBERS]
    CACHE.write_text(json.dumps(out, ensure_ascii=False))
    return out


def fits(sound, sign, coda):
    return bool(re.match(ONSET[sign], sound) or coda and re.search(CODA[sign], sound))


def report(title, signs, tables, coda):
    """Share of tables fitting on the diagonal, against every other order of the same numbers"""
    n = len(signs)
    orders = np.array(list(permutations(range(n))))
    hit = np.array([[[fits(s, sign, coda) for s in numbers[:n]] for sign in signs] for numbers in tables.values()], dtype=np.int8)
    share, slots = hit.mean(axis=0), np.arange(n)
    print(f"\n## {title}, {'first or last sound' if coda else 'first sound only'}: share of tables where slot n fits number n")
    for i, sign in enumerate(signs):
        common = " ".join(f"{s} {c}" for s, c in Counter(v[i] for v in tables.values() if fits(v[i], sign, coda)).most_common(5))
        best = sorted(range(n), key=lambda j: -share[i, j])[:3]
        print(f"  {i + 1} {sign} {glyphs(sign)} {NUMBERS[i]} {share[i, i]:4.0%}  [{common}]  sign fits best: " + ", ".join(f"{NUMBERS[j]} {share[i, j]:.0%}" for j in best))
    chance = share[slots, orders].sum(axis=1)
    print(f"  sum {share.trace():.2f}, mean of all orders {chance.mean():.2f}, orders at least as good {np.mean(chance >= share.trace() - 1e-9):.1%}")
    per_table = hit[:, slots, slots].sum(axis=1)
    top = np.zeros(len(orders), dtype=np.int8)
    for one in np.unique(hit.reshape(len(hit), -1), axis=0):  # the best dialect, for every order
        np.maximum(top, one.reshape(n, n)[slots, orders].sum(axis=1), out=top)
    print(f"  best single dialect fits {per_table.max()} of {n}; other orders reach that in {np.mean(top >= per_table.max()):.1%}")
    names = list(tables)
    for k in np.argsort(-per_table, kind="stable")[:SHOWN]:
        print(f"    {per_table[k]}  {names[k]}: " + " ".join(tables[names[k]]))


def main():
    tables = collect()
    print(f"{len(tables)} tables with all nine numbers")
    for title, signs in LISTS.items():
        for coda in (False, True):
            report(title, signs, tables, coda)
    print("\n三 = an:")
    for name, numbers in tables.items():
        if re.fullmatch("[aɑɐæ]n", numbers[2]):
            print("  ", name, " ".join(numbers))


if __name__ == "__main__":
    main()
