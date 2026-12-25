#!/usr/bin/env python3
"""Drops letters (user's idea): keeps every 2nd or 3rd letter, or only certain letters of each word, reading with Isidore's shift.
Prints the opening of four pages for the eye. Score: how much better the letters follow each other like Latin than the same letters
stirred (real Latin on top for comparison); side note: rank of the shift among all 17 turns."""
import math
import random
import re
from collections import Counter, defaultdict

from ring_mapping import LATIN, homed_table, latin_words
from voynich_corpus import tokens

SHIFT, SEED, SHOW = 1, 1, 170
HANDWRITING = {"e": "E", "i": "I", "n": "N"}  # the rest from the ring
UNITS = [(r"[cs]h", "c"), (r"e+", "e"), (r"i*in", "n")]  # one pen group = one letter
SAMPLES = ["f1r", "f3r", "f78r", "f103r"]

RUNNING = {f"running text, every {'2nd' if k == 2 else '3rd'} letter from {s + 1}": (k, s) for k in (2, 3) for s in range(k)}
IN_WORD = {
    "all letters": lambda w: w,
    "in each word, letters 1 3 5": lambda w: w[::2], "in each word, letters 2 4 6": lambda w: w[1::2],
    "in each word, letters 1 4 7": lambda w: w[::3], "in each word, letters 2 5 8": lambda w: w[1::3],
    "in each word, letters 3 6 9": lambda w: w[2::3],
    "first letter": lambda w: w[:1], "last letter": lambda w: w[-1:], "first + last": lambda w: w[:1] + w[1:][-1:],
    "middle (without first and last)": lambda w: w[1:-1], "without first": lambda w: w[1:], "without last": lambda w: w[:-1],
}


def signs(word):
    for pattern, sign in UNITS:
        word = re.sub(pattern, sign, word)
    return re.findall(r"@\d+;|.", word)


def pages():
    text = defaultdict(list)
    for t in tokens():
        if t.locus == "P":
            text[t.folio].append(signs(t.word))
    return text


def keep(words, rule):
    if rule in RUNNING:
        step, start = RUNNING[rule]
        return [s for w in words for s in w][start::step]
    return [s for w in words for s in IN_WORD[rule](w)]


def latin_model():
    pairs, singles = Counter(), Counter()
    for word, n in latin_words().items():
        for a, b in zip(word, word[1:]):
            pairs[a, b] += n
            singles[a] += n
    return lambda a, b: math.log2((pairs[a, b] + 0.5) / (singles[a] + 0.5 * len(LATIN)))


def order_gain(letters, model, stir=random.Random(SEED)):
    stirred = letters[:]
    stir.shuffle(stirred)
    value = lambda text: sum(model(a, b) for a, b in zip(text, text[1:])) / len(text)
    return value(letters) - value(stirred)


def main():
    text, model = pages(), latin_model()
    genesis = [c for w, n in latin_words().items() for c in w if n > 2]
    print(f"real Latin (word list): {order_gain(genesis, model):+.2f}")
    everything = [w for page in text.values() for w in page]
    for rule in [*IN_WORD, *RUNNING]:
        kept = keep(everything, rule)
        gains = []
        for turn in range(len(LATIN)):
            table = homed_table(turn) | HANDWRITING
            gains.append(order_gain([table[s] for s in kept if s in table], model))
        rank = sorted(gains, reverse=True).index(gains[SHIFT]) + 1
        print(f"\n### {rule}: {gains[SHIFT]:+.2f}, place {rank} of 17 turns")
        table = homed_table(SHIFT) | HANDWRITING
        for folio in SAMPLES:
            print(f"  {folio:6}" + "".join(table.get(s, "?") for s in keep(text[folio], rule))[:SHOW])


if __name__ == "__main__":
    main()
