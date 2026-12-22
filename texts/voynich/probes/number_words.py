"""Could ar, al, ain, aiin be numbers? Strokes, place before 'moon' and 'degree', order in a row, use as labels. (user 2026-12-22)"""
import re
from collections import Counter, defaultdict

import numpy as np

from homonyms import dialects
from voynich_corpus import tokens

STROKES = re.compile(r"(.*?)a(i*)([nrlm])$")
SMALL = re.compile(r"a(i*)([nrlm])$")
COUNTED = {"月 okar": {"okar", "qokar", "kar"}, "度 oteo": {"oteo", "oteeo", "qoteo"}, "天 oteey": {"oteey", "qoteey", "otey"}, "control chol": {"chol"}, "control chedy": {"chedy"}, "control daiin": {"daiin"}}
SHUFFLES, SEED = 1000, 1

words, lines = list(tokens()), defaultdict(list)
for t in words:
    lines[t.folio, t.line].append(t.word)
strokes, alone = Counter(), Counter()
for t in words:
    if m := STROKES.match(t.word):
        strokes[m[3], len(m[2])] += 1
        alone[m[3], len(m[2])] += not m[1]
print("i-strokes between a and the last sign: all words (standing alone)")
for last in "nrlm":
    print(f"  a…{last}: " + "  ".join(f"{'i' * k or '0'} {strokes[last, k]} ({alone[last, k]})" for k in range(5)))
count, total = Counter(t.word for t in words), len(words)
small = sum(n for w, n in count.items() if SMALL.match(w)) / total
print("\nsmall words straight before / after the word that would be counted (observed, expected)")
for name, group in COUNTED.items():
    before = [a for l in lines.values() for a, b in zip(l, l[1:]) if b in group]
    after = [b for l in lines.values() for a, b in zip(l, l[1:]) if a in group]
    hit = lambda ws: Counter(w for w in ws if SMALL.match(w))
    print(f"  {name}: before {hit(before).total()} ({len(before) * small:.0f}) {dict(hit(before).most_common(4))}   after {hit(after).total()} ({len(after) * small:.0f}) {dict(hit(after).most_common(4))}")
runs = [(k, i, j) for k, l in lines.items() for i in range(len(l)) if SMALL.match(l[i]) and (i == 0 or not SMALL.match(l[i - 1])) for j in [next((j for j in range(i, len(l)) if not SMALL.match(l[j])), len(l))] if j - i >= 3]
print("\nthree or more in a row")
for (folio, line), i, j in runs:
    print(f"  {folio}.{line}: … {' '.join(lines[folio, line][max(0, i - 1):i])} [{' '.join(lines[folio, line][i:j])}] {' '.join(lines[folio, line][j:j + 1])}")
steps = Counter()
for l in lines.values():
    for a, b in zip(l, l[1:]):
        x, y = SMALL.match(a), SMALL.match(b)
        if x and y and x[2] == y[2]:
            steps[f"{a} → {b}"] += 1
print("\nsame last sign, one after the other:", dict(steps.most_common(14)))
print("alone as a label:", Counter(l[0] for (f, n), l in lines.items() if len(l) == 1 and SMALL.match(l[0])).most_common())
print()
for c in "一二三四五六七八九十廿兩":
    print(c, " | ".join(v.get(c, "-") for v in dialects().values()))
