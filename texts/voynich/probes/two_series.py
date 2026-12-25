#!/usr/bin/env python3
"""The two series of openings: gallows/bench words (take e-strokes) and d/s/r/l/p/bare words (never take e, prefer -aiin/-air/-m).
Do they alternate inside a line (like ingredient + quantity, or name + number), more than in stirred order?
Also: where in the line each series sits, and the commonest words of each."""
import random
import re
import sys
from collections import Counter, defaultdict

from voynich_corpus import tokens

SEED = 1
FIRST = re.compile(r"(?:qo|o|y)?(c[ktpf]h|[ktpf]|[cs]h)")


def series(word):
    return "G" if FIRST.match(word) else "D"


def pairs(lines):
    c = Counter()
    for words in lines:
        s = [series(w) for w in words]
        c.update(a + b for a, b in zip(s, s[1:]))
    return c


def main():
    rng = random.Random(SEED)
    lines = defaultdict(list)
    for t in tokens():
        if t.locus == "P":
            lines[t.folio, t.line].append(t.word)
    lines = list(lines.values())
    real = pairs(lines)
    stirred = pairs([rng.sample(w, len(w)) for w in lines])
    n = sum(real.values())
    print("neighbour pairs (G = gallows/bench word, D = other):  real  stirred-in-line")
    for k in ("GG", "GD", "DG", "DD"):
        print(f"  {k}  {real[k] / n:6.1%}  {stirred[k] / n:6.1%}")
    place = defaultdict(Counter)
    for words in lines:
        for i, w in enumerate(words):
            place["first" if i == 0 else "last" if i == len(words) - 1 else "middle"][series(w)] += 1
    print("share of D words: " + "  ".join(f"{k} {c['D'] / sum(c.values()):.0%}" for k, c in place.items()))
    words = Counter(w for l in lines for w in l)
    for s in "GD":
        print(f"commonest {s}: " + " ".join([f"{w}:{c}" for w, c in words.most_common() if series(w) == s][:25]))


if __name__ == "__main__":
    sys.exit(main())
