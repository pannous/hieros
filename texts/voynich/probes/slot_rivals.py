#!/usr/bin/env python3
"""Two spellings of one slot? Do e-runs and a (or i-runs) avoid each other inside a word more than their frequencies
predict? Observed/expected of words holding both, within each word length (in signs), summed over lengths.
Control: Latin words, letters e and a (two different vowels), the same way."""
import re
import sys
from collections import Counter

from ring_mapping import latin_words
from seed_words import SIGN
from voynich_corpus import tokens

PAIRS = [("e-run", r"e", "a", r"a"), ("e-run", r"e", "i-run", r"i"), ("a", r"a", "i-run", r"i"), ("e-run", r"e", "o", r"o"),
         ("a", r"a", "o", r"o"), ("e-run", r"e", "y", r"y")]


def both_ratio(words, first, second):
    by_length = Counter(len(w) for w, _ in words)
    observed = expected = 0
    for length in by_length:
        group = [(s, n) for s, n in words if len(s) == length]
        total = sum(n for _, n in group)
        has_a = sum(n for s, n in group if any(re.fullmatch(first, x) for x in s))
        has_b = sum(n for s, n in group if any(re.fullmatch(second, x) for x in s))
        observed += sum(n for s, n in group if any(re.fullmatch(first, x) for x in s) and any(re.fullmatch(second, x) for x in s))
        expected += has_a * has_b / total
    return observed / max(expected, 1e-9), observed


def main():
    counts = Counter(t.word for t in tokens() if t.locus == "P")
    voynich = [(SIGN.findall(w), n) for w, n in counts.items()]
    print("Voynich, words holding both / expected from their frequencies within each word length")
    for name_a, a, name_b, b in PAIRS:
        ratio, n = both_ratio(voynich, a, b)
        print(f"  {name_a:6} with {name_b:6} {ratio:5.2f}  ({n} words)")
    latin = [(list(w), n) for w, n in latin_words().items()]
    print("Latin control (letters)")
    for a, b in (("E", "A"), ("E", "I"), ("A", "I"), ("E", "O"), ("A", "O")):
        ratio, n = both_ratio(latin, a, b)
        print(f"  {a} with {b} {ratio:5.2f}  ({n} words)")


if __name__ == "__main__":
    sys.exit(main())
