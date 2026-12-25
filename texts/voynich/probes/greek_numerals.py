#!/usr/bin/env python3
"""Are Voynich words Greek letter-numerals? (night shift 2026-12-25, after the user's ring-as-Greek-numbers table in
notes/theories/f57v_dial.md). Ring signs take their Greek value (l 1 … k 7, m 10, f/p 20, t 40, y 100, c 200, q 300,
o 500); a(i*)n is a tens group (an 10, ain 20, aiin 30). A Greek numeral writes each rank (hundreds, tens, units) at
most once, largest first; written backwards it runs smallest first. Count the words made only of valued signs that
obey either order, against the same words with their signs shuffled. Words with e/h/s have no value and are skipped."""
import random
import re
from collections import Counter

from gap_vowels import corpus_lines

VALUES = {"l": 1, "d": 2, "r": 3, "v": 4, "x": 5, "k": 7, "m": 10, "f": 20, "p": 20, "t": 40, "y": 100, "c": 200,
          "q": 300, "o": 500}
TOKEN = re.compile(r"a?i*n|[a-z]")
SEED, CONTROL_RUNS, SHOW = 3, 20, 25


def value(token):
    if token.endswith("n"):
        return 10 * (token.count("i") + 1)
    return VALUES.get(token)


def numeral(tokens):
    values = [value(t) for t in tokens]
    return None if None in values or len(values) < 2 else values


def rank(number):
    return len(str(number)) - 1


def order(values):
    ranks = [rank(v) for v in values]
    if len(set(ranks)) < len(ranks):
        return None
    if ranks == sorted(ranks, reverse=True):
        return "largest first"
    if ranks == sorted(ranks):
        return "smallest first (backwards)"
    return None


def tally(words):
    counts = Counter()
    for tokens in words:
        counts[order(numeral(tokens))] += 1
    return counts


def main():
    words = [TOKEN.findall(w) for _, ws in corpus_lines() for w in ws]
    valued = [t for t in words if numeral(t)]
    print(f"{len(valued)} of {len(words)} words carry a value on every sign\n")
    real = tally(valued)
    rng = random.Random(SEED)
    controls = [tally([rng.sample(t, len(t)) for t in valued]) for _ in range(CONTROL_RUNS)]
    for label in ("largest first", "smallest first (backwards)", None):
        seen = [c[label] for c in controls]
        print(f"{str(label or 'no valid order'):28} real {real[label]:5}  shuffled {min(seen)}-{max(seen)}")
    for label in ("largest first", "smallest first (backwards)"):
        common = Counter("".join(t) for t in valued if order(numeral(t)) == label).most_common(SHOW)
        print(f"\n{label}: " + ", ".join(f"{w} {sum(numeral(TOKEN.findall(w)))}×{n}" for w, n in common))


if __name__ == "__main__":
    main()
