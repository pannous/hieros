#!/usr/bin/env python3
"""Partner's probe idea: is the order of words inside a line free, or partly sorted? For each feature, the share of neighbouring
word pairs inside a line that go up, go down or stay equal, against the same words stirred inside their line."""
import random
import re
import sys
from collections import defaultdict

from voynich_corpus import tokens

SEED, STIRS = 1, 5
SIGN = re.compile(r"c[ktpf]h|[cs]h|@\d+;|.")
FEATURES = {
    "length in signs": lambda w: len(SIGN.findall(w)),
    "has a gallows": lambda w: int(bool(re.search("[ktpf]", w))),
    "number of e-strokes": lambda w: w.count("e"),
    "ends in y": lambda w: int(w.endswith("y")),
    "starts with qo": lambda w: int(w.startswith("qo")),
    "alphabetical (EVA)": lambda w: w,
}


def trend(lines, feature):
    up = down = equal = 0
    for words in lines:
        values = [feature(w) for w in words]
        for a, b in zip(values, values[1:]):
            up, down, equal = up + (b > a), down + (b < a), equal + (b == a)
    n = up + down + equal
    return up / n, down / n, equal / n


def main():
    rng = random.Random(SEED)
    lines = defaultdict(list)
    for t in tokens():
        if t.locus == "P":
            lines[t.folio, t.line].append(t.word)
    lines = [w for w in lines.values() if len(w) > 3]
    print(f"{len(lines)} lines;  up / down / equal: real order, then stirred inside each line (mean of {STIRS})")
    for name, feature in FEATURES.items():
        real = trend(lines, feature)
        stirred = [trend([rng.sample(w, len(w)) for w in lines], feature) for _ in range(STIRS)]
        mean = [sum(s[i] for s in stirred) / STIRS for i in range(3)]
        print(f"  {name:22} " + " ".join(f"{r:6.1%}" for r in real) + "   stirred " + " ".join(f"{m:6.1%}" for m in mean))


if __name__ == "__main__":
    sys.exit(main())
