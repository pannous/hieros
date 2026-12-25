#!/usr/bin/env python3
"""Longest Latin words the mirror key makes anywhere in the manuscript (user's request 2026-12-25): every line read
with the best key of mirror_page.py, right to left, words contracted into one run (a wordy cipher may split words);
Vulgate words of MIN_LENGTH+ letters found inside the runs, longest first, with line and whether they cross a word
space. Control: the same runs with their letters shuffled inside each line, to see what length chance gives.
--all: every long word in the corpus with counts, beside letter-shuffled and word-order-shuffled controls."""
import random
import sys
from collections import Counter, defaultdict

from eyeball_lists import WORD_SPLIT
from mirror_page import KEYS, as_v, read
from ring_mapping import latin_words
from voynich_corpus import CORPUS, LINE, clean

KEY = "filled, s/sh = R, e-run = one E, d = D"
MIN_LENGTH, MIN_COUNT, SHOWN, SEED = 6, 2, 40, 1
CONTROL_RUNS = 20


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
        print(f"{as_v(word):14} {len(hits[word]):3}x  {'crosses a space' if crosses else 'inside a word':16} {locus:9} {as_v(reading)}\n{'':38}{eva}")
    print(f"\n# control: letters shuffled inside each line, longest words found")
    for word in sorted(chance, key=lambda w: (-len(w), -len(chance[w])))[:15]:
        print(f"{as_v(word):14} {len(chance[word]):3}x  {chance[word][0]}")


def count_lengths(runs_list, latin):
    lengths, words = Counter(), Counter()
    for run in runs_list:
        for word, _ in found(run, latin):
            lengths[len(word)] += 1
            words[word] += 1
    return lengths, words


def all_long_words():
    """--all: every Latin word of MIN_LENGTH+ letters in the whole corpus, with counts, beside two controls averaged
    over CONTROL_RUNS: letters shuffled inside each line, and word order shuffled inside each line (keeps each word's
    reading, changes only the joins across spaces)"""
    latin = {w.lower() for w, n in latin_words().items() if len(w) >= MIN_LENGTH and n >= MIN_COUNT}
    lines_read = [readings for _, _, readings in runs()]
    real_lengths, real_words = count_lengths(["".join(r) for r in lines_read], latin)
    shuffle = random.Random(SEED)
    controls = {"letters shuffled": Counter(), "word order shuffled": Counter()}
    control_words = Counter()
    order_totals = []
    for _ in range(CONTROL_RUNS):
        letters, order = [], []
        for readings in lines_read:
            chars = list("".join(readings))
            shuffle.shuffle(chars)
            letters.append("".join(chars))
            mixed = readings[:]
            shuffle.shuffle(mixed)
            order.append("".join(mixed))
        for name, runs_list in (("letters shuffled", letters), ("word order shuffled", order)):
            lengths, words = count_lengths(runs_list, latin)
            controls[name] += lengths
            if name == "word order shuffled":
                control_words += words
                order_totals.append(sum(lengths.values()))
    print(f"# key: {KEY}; all Latin words of {MIN_LENGTH}+ letters in the right-to-left runs, whole corpus")
    print(f"\nlength  real  letters-shuffled  word-order-shuffled   (controls: mean of {CONTROL_RUNS})")
    for n in sorted(set(real_lengths) | set(controls["letters shuffled"]) | set(controls["word order shuffled"])):
        print(f"{n:6} {real_lengths[n]:5} {controls['letters shuffled'][n] / CONTROL_RUNS:17.1f} "
              f"{controls['word order shuffled'][n] / CONTROL_RUNS:20.1f}")
    print(f"\nall long words: real {sum(real_lengths.values())}, word-order-shuffled runs {sorted(order_totals)}")
    print(f"\nword            real  word-order-shuffled (mean)")
    for word, n in sorted(real_words.items(), key=lambda x: (-len(x[0]), -x[1], x[0])):
        print(f"{as_v(word):14} {n:5} {control_words[word] / CONTROL_RUNS:8.1f}")


if __name__ == "__main__":
    {"--all": all_long_words}.get(sys.argv[-1], main)()
