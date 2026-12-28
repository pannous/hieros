#!/usr/bin/env python3
"""Which edges of two neighbouring words are tied? (night shift, 2026-12-28)
Idea: if each word is written backwards, the joint of the plain text (end of one word, start of the next) turns up between the START of one
Voynich word and the END of the next; if the whole line is written backwards it stays end-to-start but the roles swap. A shift that carries
over from word to word could also tie start to start or end to end.
Measure: bits above the same words dealt inside their line, for all four pairs of edges (last/first sign of word i, last/first sign of word i+1),
in Currier A and B and in Latin, Bavarian and German recipes as written, with each word reversed, and with the word order of each line reversed.
The languages are cut into lines of LINE words.
usage: PYTHONPATH=. python3 word_edges.py > word_edges.out"""
import random

from far_phrases import hands
from free_spellings import one_sign
from own_or_next import LANGUAGES
from place_tables import bits

SEED, DEALS, LINE = 1, 10, 10
EDGES = {"first": lambda w: w[0], "last": lambda w: w[-1]}
PAIRS = [("last", "first"), ("first", "last"), ("first", "first"), ("last", "last")]
WRITINGS = {"as written": lambda line: line, "each word backwards": lambda line: [w[::-1] for w in line], "line backwards": lambda line: line[::-1]}


def tied(lines, left, right):
    return bits([(EDGES[left](a), EDGES[right](b)) for line in lines for a, b in zip(line, line[1:])])


def above_dealt(lines, left, right, rng):
    dealt = []
    for _ in range(DEALS):
        shuffled = [rng.sample(line, len(line)) for line in lines]
        dealt.append(tied(shuffled, left, right))
    return 1000 * (tied(lines, left, right) - sum(dealt) / DEALS)


def report(name, lines, rng):
    cells = "  ".join(f"{above_dealt(lines, a, b, rng):7.1f}" for a, b in PAIRS)
    print(f"{name:42} {cells}")


def main():
    rng = random.Random(SEED)
    print(f"millibits above the same words dealt inside the line; columns: {'  '.join(f'{a} i -> {b} i+1' for a, b in PAIRS)}")
    texts = {f"Currier {hand}": [[one_sign(w) for w in line if one_sign(w)] for line in lines.values()] for hand, lines in hands().items()}
    for name, words in LANGUAGES.items():
        words = [w for w in words if w]
        texts[name] = [words[i:i + LINE] for i in range(0, len(words) - LINE, LINE)]
    for name, lines in texts.items():
        lines = [line for line in lines if len(line) >= 2]
        for writing, turn in WRITINGS.items():
            report(f"{name}, {writing}", [turn(line) for line in lines], rng)


if __name__ == "__main__":
    main()
