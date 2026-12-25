#!/usr/bin/env python3
"""Longest Latin words the mirror key makes anywhere in the manuscript (user's request 2026-12-25): every line read
with the best key of mirror_page.py, right to left, words contracted into one run (a wordy cipher may split words);
Vulgate words of MIN_LENGTH+ letters found inside the runs, longest first, with line and whether they cross a word
space. Control: the same runs with their letters shuffled inside each line, to see what length chance gives."""
import random
from collections import defaultdict

from eyeball_lists import WORD_SPLIT
from mirror_page import KEYS, read
from ring_mapping import latin_words
from voynich_corpus import CORPUS, LINE, clean

KEY = "filled, s/sh = R, e-run = one E, d = D"
MIN_LENGTH, MIN_COUNT, SHOWN, SEED = 6, 2, 40, 1


def runs():
    for raw in CORPUS.read_text().splitlines():
        if m := LINE.match(raw):
            words = [w for w in WORD_SPLIT.split(clean(m.group(6))) if w and w.isalpha()]
            readings = [read(w, KEYS[KEY]) for w in reversed(words)]
            yield f"{m.group(1)}.{m.group(2)}", " ".join(words), readings


def found(run, latin):
    """(word, start) for every Latin word inside the run"""
    return [(run[a:b], a) for a in range(len(run)) for b in range(a + MIN_LENGTH, min(len(run), a + 16) + 1)
            if run[a:b] in latin]


def main():
    latin = {w.lower() for w, n in latin_words().items() if len(w) >= MIN_LENGTH and n >= MIN_COUNT}
    hits, chance = defaultdict(list), defaultdict(list)
    shuffle = random.Random(SEED)
    for locus, eva, readings in runs():
        run = "".join(readings)
        bounds = {sum(map(len, readings[:i])) for i in range(1, len(readings))}
        for word, start in found(run, latin):
            crosses = any(start < b < start + len(word) for b in bounds)
            hits[word].append((locus, crosses, eva, " ".join(readings)))
        letters = list(run)
        shuffle.shuffle(letters)
        for word, start in found("".join(letters), latin):
            chance[word].append(locus)
    print(f"# key: {KEY}; Latin words of {MIN_LENGTH}+ letters inside the right-to-left runs\n")
    for word in sorted(hits, key=lambda w: (-len(w), -len(hits[w])))[:SHOWN]:
        locus, crosses, eva, reading = hits[word][0]
        print(f"{word:14} {len(hits[word]):3}x  {'crosses a space' if crosses else 'inside a word':16} {locus:9} {reading}\n{'':38}{eva}")
    print(f"\n# control: letters shuffled inside each line, longest words found")
    for word in sorted(chance, key=lambda w: (-len(w), -len(chance[w])))[:15]:
        print(f"{word:14} {len(chance[word]):3}x  {chance[word][0]}")


if __name__ == "__main__":
    main()
