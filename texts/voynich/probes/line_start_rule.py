#!/usr/bin/env python3
"""One rule for line starts? A line may not open with a bare a- or ch/sh word, and a sign is put in front.
For each body B: expected bare B at line start (its share inside lines x line starts), observed bare B, and the excess
of mark+B (y/d/s/o/qo + B) at line start over what their inside-line share predicts. If missing bare ≈ excess of
marked forms, the sign stands in for the forbidden opening. Line starts = lines that are not paragraph first lines."""
import re
import sys
from collections import Counter, defaultdict

from voynich_corpus import tokens

MARKS = ["y", "d", "s", "o", "qo", "l", "r", "k", "t"]
GROUPS = [("aiin", r"aiin"), ("ain", r"ain"), ("air", r"air"), ("ar", r"ar"), ("al", r"al"), ("am", r"am"),
          ("other a-", r"a(?!iin$|in$|ir$|r$|l$|m$).*"), ("ch-", r"ch.*"), ("sh-", r"sh.*"), ("o-", r"o.*"), ("e-", r"e.*")]


def group(body):
    return next((name for name, pattern in GROUPS if re.fullmatch(pattern, body)), None)


def split(word):
    """(mark, group) for every way the word can be read as mark + body of a listed group, bare first"""
    if g := group(word):
        yield "", g
    for mark in MARKS:
        if word.startswith(mark) and len(word) > len(mark) and (g := group(word[len(mark):])):
            yield mark, g


def main():
    lines = defaultdict(list)
    for t in tokens():
        if t.locus == "P":
            lines[t.folio, t.line].append(t.word)
    starts, inside = [], []
    for (folio, number), words in lines.items():
        inside += words[1:-1]
    para_first = {(t.folio, t.line) for t in tokens() if t.locus == "P" and t.para_start}
    starts = [w[0] for key, w in lines.items() if key not in para_first]
    count = lambda words: Counter(pair for w in words for pair in split(w))
    at_start, in_line = count(starts), count(inside)
    scale = len(starts) / len(inside)
    print(f"{len(starts)} line starts, {len(inside)} inside words; counts at line start: observed (expected from inside lines)")
    print(f"{'body':10}{'bare':>14}{'missing':>9}  marked forms, observed (expected)                         {'excess':>7}")
    for name, _ in GROUPS:
        expected = in_line["", name] * scale
        missing = expected - at_start["", name]
        cells, excess = [], 0
        for mark in MARKS:
            o, e = at_start[mark, name], in_line[mark, name] * scale
            if o + e >= 3:
                cells.append(f"{mark}{'+' if mark else ''}{o}({e:.0f})")
                excess += o - e
        print(f"{name:10}{at_start['', name]:6} ({expected:5.0f}){missing:9.0f}  {' '.join(cells):58}{excess:7.0f}")


if __name__ == "__main__":
    sys.exit(main())
