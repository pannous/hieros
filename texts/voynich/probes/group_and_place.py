#!/usr/bin/env python3
"""The rune cipher: one letter = group sign + place sign (night shift 2026-12-26, from the user's runes on the f57v ring)
Rune writers split their row into three groups and wrote a letter as two numbers: which group, which place in it. Then all signs fall into
two sets that take turns. The letter may also lie across a word space, group sign at the end of one word, place sign at the start of the next:
that would tie the ending to the next word.
First question, without a key: how well can the signs be split into two sets that take turns? Every split is tried.
Turns inside words and turns over the space are counted apart; beside it Latin and Bavarian letters (vowels and consonants take turns by
nature), a planted rune cipher, and the Voynich signs stirred inside each word.
Then the letters this gives: how many kinds, bits a letter, bits after the letter before, against real letters.
usage: PYTHONPATH=. python3 group_and_place.py > group_and_place.out"""
import random
import re
from collections import Counter

import numpy as np

from free_spellings import eva, one_sign
from letter_per_word import LANGUAGE
from own_or_next import FULL, LANGUAGES, spelled
from spell_key_without_x import LINES

SEED, SPLIT_SIGNS, COVERED, SHOWN_LETTERS = 1, 18, .95, 24
RUN = re.compile(r"i+[nrlm]?|e+|.")  # a run of equal strokes, with its last sign, is one sign
FRONT = re.compile("^(qo|o|y)(?=.)")
GROUPS, PLACES = ["1", "2", "3"], 6
HOMOPHONES = {"1": "kt", "2": "CS", "3": "dl"} | dict(zip("456789", ("oa", "y", "e", "r", "s", "n")))


def signs(word):
    return RUN.findall(one_sign(word))


def rune_cipher(words, rng):
    """letter → group and place, each with one or two signs to choose from; word spaces fall where the Voynich line has them"""
    table = {x: (GROUPS[i // 8], "456789ab"[i % 8]) for i, x in enumerate(FULL)}
    return [[rng.choice(HOMOPHONES.get(s, s)) for x in w for s in table[x]] for w in words]


def neighbours(lines):
    inside, over = Counter(), Counter()
    for line in lines:
        for i, w in enumerate(line):
            inside.update(zip(w, w[1:]))
            if i:
                over[line[i - 1][-1], w[0]] += 1
    return inside, over


def best_split(lines, use_space):
    """the two sets with the most turns; rare signs are joined to the set that suits them afterwards"""
    inside, over = neighbours(lines)
    pairs = inside + over if use_space else inside
    common = [s for s, _ in Counter(s for line in lines for w in line for s in w).most_common()]
    head = common[:SPLIT_SIGNS]
    m = np.array([[pairs[a, b] + pairs[b, a] if a != b else 2 * pairs[a, a] for b in head] for a in head], float) / 2
    ways = np.arange(2 ** (len(head) - 1))
    side = 1 - 2 * ((ways[:, None] >> np.arange(len(head))) & 1)
    same = np.einsum("wi,ij,wj->w", side, m, side)
    chosen = dict(zip(head, side[same.argmin()]))
    for s in common[SPLIT_SIGNS:]:
        chosen[s] = 1 if sum((pairs[s, x] + pairs[x, s]) * chosen[x] for x in chosen) < 0 else -1
    turns = lambda counts: sum(n for (a, b), n in counts.items() if chosen[a] != chosen[b]) / counts.total()
    return chosen, turns(inside), turns(over)


def entropy(counts):
    n = np.array(list(counts.values()))
    return np.log2(n.sum()) - (n * np.log2(n)).sum() / n.sum()


def letters(lines, chosen, first, use_space):
    """pairs first set + second set; a sign without partner stands alone"""
    out = []
    for line in lines:
        row = []
        for piece in [[s for w in line for s in w]] if use_space else line:
            i = 0
            while i < len(piece):
                whole = i + 1 < len(piece) and chosen[piece[i]] == first and chosen[piece[i + 1]] != first
                row.append("".join(piece[i:i + 2 if whole else i + 1]))
                i += 2 if whole else 1
        out.append(row)
    return out


def described(rows):
    single, double = Counter(x for r in rows for x in r), Counter(p for r in rows for p in zip(r, r[1:]))
    left = Counter(a for r in rows for a in r[:-1])
    covering = next(i for i, c in enumerate(np.cumsum([n for _, n in single.most_common()]), 1) if c >= COVERED * single.total())
    return single, f"{len(single):4} kinds, {covering:3} cover {COVERED:.0%}; {entropy(single):.2f} bits a letter, {entropy(double) - entropy(left):.2f} after the letter before"


def report(name, lines, show=str):
    print(f"\n## {name}")
    for use_space in (False, True):
        chosen, inside, over = best_split(lines, use_space)
        sets = [" ".join(show(s) for s in list(chosen)[:SPLIT_SIGNS] if chosen[s] == x) for x in (1, -1)]
        print(f"  split by turns {'over spaces too' if use_space else 'inside words   '}: inside {inside:.1%}, over the space {over:.1%}   {{ {sets[0]} }}  {{ {sets[1]} }}")
        for first in (1, -1):
            single, text = described(letters(lines, chosen, first, use_space))
            print(f"     letter = {'first' if first == 1 else 'second'} set + other: {text}   " + " ".join(show(x) for x, _ in single.most_common(SHOWN_LETTERS)))


def main():
    rng, shapes = random.Random(SEED), {}
    for hand in "AB":
        shapes[hand] = [line for place, line in LINES.items() if LANGUAGE[place[0]] == hand and len(line) > 1]
        lines = [[signs(w) for w in line] for line in shapes[hand]]
        report(f"Voynich, Currier {hand}", lines, eva)
        report(f"Voynich, Currier {hand}, front mark off", [[signs(FRONT.sub("", w)) for w in line] for line in shapes[hand]], eva)
        report(f"Voynich, Currier {hand}, signs stirred inside each word", [[rng.sample(w, len(w)) for w in line] for line in lines], eva)
    for language in ("Latin", "Bavarian"):
        words = [spelled([w], FULL) for w in LANGUAGES[language][:20000]]
        rows = [[w for w in words[i:i + 9] if w] for i in range(0, len(words), 9)]
        report(f"{language}, plain letters", rows)
        single, text = described([[x for w in r for x in w] for r in rows])
        print(f"     real letters: {text}")
        cipher = [rune_cipher(r, rng) for r in rows]
        report(f"{language} in a rune cipher, two signs for some numbers", cipher)


if __name__ == "__main__":
    main()
