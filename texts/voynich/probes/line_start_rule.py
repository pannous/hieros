#!/usr/bin/env python3
"""One rule for line starts? A line may not open with a bare a- or ch/sh word, and a sign is put in front.
For each body B: expected bare B at line start (its share inside lines x line starts), observed bare B, and the excess
of mark+B (y/d/s/o/qo + B) at line start over what their inside-line share predicts. If missing bare ≈ excess of
marked forms, the sign stands in for the forbidden opening. Line starts = lines that are not paragraph first lines.
The same table for words right after a drawing inside a line: a pause rule would show there too, a line rule would not.
Last table: the marks at line start, after a drawing and inside lines on the same pages (each page weighted by its
words after a drawing), so that sections and hands rich in drawings cannot fake a difference."""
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


def table(title, openings, inside):
    at_start, in_line = (Counter(pair for w in words for pair in split(w)) for words in (openings, inside))
    scale = len(openings) / len(inside)
    print(f"{len(openings)} {title}, {len(inside)} inside words; counts there: observed (expected from inside lines)")
    print(f"{'body':10}{'bare':>14}{'missing':>9}  marked forms, observed (expected)                         {'excess':>7}")
    all_missing = all_excess = 0
    for name, _ in GROUPS:
        expected = in_line["", name] * scale
        missing = expected - at_start["", name]
        cells, excess = [], 0
        for mark in MARKS:
            o, e = at_start[mark, name], in_line[mark, name] * scale
            if o + e >= 3:
                cells.append(f"{mark}{'+' if mark else ''}{o}({e:.0f})")
                excess += o - e
        all_missing, all_excess = all_missing + missing, all_excess + excess
        print(f"{name:10}{at_start['', name]:6} ({expected:5.0f}){missing:9.0f}  {' '.join(cells):58}{excess:7.0f}")
    print(f"together: missing {all_missing / len(openings):.1%} of the openings, excess {all_excess / len(openings):.1%}\n")


def marks_on_same_pages(places):
    """places: name -> list of tokens; share of words mark + a-/ch-/sh-/o- body, pages weighted by the drawing words"""
    weights = Counter(t.folio for t in places["after a drawing"])
    weights = {f: n for f, n in weights.items() if all(any(t.folio == f for t in toks) for toks in places.values())}
    print(f"share of words with a mark before a-/ch-/sh-/o- on the same {len(weights)} pages")
    print(f"{'':18}" + "".join(f"{mark or 'bare':>7}" for mark in ["", *MARKS]))
    for name, toks in places.items():
        by_page = defaultdict(list)
        for t in toks:
            by_page[t.folio].append({mark for mark, body in split(t.word) if body != "e-"})
        cells = (sum(n * sum(mark in found for found in by_page[f]) / len(by_page[f]) for f, n in weights.items())
                 / sum(weights.values()) for mark in ["", *MARKS])
        print(f"{name:18}" + "".join(f"{cell:7.1%}" for cell in cells))


def main():
    lines = defaultdict(list)
    for t in tokens():
        if t.locus == "P":
            lines[t.folio, t.line].append(t)
    starts = [toks[0] for toks in lines.values() if not toks[0].para_start]
    middles = [t for toks in lines.values() for t in toks[1:-1]]
    places = {"line start": starts, "after a drawing": [t for t in middles if t.after_gap],
              "inside line": [t for t in middles if not t.after_gap]}
    words = {name: [t.word for t in toks] for name, toks in places.items()}
    table("line starts", words["line start"], words["inside line"])
    table("words after a drawing", words["after a drawing"], words["inside line"])
    marks_on_same_pages(places)


if __name__ == "__main__":
    sys.exit(main())
