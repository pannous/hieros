#!/usr/bin/env python3
"""Do Voynich spelling variants collapse the word inventory to syllabary size (a few hundred to ~1,000)?
Applies cumulative merges of likely variant spellings to the running text (ZL 3b, paragraph loci) and reports
distinct words and the number of types needed to cover 50 / 80 / 90 % of tokens after each step."""
import re
from collections import Counter

from voynich_corpus import tokens

COVERAGE = [0.5, 0.8, 0.9]
SYLLABARY_SIZE = "Mandarin ~400 toneless / ~1,300 toned syllables"

# (label, function) applied cumulatively, most plausible first
MERGES = [
    ("sh = ch", lambda w: w.replace("sh", "ch")),
    ("e-runs = e", lambda w: re.sub(r"e+", "e", w)),
    ("i-runs = i", lambda w: re.sub(r"i+", "i", w)),
    ("f = k, p = t (split gallows)", lambda w: w.translate(str.maketrans("fp", "kt"))),
    ("bench gallows cKh = K", lambda w: re.sub(r"c([ktfp])h", r"\1", w)),
    ("drop paragraph-initial gallows", None),  # needs token context, see words()
    ("qo- = o-", lambda w: re.sub(r"^q", "", w)),
    ("a = o", lambda w: w.replace("a", "o")),
]


def coverage(counts):
    total, running, result, marks = sum(counts.values()), 0, [], list(COVERAGE)
    for rank, (_, n) in enumerate(counts.most_common(), 1):
        running += n
        while marks and running / total >= marks[0]:
            result.append(rank)
            marks.pop(0)
    return result


def words(steps):
    for t in tokens():
        if t.locus != "P":
            continue
        word = t.word
        for label, merge in steps:
            if merge:
                word = merge(word)
            elif t.para_start and t.line_pos in ("first", "only") and len(word) > 2 and word[0] in "ktfp":
                word = word[1:]
        yield word


def main():
    print(f"reference: {SYLLABARY_SIZE}")
    print(f"{'step':34} {'types':>6} {'hapax':>6}  types for 50/80/90%")
    for n in range(len(MERGES) + 1):
        counts = Counter(words(MERGES[:n]))
        hapax = sum(1 for c in counts.values() if c == 1)
        label = "raw" if n == 0 else "+ " + MERGES[n - 1][0]
        print(f"{label:34} {len(counts):6} {hapax:6}  {coverage(counts)}")


if __name__ == "__main__":
    main()
