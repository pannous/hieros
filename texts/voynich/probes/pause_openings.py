#!/usr/bin/env python3
"""Which opening is the basic form after a pause (as in Notker's law)? Share of word openings after a drawing gap,
at line start (not paragraph first lines), in one-word labels, and inside a line after -y, -n, -l, other endings.
If the pause contexts agree, that is the pause form; distance = half the summed share differences (0 same, 1 disjoint)."""
import re
import sys
from collections import Counter, defaultdict

from voynich_corpus import tokens

OPENINGS = [("qo", r"qo"), ("o", r"o"), ("y", r"y"), ("a", r"a"), ("ch", r"ch"), ("sh", r"sh"), ("bench gallows", r"c[ktpf]h"),
            ("k t", r"[kt]"), ("p f", r"[pf]"), ("d", r"d"), ("s", r"s"), ("l", r"l"), ("r", r"r")]


def opening(word):
    return next((name for name, pattern in OPENINGS if re.match(pattern, word)), "other")


def shares(words):
    counts = Counter(opening(w) for w in words)
    return {name: counts[name] / max(len(words), 1) for name, _ in OPENINGS + [("other", "")]}, len(words)


def distance(a, b):
    return sum(abs(a[k] - b[k]) for k in a) / 2


def main():
    lines = defaultdict(list)
    labels = []
    for t in tokens():
        if t.locus == "P":
            lines[t.folio, t.line].append(t)
        elif t.locus == "L" and t.line_pos == "only":
            labels.append(t.word)
    contexts = defaultdict(list)
    for toks in lines.values():
        if not toks[0].para_start:
            contexts["line start"].append(toks[0].word)
        for a, b in zip(toks, toks[1:]):
            if b.after_gap:
                contexts["after a drawing"].append(b.word)
            else:
                ending = "-y" if a.word.endswith("y") else "-n" if a.word.endswith("n") else "-l" if a.word.endswith("l") \
                    else "-r" if a.word.endswith("r") else "other ending"
                contexts["after " + ending].append(b.word)
    contexts["one-word label"] = labels
    table = {name: shares(words) for name, words in contexts.items()}
    names = [n for n, _ in OPENINGS] + ["other"]
    print(f"{'context':18}{'n':>6}" + "".join(f"{n[:6]:>7}" for n in names))
    for context, (share, n) in table.items():
        print(f"{context:18}{n:6}" + "".join(f"{share[k]:7.0%}" for k in names))
    print("\ndistance between contexts (0 same, 1 disjoint):")
    keys = list(table)
    print(f"{'':18}" + "".join(f"{k[:9]:>10}" for k in keys))
    for a in keys:
        print(f"{a:18}" + "".join(f"{distance(table[a][0], table[b][0]):10.2f}" for b in keys))


if __name__ == "__main__":
    sys.exit(main())
