#!/usr/bin/env python3
"""Off-ring signs as extra vowel signs (the Mantua key of 1401 adds signs only for a, e, o, u; partner).
For each of the 34 ring placings (probes/ring_vowel_gallows.py) every sign off the ring (a e i n s q ch sh) gets the
vowel that makes the text most Latin-like: letter-pair likelihood under a Latin model (Bible texts, word edges as #),
by coordinate ascent from several starts. Bench gallows count as their gallows. Is backward turn 0 near the top?"""
import math
import random
import re
import sys
from collections import Counter

from ring_mapping import LATIN, latin_words
from ring_vowel_gallows import placing
from voynich_corpus import tokens

SIGN = re.compile(r"c([ktpf])h|([cs]h)|(@\d+;)|(.)")
OFF_RING = ["a", "e", "i", "n", "s", "q", "ch", "sh"]
VOWELS = "AEIOU"
STARTS = 4
WORD_KINDS = 3000


def signs(word):
    return [g1 or g2 or g3 or g4 for g1, g2, g3, g4 in SIGN.findall(word)]


def latin_model():
    pairs, firsts = Counter(), Counter()
    for word, n in latin_words().items():
        w = "#" + word + "#"
        for a, b in zip(w, w[1:]):
            pairs[a, b] += n
            firsts[a] += n
    alphabet = set(LATIN) | {"#"}
    return {(a, b): math.log((pairs[a, b] + 0.1) / (firsts[a] + 0.1 * len(alphabet))) for a in alphabet for b in alphabet}


def score(words, table, model):
    total = count = 0
    for w, n in words:
        letters = "#" + "".join(table.get(s, "?") for s in w) + "#"
        if "?" in letters:
            continue
        total += n * sum(model[a, b] for a, b in zip(letters, letters[1:]))
        count += n * (len(letters) - 1)
    return total / max(count, 1)


def fit(ring_table, words, model, rng):
    best = (-1e9, None)
    for _ in range(STARTS):
        choice = {s: rng.choice(VOWELS) for s in OFF_RING}
        current, improved = -1e9, True
        while improved:
            improved = False
            for s in OFF_RING:
                for v in VOWELS:
                    trial = choice | {s: v}
                    value = score(words, ring_table | trial, model)
                    if value > current + 1e-9:
                        current, choice, improved = value, trial, True
        best = max(best, (current, choice), key=lambda x: x[0])
    return best


def main():
    rng = random.Random(1)
    model = latin_model()
    counts = Counter(t.word for t in tokens() if t.locus == "P")
    words = [(signs(w), n) for w, n in counts.most_common(WORD_KINDS)]
    results = []
    for direction in (1, -1):
        for turn in range(len(LATIN)):
            ring = {s: letters[0] for s, letters in placing(turn, direction).items()}
            ring |= {"f": ring.pop("fp"), "p": ring["f"] if "f" in ring else None}
            ring["p"] = ring["f"]
            value, choice = fit(ring, words, model, rng)
            results.append((value, turn, direction, choice))
    results.sort(reverse=True)
    for rank, (value, turn, direction, choice) in enumerate(results, 1):
        flag = "  <== backward turn 0" if (turn, direction) == (0, -1) else "  <== line before (forward 1)" if (turn, direction) == (1, 1) else ""
        print(f"{rank:2}. turn {turn:2} dir {direction:2}: {value:.3f} per letter pair  "
              + " ".join(f"{s}={v}" for s, v in choice.items()) + flag)


if __name__ == "__main__":
    sys.exit(main())
