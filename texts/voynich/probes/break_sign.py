#!/usr/bin/env python3
"""Is d-/s- before a-, ch-, sh-, o- bodies a graded break sign? Inside lines (drawing gaps left out), share of such
bodies that carry d- or s- (or y-, t-), split by the ending of the word before. m and d gather at line ends (phrase ends?),
-y and -n take part in the true-edge rules, -l/-r/-o/-s in loose spaces (probes/loose_spaces.py).
Split by body: vowel-like a-/o- bodies against ch-/sh- bodies (hiatus breaker after vowel endings?).
Last table, the rival causes: observed/expected among all next words of a bare a- word, of d- before a-, and of every
other d- word (does the ending call a-, or shun d in general?), and how often ending + a is written joined in a word."""
import re
import sys
from collections import Counter, defaultdict

from line_start_rule import split
from voynich_corpus import tokens

ENDINGS = ["dy", "y", "n", "l", "r", "s", "o", "m", "d"]


def ending(word):
    return next((e for e in ENDINGS if word.endswith(e)), "other")


def rivals(lines):
    """per ending: lift of bare a-, d+a- and other d- words after it; share of its meetings with a written joined"""
    kinds = {"bare a-": r"a", "d+a-": r"da", "other d-": r"d(?!a)", "bare o-": r"o", "d+o-": r"do"}
    pairs = [(ending(a.word)[-1], b.word) for toks in lines.values() for a, b in zip(toks, toks[1:]) if not b.after_gap]
    words = [t.word for toks in lines.values() for t in toks]
    before = Counter(e for e, _ in pairs)
    print(f"observed/expected among all next words\n  {'ending':8}" + "".join(f"{k:>10}" for k in kinds) + f"{'a joined':>10}{'o joined':>10}")
    for e in "ynlrsomd":
        cells = []
        for pattern in kinds.values():
            hits = [x for x, word in pairs if re.match(pattern, word)]
            cells.append(hits.count(e) * len(pairs) / (len(hits) * before[e]))
        joined = []
        for vowel in "ao":
            inside = sum(w.count(e + vowel) for w in words)
            spaced = sum(x == e and w.startswith(vowel) for x, w in pairs)
            joined.append(inside / (inside + spaced))
        print(f"  -{e:7}" + "".join(f"{c:10.2f}" for c in cells) + "".join(f"{j:10.0%}" for j in joined))


def main():
    lines = defaultdict(list)
    for t in tokens():
        if t.locus == "P":
            lines[t.folio, t.line].append(t)
    table = defaultdict(Counter)
    for toks in lines.values():
        for a, b in zip(toks, toks[1:]):
            if b.after_gap:
                continue
            readings = list(split(b.word))
            if readings:
                mark = readings[0][0] if readings[0][0] in ("", "y", "d", "s", "t") else "other"
                kind = "a-/o- bodies" if readings[0][1] in ("aiin", "ain", "air", "ar", "al", "am", "other a-", "o-") else "ch-/sh- bodies" \
                    if readings[0][1] in ("ch-", "sh-") else None
                if kind:
                    table[kind, ending(a.word)][mark] += 1
                    table[kind, "all"][mark] += 1
    for kind in ("a-/o- bodies", "ch-/sh- bodies"):
        print(f"{kind}\n  {'ending before':14}{'n':>6}" + "".join(f"{m or 'bare':>7}" for m in ("", "d", "s", "y", "t", "other")))
        for e in ENDINGS + ["other", "all"]:
            c = table[kind, e]
            n = max(sum(c.values()), 1)
            print(f"  {'-' + e if e not in ('other', 'all') else e:14}{n:6}" + "".join(f"{c[m] / n:7.1%}" for m in ("", "d", "s", "y", "t", "other")))
    rivals(lines)


if __name__ == "__main__":
    sys.exit(main())
