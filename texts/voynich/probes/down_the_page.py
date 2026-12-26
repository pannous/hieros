#!/usr/bin/env python3
"""A message at fixed places, read down the page (night shift 2026-12-26): the first sign of every line, the last, the first sign of the second word …
Neighbouring lines avoid the same first sign and lines two apart like it (notes/facts.md): letters of a text do that as well. But a text also has firm
partners among DIFFERENT letters. So: how much does a sign tell about the one in the next line, above the same signs dealt again inside the page, for all
pairs and for the pairs of different signs only? Beside it Latin and Bavarian, one letter a line, letters put together until as few as the Voynich's.
Last, the first signs through the ring (own line, Isidore's next letter, letter before; down and up the page): the longest Latin words, beside dealt ones.
usage: PYTHONPATH=. python3 down_the_page.py > down_the_page.out
"avoid": the same for the first sign only, with a fairer chance level: the signs of a page dealt so that equal signs meet as rarely as they do in the
original, and without the first line of a paragraph (tall signs). What is left over must come from partners among different signs.
PYTHONPATH=. python3 down_the_page.py avoid > down_the_page_avoid.out"""
import math
import random
import sys
from collections import Counter, defaultdict

from free_spellings import LANGUAGES, one_sign, spelled
from letter_per_word import LANGUAGE
from own_or_next import FULL
from spell_key_without_x import LINES
from turn_back import VOYNICH_RING
from voynich_corpus import tokens

SWAPS, HALVINGS, FAIR_DEALS, KINDS = 20, 7, 40, 13
SEED, DEALS, STEPS, RARE, WORD, SHOWN, PARTNERS = 1, 200, (1, 2, 3), 20, 5, 10, 10
SEVENTEEN = "ABCDEFGILMNOPRSTU"
PLACES = {"first sign of the line": lambda line: line[0][0], "second sign of the line": lambda line: "".join(line)[1:2] or "-", "last sign of the line": lambda line: line[-1][-1],
          "sign before the last": lambda line: "".join(line)[-2:-1] or "-", "first sign, second word": lambda line: line[1][0], "first sign, third word": lambda line: line[2][0] if len(line) > 2 else "-",
          "last sign, first word": lambda line: line[0][-1]}


def told(columns, step, same=True):
    """bits a sign tells about the one step lines on"""
    pairs = Counter((a, b) for c in columns for a, b in zip(c, c[step:]) if same or a != b)
    n, left, right = sum(pairs.values()), Counter(), Counter()
    for (a, b), k in pairs.items():
        left[a] += k
        right[b] += k
    return sum(k / n * math.log2(k * n / left[a] / right[b]) for (a, b), k in pairs.items())


def equal(columns, step):
    return sum(a == b for c in columns for a, b in zip(c, c[step:]))


def dealt(columns, rng):
    return [rng.sample(c, len(c)) for c in columns]


def avoiding(pages, weight, rng):
    """the signs of every page (a list of columns) dealt again; every pair of equal neighbours is taken with this weight"""
    out = []
    for columns in pages:
        columns = [list(c) for c in columns]
        spots = [(i, k) for i, c in enumerate(columns) for k in range(len(c))]
        values = [x for c in columns for x in c]
        rng.shuffle(values)
        for (i, k), x in zip(spots, values):
            columns[i][k] = x
        touching = lambda i, k: sum(columns[i][k] == columns[i][m] for m in (k - 1, k + 1) if 0 <= m < len(columns[i]))
        for _ in range(SWAPS * len(spots)):
            (i, k), (j, m) = rng.choice(spots), rng.choice(spots)
            before = touching(i, k) + touching(j, m)
            columns[i][k], columns[j][m] = columns[j][m], columns[i][k]
            if rng.random() >= weight ** (touching(i, k) + touching(j, m) - before):
                columns[i][k], columns[j][m] = columns[j][m], columns[i][k]
        out.append(columns)
    return out


def left_over(name, pages, rng):
    few, flat = Counter(x for page in pages for c in page for x in c), lambda ps: [c for page in ps for c in page]
    pages = [[[x if few[x] >= RARE else "*" for x in c] for c in page] for page in pages]
    own, low, high = equal(flat(pages), 1), .001, 3.
    for _ in range(HALVINGS):
        middle = (low + high) / 2
        low, high = (middle, high) if sum(equal(flat(avoiding(pages, middle, rng)), 1) for _ in range(3)) / 3 < own else (low, middle)
    chance = [flat(avoiding(pages, (low + high) / 2, rng)) for _ in range(FAIR_DEALS)]
    cells = []
    for step in STEPS:
        for same in (True, False):
            others = [told(d, step, same) for d in chance]
            mean = sum(others) / FAIR_DEALS
            sd = (sum((x - mean) ** 2 for x in others) / FAIR_DEALS) ** .5
            cells.append(f"{told(flat(pages), step, same) - mean:6.3f} ({(told(flat(pages), step, same) - mean) / sd:4.1f})")
    print(f"{name:34} equal {own} (dealt {sum(equal(d, 1) for d in chance) / FAIR_DEALS:.0f})  " + "  ".join(cells))
    partners(flat(pages), chance, FAIR_DEALS)


def avoid():
    rng, opening, pages = random.Random(SEED), {(t.folio, t.line) for t in tokens() if t.para_start}, {}
    for hand in ("A", "B", "AB"):
        pages = {}
        for place, line in LINES.items():
            if LANGUAGE[place[0]] in hand:
                page = pages.setdefault(place[0], [[]])
                if place in opening:
                    page.append([])
                else:
                    page[-1].append(one_sign(line[0])[0])
        pages = [kept for page in pages.values() if sum(map(len, kept := [c for c in page if c])) > 3]
        left_over(f"Voynich {hand}", pages, rng)
    for language in LANGUAGES:
        text = iter(spelled(LANGUAGES[language], FULL))
        joined = {x: i % KINDS for i, x in enumerate(rng.sample(FULL, len(FULL)))}
        left_over(f"{language}, letters put together", [[[joined[next(text)] for _ in c] for c in page] for page in pages], rng)


def report(name, columns, rng):
    few = Counter(x for c in columns for x in c)
    columns = [[x if few[x] >= RARE else "*" for x in c] for c in columns]
    chance, cells = [dealt(columns, rng) for _ in range(DEALS)], []
    for step in STEPS:
        for same in (True, False):
            own, others = told(columns, step, same), [told(d, step, same) for d in chance]
            mean = sum(others) / DEALS
            sd = (sum((x - mean) ** 2 for x in others) / DEALS) ** .5
            cells.append(f"{own - mean:6.3f} ({(own - mean) / sd:4.1f})")
        cells.append(f"{equal(columns, step) / (sum(equal(d, step) for d in chance) / DEALS):4.2f}")
    print(f"{name:34} {len(set(x for c in columns for x in c)):2} signs  " + "  ".join(cells))
    return columns, chance


def partners(columns, chance, deals=DEALS):
    count = lambda cs: Counter(p for c in cs for p in zip(c, c[1:]))
    own, others = count(columns), count([c for d in chance for c in d])
    lift = {p: (own[p] - others[p] / deals) / math.sqrt(others[p] / deals + 1) for p in set(own) | set(others)}
    ranked = sorted(lift, key=lift.get)
    show = lambda ps: "   ".join(f"{a} over {b} {own[a, b]} ({others[a, b] / deals:.0f})" for a, b in ps)
    print("    liked:   " + show(ranked[::-1][:PARTNERS]) + "\n    avoided: " + show(ranked[:PARTNERS]))


def words_in(columns, vocabulary):
    """(length, word, column) of the vocabulary words that stand in the columns"""
    longest = max(map(len, vocabulary))
    return sorted(((n, text[i:i + n], place) for place, text in columns for n in range(WORD, longest + 1) for i in range(len(text) - n + 1) if text[i:i + n] in vocabulary), reverse=True)


def main():
    rng, pages, marks = random.Random(SEED), defaultdict(list), defaultdict(list)
    for (page, _), line in LINES.items():
        if len(line) > 1:
            pages[page].append([one_sign(w) for w in line])
    shape = {page: lines for page, lines in pages.items() if len(lines) > 3}
    print(f"bits a sign tells about the sign 1, 2, 3 lines on, above dealt (standard deviations): all pairs, different signs only; equal pairs / dealt\n{sum(map(len, shape.values()))} lines")
    columns = {name: [[place(line) for line in lines] for lines in shape.values()] for name, place in PLACES.items()}
    for name, column in columns.items():
        found = report(name, column, rng)
        if name.startswith("first sign of"):
            partners(*found)
    kinds = len({x for c in columns["first sign of the line"] for x in c})
    for language in LANGUAGES:
        text = iter(spelled(LANGUAGES[language], FULL))
        plain = [[next(text) for _ in lines] for lines in shape.values()]
        joined = {x: i % kinds for i, x in enumerate(rng.sample(FULL, len(FULL)))}
        report(f"{language}, a letter a line", plain, rng)
        report(f"{language}, letters put together", [[joined[x] for x in c] for c in plain], rng)
    vocabulary = {spelled([w], SEVENTEEN) for w, n in Counter(LANGUAGES["Latin"]).items() if n > 2}
    vocabulary = {w for w in vocabulary if len(w) >= WORD}
    print("\nlongest Latin words in the first signs, read through the ring (page); number of words found, in brackets in dealt pages")
    for shift, name in ((0, "own line"), (1, "Isidore's next letter"), (-1, "the letter before")):
        for way, turn in (("down", 1), ("up", -1)):
            read = lambda cs: [(page, "".join(SEVENTEEN[(VOYNICH_RING[x] + shift) % 17] for x in c if x in VOYNICH_RING)[::turn]) for page, c in zip(shape, cs)]
            own = words_in(read(columns["first sign of the line"]), vocabulary)
            chance = sum(len(words_in(read(dealt(columns["first sign of the line"], rng)), vocabulary)) for _ in range(SHOWN)) / SHOWN
            print(f"{name}, {way} the page: {len(own)} ({chance:.1f})  " + ", ".join(f"{w} {p}" for _, w, p in own[:SHOWN]))
            print("    " + "  ".join(f"{p} {t}" for p, t in read(columns["first sign of the line"])[:6]))


if __name__ == "__main__":
    avoid() if "avoid" in sys.argv else main()
