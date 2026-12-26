#!/usr/bin/env python3
"""The scribe puts the words of a line in the order that flows best (night shift 2026-12-26): no phrase would come back, but its words would still meet
in one line, in any order, with others between them. So every line is laid beside every other one of the same hand as a bag of words: each word looks for
its closest partner in the other line, close words count more bits the rarer such closeness is (near_phrases.py), under LEAST bits nothing. Counted are pairs
of lines on different pages above a score, beside the same words dealt again over the lines of their page. Beside it Latin, jumbled inside the line: a word
a syllable or a letter pair in Voynich-like words, written one way or in 16 free forms.
usage: PYTHONPATH=. python3 jumbled_lines.py > jumbled_lines.out"""
import random
import re
from collections import Counter
from itertools import groupby
from multiprocessing import Pool

import numpy as np

from free_spellings import LANGUAGES, eva, in_lines, one_sign, spelled, syllables
from letter_per_word import LANGUAGE
from near_phrases import closeness, in_voynich_words
from own_or_next import FULL
from spell_key_without_x import LINES

SEED, DEALS, LEAST, CHANCE_PAIRS, SHOWN, FLOOR, STEPS = 1, 4, 5, 40, 14, 15, (0, 4, 8)


def beside(lines, number, bits, pages):
    """(score, line, line) for all pairs of lines on different pages"""
    longest, none = max(map(len, lines)), len(number)
    grid = np.full((len(lines), longest), none)
    for i, line in enumerate(lines):
        grid[i, :len(line)] = [number[w] for w in line]
    out, page = [], np.array([sorted(set(pages)).index(p) for p in pages])
    for i in range(len(lines) - 1):
        near = bits[grid[i, :len(lines[i])]][:, grid[i + 1:]]  # word of this line, other line, word there
        score = np.minimum(near.max(2).sum(0), near.max(0).sum(1))
        out += [(float(score[j]), i, i + 1 + j) for j in np.nonzero((score >= FLOOR) & (page[i + 1:] != page[i]))[0]]
    return sorted(out, reverse=True)


def over_the_page(lines, pages, rng):
    out = []
    for _, group in groupby(zip(pages, lines), key=lambda x: x[0]):
        group = [line for _, line in group]
        words = [w for line in group for w in line]
        out += in_lines(rng.sample(words, len(words)), group)
    return out


def measured(job):
    name, lines, places = job
    rng, pages = random.Random(SEED), [p[0] for p in places]
    count = Counter(w for line in lines for w in line)
    kinds = sorted(count)
    bits = closeness(kinds, np.array([count[w] for w in kinds]))
    bits = np.pad(np.where(bits >= LEAST, bits, 0), (0, 1))
    number = {w: i for i, w in enumerate(kinds)}
    chance = sorted((p[0] for _ in range(DEALS) for p in beside(over_the_page(lines, pages, rng), number, bits, pages)), reverse=True)
    found, cut = beside(lines, number, bits, pages), chance[min(CHANCE_PAIRS * DEALS, len(chance)) - 1]
    out = [f"\n## {name}: {len(kinds)} different words",
           "   ".join(f"from {cut + s:4.1f} bits {sum(p[0] >= cut + s for p in found):5} pairs of lines, dealt {sum(x >= cut + s for x in chance) / DEALS:6.1f}" for s in STEPS)]
    return "\n".join(out + [f"    {s:4.1f}  " + "  |  ".join(f"{'.'.join(map(str, places[i]))} {' '.join(map(eva, lines[i]))}" for i in (a, b)) for s, a, b in found[:SHOWN]])


def main():
    rng, jobs = random.Random(SEED), []
    for hand in "AB":
        places = [p for p, line in LINES.items() if LANGUAGE[p[0]] == hand and len(line) > 2]
        lines = [[one_sign(w) for w in LINES[p]] for p in places]
        jobs.append((f"Voynich {hand}", lines, places))
        cores = [w for w, _ in Counter(re.sub("e+", "e", re.sub("^(qo|o|y)", "", w).replace("k", "t")) for line in lines for w in line).most_common() if w]
        size, plain = sum(map(len, lines)), spelled(LANGUAGES["Latin"], FULL)
        for name, units in (("letter pair", re.findall("..", plain[:2 * size])), ("syllable", syllables("Latin")[:size])):
            one_way = {u: cores[i % len(cores)] for i, (u, _) in enumerate(Counter(units).most_common())}
            for state, text in (("one way", in_lines([one_way[u] for u in units], lines)), ("16 forms", in_voynich_words(units, lines, cores, rng))):
                jobs.append((f"Latin jumbled, a word a {name}, {state}, as long as {hand}", [rng.sample(line, len(line)) for line in text], places))
    with Pool(4) as pool:
        for text in pool.imap(measured, jobs):
            print(text, flush=True)


if __name__ == "__main__":
    main()
