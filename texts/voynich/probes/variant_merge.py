#!/usr/bin/env python3
"""Do Voynich spelling (and A/B dialect) variants collapse the word inventory to syllabary size (a few hundred to ~1,000)?
Applies cumulative merges of likely variant spellings to the running text (ZL 3b, paragraph loci) and reports
distinct words and the number of types needed to cover 50 / 80 / 90 % of tokens after each step."""
import random
import re
import sys
from collections import Counter

from voynich_corpus import tokens

COVERAGE = [0.5, 0.8, 0.9]
SAMPLE_TOKENS, SAMPLE_REPEATS = 5000, 20
PLAUSIBLE_STEPS = 5  # merges applied before the dialect test
# candidate B→A sound rules: B-only frequent words are all of the -edy family
DIALECT_RULES = {
    "none": lambda w: w,
    "edy->ey": lambda w: w.replace("edy", "ey"),
    "edy->y": lambda w: w.replace("edy", "y"),
    "edy->ol": lambda w: re.sub("edy$", "ol", w),
    "ed->d": lambda w: w.replace("ed", "d"),
}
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


def words(steps, language=None):
    for t in tokens():
        if t.locus != "P" or (language and t.L != language):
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


def mean_types(draw):
    return sum(len(set(draw())) for _ in range(SAMPLE_REPEATS)) / SAMPLE_REPEATS


def dialect_test():
    """Does mixing Currier A and B inflate the vocabulary (two dialects of one lexicon)? Control: two halves of B."""
    random.seed(0)
    a_words = list(words(MERGES[:PLAUSIBLE_STEPS], "A"))
    a_vocabulary = set(a_words)
    half = SAMPLE_TOKENS // 2
    print(f"types per {SAMPLE_TOKENS} tokens; inflation = mixed / mean(A, B) - 1")
    for name, rule in DIALECT_RULES.items():
        b_words = [rule(w) for w in words(MERGES[:PLAUSIBLE_STEPS], "B")]
        a = mean_types(lambda: random.sample(a_words, SAMPLE_TOKENS))
        b = mean_types(lambda: random.sample(b_words, SAMPLE_TOKENS))
        mixed = mean_types(lambda: random.sample(a_words, half) + random.sample(b_words, half))
        shared = sum(1 for w in b_words if w in a_vocabulary) / len(b_words)
        print(f"{name:9} A {a:6.0f}  B {b:6.0f}  mixed {mixed:6.0f}  inflation {100 * (mixed / ((a + b) / 2) - 1):+5.1f}%"
              f"  B tokens whose word occurs in A {100 * shared:4.1f}%")
    b_words = list(words(MERGES[:PLAUSIBLE_STEPS], "B"))
    first, second = b_words[: len(b_words) // 2], b_words[len(b_words) // 2:]
    print(f"control B|B mixed {mean_types(lambda: random.sample(first, half) + random.sample(second, half)):6.0f}")


if __name__ == "__main__":
    dialect_test() if "--dialects" in sys.argv else main()
