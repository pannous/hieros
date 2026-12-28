#!/usr/bin/env python3
"""Which edges of two neighbouring words are tied? (night shift, 2026-12-28)
Idea: if each word is written backwards, the joint of the plain text (end of one word, start of the next) turns up between the START of one
Voynich word and the END of the next; if the whole line is written backwards it stays end-to-start but the roles swap. A shift that carries
over from word to word could also tie start to start or end to end.
Measure: bits above the same words dealt inside their line, for all four pairs of edges (last/first sign of word i, last/first sign of word i+1),
in Currier A and B and in Latin, Bavarian and German recipes as written, with each word reversed, and with the word order of each line reversed.
The languages are cut into lines of LINE words.
Follow-ups (user's choice, 2026-12-28):
"examples": the pairs of ending and next first sign that come most above chance, with glyphs.
"second": is first i -> first i+1 only passed on through the joint? Bits above dealt with the last sign of word i held (and
last i -> last i+1 with the first sign of word i+1 held).
"planted": Latin enciphered with shifts that carry on: by the plain letter before (over the space too), by the cipher letter before
(autokey), and only over the space (the first letter of a word moved by the last plain letter of the word before).
"chinese": Chinese syllables (Journey to the West) in Min, Wu, Hakka, Cantonese and Tang readings, and Tibetan syllables, as words;
with "shifted" too, the Chinese readings enciphered with the same three carried shifts as "planted" (user's choice).
usage: PYTHONPATH=. python3 word_edges.py [examples|second|planted|chinese [shifted]] > word_edges[_mode].out"""
import random
import sys
from collections import Counter

from far_phrases import hands
from free_spellings import one_sign
from own_or_next import LANGUAGES
from place_tables import bits

SEED, DEALS, LINE = 1, 10, 10
SHOWN, COMMON = 12, 30  # examples: how many pairs, and how often a pair must occur
CHINESE_BOOK = "西遊記"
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


def given(lines, left, right, held):
    """bits that edge `left` of word i tells about edge `right` of word i+1 beyond what `held` (a function of the pair) tells"""
    triples = [(EDGES[left](a), EDGES[right](b), held(a, b)) for line in lines for a, b in zip(line, line[1:])]
    total = 0.0
    for key, count in Counter(h for _, _, h in triples).items():
        total += count / len(triples) * bits([(x, y) for x, y, h in triples if h == key])
    return total


def cut(words):
    words = [w for w in words if w]
    return [words[i:i + LINE] for i in range(0, len(words) - LINE, LINE)]


def voynich():
    return {f"Currier {hand}": [[one_sign(w) for w in line if one_sign(w)] for line in lines.values()] for hand, lines in hands().items()}


def table(texts, rng):
    print(f"millibits above the same words dealt inside the line; columns: {'  '.join(f'{a} i -> {b} i+1' for a, b in PAIRS)}")
    for name, lines in texts.items():
        lines = [line for line in lines if len(line) >= 2]
        for writing, turn in WRITINGS.items():
            report(f"{name}, {writing}", [turn(line) for line in lines], rng)


def examples():
    from free_spellings import eva
    from homonyms import glyphs
    for name, lines in voynich().items():
        pairs = Counter((a[-1], b[0]) for line in lines for a, b in zip(line, line[1:]))
        lasts, firsts, n = Counter(), Counter(), sum(pairs.values())
        for (a, b), c in pairs.items():
            lasts[a] += c
            firsts[b] += c
        ratio = {p: c * n / (lasts[p[0]] * firsts[p[1]]) for p, c in pairs.items() if c >= COMMON}
        print(f"\n## {name}: {n} joints; pairs seen {COMMON}+ times, times as often as chance")
        for label, order in (("most above chance", True), ("most below chance", False)):
            print(label)
            for (a, b) in sorted(ratio, key=ratio.get, reverse=order)[:SHOWN]:
                words = Counter((x, y) for line in lines for x, y in zip(line, line[1:]) if x[-1] == a and y[0] == b).most_common(3)
                shown = ", ".join(f"{eva(x)} {eva(y)} {glyphs(eva(x))} {glyphs(eva(y))}" for (x, y), _ in words)
                print(f"  -{eva(a):3} {glyphs(eva(a))} | {eva(b):3}- {glyphs(eva(b))}  {ratio[(a, b)]:4.2f}x  {pairs[(a, b)]:5}   {shown}")


def second(rng):
    print("millibits above dealt: first i -> first i+1 with last i held; last i -> last i+1 with first i+1 held")
    texts = voynich() | {name: cut(words) for name, words in LANGUAGES.items()}
    for name, lines in texts.items():
        lines = [line for line in lines if len(line) >= 2]
        cells = []
        for left, right, held in (("first", "first", lambda a, b: a[-1]), ("last", "last", lambda a, b: b[0])):
            dealt = [given([rng.sample(l, len(l)) for l in lines], left, right, held) for _ in range(DEALS)]
            cells.append(1000 * (given(lines, left, right, held) - sum(dealt) / DEALS))
        print(f"{name:20} {cells[0]:7.1f} {cells[1]:7.1f}")


def enciphered(lines, rule):
    letters = sorted({x for line in lines for w in line for x in w})
    place = {x: i for i, x in enumerate(letters)}
    out = []
    for line in lines:
        plain_before = cipher_before = None
        new_line = []
        for word in line:
            new = ""
            for k, x in enumerate(word):
                step = {"plain letter before": plain_before, "cipher letter before": cipher_before,
                        "only over the space": plain_before if k == 0 else None}[rule]
                c = letters[(place[x] + place[step]) % len(letters)] if step is not None else x
                new += c
                plain_before, cipher_before = x, c
            new_line.append(new)
        out.append(new_line)
    return out


RULES = {"plain letter before": "shift by the plain letter before", "cipher letter before": "shift by the cipher letter before",
         "only over the space": "shift only over the space"}


def with_shifts(name, lines):
    return {name: lines} | {f"{name}, {label}": enciphered(lines, rule) for rule, label in RULES.items()}


def planted(rng):
    table(with_shifts("Latin", cut(LANGUAGES["Latin"])), rng)


def chinese(rng):
    from chinese_varieties import CORE, readings
    from entropy_languages import CHINESE, han, tibetan
    text = han(CHINESE[CHINESE_BOOK])
    texts = {}
    for name, source in CORE.items():
        known = readings(source)
        lines = cut([known[c] for c in text if c in known])
        texts |= with_shifts(name, lines) if "shifted" in sys.argv else {f"{name} ({CHINESE_BOOK})": lines}
    if "shifted" not in sys.argv:
        texts["Tibetan syllables"] = cut("".join(tibetan()).split())
    table(texts, rng)


def main():
    rng = random.Random(SEED)
    if "examples" in sys.argv:
        return examples()
    if "second" in sys.argv:
        return second(rng)
    if "planted" in sys.argv:
        return planted(rng)
    if "chinese" in sys.argv:
        return chinese(rng)
    table(voynich() | {name: cut(words) for name, words in LANGUAGES.items()}, rng)


if __name__ == "__main__":
    main()
