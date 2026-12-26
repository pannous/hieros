#!/usr/bin/env python3
"""One syllable written in many ways: which signs are free? (night shift 2026-12-26, after fact number two)
If a Voynich word is a syllable, 8,247 different words must be a few hundred syllables in many spellings: free signs, filler at the front or
the end, several signs for one sound. No key is needed to look for that: neighbouring syllables of a text know each other, free signs hide
this. So signs are dropped (everywhere, first, last), runs shortened and signs put together, step by step, always the change after which
neighbouring words know most about each other. Found on every other page, measured on the pages between. Chance = the same words dealt again
inside their page. Beside it real syllables in as many free spellings, and the Voynich words dealt inside their page.
usage: PYTHONPATH=. python3 free_spellings.py > free_spellings.out"""
import random
import re
from collections import Counter
from itertools import groupby
from multiprocessing import Pool

import numpy as np

from letter_per_word import LANGUAGE
from own_or_next import FULL, LANGUAGES, SHOWN, spelled
from spell_key_without_x import LINES

DEALS, SEED, STEPS, LEAST_GAIN, LONGEST_PHRASE, SHOWN_PHRASES = 4, 1, 16, .003, 4, 12
BENCHES = {"cth": "T", "ckh": "K", "cph": "P", "cfh": "F", "ch": "C", "sh": "S"}
SYLLABLE = re.compile(r"[^AEIOUY]*[AEIOUY]+(?:[^AEIOUY]+$|[^AEIOUY](?=[^AEIOUY]))?|[^AEIOUY]+$")
FRONT, BACK, SECOND_VOWEL = ["", "1", "2", "3"], ["", "4", "5", "6", "7"], dict(zip("AEIOU", "aeiou"))


def one_sign(word):
    for bench, sign in BENCHES.items():
        word = word.replace(bench, sign)
    return word


def eva(word):
    return "".join({v: k for k, v in BENCHES.items()}.get(x, x) for x in word)


def changes(signs):
    """every single step: name → what it does to a word"""
    out = {}
    for x in signs:
        out[f"{x} dropped"] = lambda w, x=x: w.replace(x, "")
        out[f"first {x} dropped"] = lambda w, x=x: w.removeprefix(x)
        out[f"last {x} dropped"] = lambda w, x=x: w.removesuffix(x)
        out[f"{x} once"] = lambda w, x=x: re.sub(f"{x}+", x, w)
        for y in signs:
            if x < y:
                out[f"{x} = {y}"] = lambda w, x=x, y=y: w.replace(x, y)
    return out


class Text:
    """words with their pages; neighbours only inside a line"""
    def __init__(self, places, lines):
        self.places, self.lines = places, lines
        self.kinds = sorted({w for line in lines for w in line})
        number = {w: i for i, w in enumerate(self.kinds)}
        pairs = [(p, number[a], number[b]) for p, line in zip(places, lines) for a, b in zip(line, line[1:])]
        pages = {p: i for i, p in enumerate(dict.fromkeys(places))}
        self.page = np.array([pages[p] for p, _, _ in pairs])
        self.left, self.right = np.array([a for _, a, _ in pairs]), np.array([b for _, _, b in pairs])
        rng = np.random.default_rng(SEED)
        self.deals = [np.lexsort((rng.random(len(pairs)), self.page)) for _ in range(DEALS)]
        self.own = np.argsort(self.page, kind="stable")
        self.half = self.page % 2 == 0

    def link(self, forms, half):
        """bits a word tells about the next, above the same page dealt again"""
        number = {}
        codes = np.array([number.setdefault(f, len(number)) for f in forms])
        keep = self.half[self.own] == half
        left, right = codes[self.left[self.own]][keep], codes[self.right[self.own]][keep]
        chance = [codes[self.right[d]][keep] for d in self.deals]
        size = len(number)
        spread = lambda b: (lambda n: (n * np.log2(n)).sum() / n.sum())(np.unique(left.astype(np.int64) * size + b, return_counts=True)[1])
        return spread(right) - sum(map(spread, chance)) / DEALS


def simplify(job):
    name, places, lines = job
    text = Text(places, lines)
    forms, steps = list(text.kinds), []
    begin = now = text.link(forms, True)
    start_held = text.link(forms, False)
    while len(steps) < STEPS:
        options = changes(sorted(set("".join(forms))))
        score, step = max((text.link([do(w) for w in forms], True), n) for n, do in options.items())
        if score < now + LEAST_GAIN:
            break
        forms, now = [options[step](w) for w in forms], score
        steps.append((step, score, text.link(forms, False), len(set(forms))))
    return name, len(text.kinds), begin, start_held, steps, dict(zip(text.kinds, forms))


def syllables(language):
    return [s for w in LANGUAGES[language] for s in SYLLABLE.findall(spelled([w], FULL))]


def in_lines(units, shape):
    source = iter(units)
    return [[x for _, x in zip(line, source)] for line in shape]


def freely(units, rng):
    return [rng.choice(FRONT) + "".join(SECOND_VOWEL.get(x, x) if rng.random() < .5 else x for x in u) + rng.choice(BACK) for u in units]


def carried(lines):
    """the last letter of the word before moves the first letter of the next one on"""
    return [[w if not i else FULL[(FULL.index(w[0]) + FULL.index(line[i - 1][-1])) % len(FULL)] + w[1:] for i, w in enumerate(line)] for line in lines]


def phrases(lines):
    """rows of two and more kinds that come back, longest first"""
    count = Counter()
    for line in lines:
        for n in range(3, LONGEST_PHRASE + 1):
            count.update(tuple(line[i:i + n]) for i in range(len(line) - n + 1))
    return [(p, n) for p, n in count.most_common() if n > 1 and len(set(p)) == len(p)]


def main():
    rng, jobs = random.Random(SEED), []
    for hand in "AB":
        chosen = [(place, [one_sign(w) for w in line]) for place, line in LINES.items() if LANGUAGE[place[0]] == hand and len(line) > 1]
        places, lines = [p[0] for p, _ in chosen], [line for _, line in chosen]
        dealt = []
        for _, page in groupby(chosen, key=lambda x: x[0][0]):
            page = [line for _, line in page]
            words = [w for line in page for w in line]
            rng.shuffle(words)
            dealt += in_lines(words, page)
        jobs += [(f"Voynich {hand}", places, lines), (f"Voynich {hand}, words dealt inside the page", places, dealt)]
    size = sum(map(len, lines))
    for language in ("Latin", "Bavarian"):
        units = syllables(language)[:size]
        whole = [w for x in LANGUAGES[language] if (w := spelled([x], FULL))][:size]
        moved = carried(in_lines(units, lines))
        jobs += [(f"{language} whole words", places, in_lines(whole, lines)), (f"{language} syllables, first letter moved by the word before", places, moved),
                 (f"{language} syllables, moved and in free spellings", places, [freely(line, rng) for line in moved]),
                 (f"{language} syllables", places, in_lines(units, lines)), (f"{language} syllables, free spellings", places, in_lines(freely(units, rng), lines))]
    with Pool() as pool:
        results = pool.map(simplify, jobs, chunksize=1)
    for name, kinds, begin, held, steps, _ in results:
        print(f"\n## {name}\n  as written: {kinds} different, link {begin:.3f}, other pages {held:.3f}")
        for step, score, other, left in steps:
            print(f"  {eva(step.split()[0]) if len(step.split()[0]) == 1 else step.split()[0]} {' '.join(eva(x) if len(x) == 1 else x for x in step.split()[1:]):18} {left:5} different, link {score:.3f}, other pages {other:.3f}")
    for (name, _, _, _, _, form), (_, places, lines) in zip(results, jobs):
        if name in ("Voynich A", "Voynich B", "Latin syllables, free spellings"):
            show = eva if name.startswith("V") else str
            read = [[show(form[w]) or "·" for w in line] for line in lines]
            print(f"\n## {name}: rows that come back\n  " + "\n  ".join(f"{n:3} x {' '.join(p)}" for p, n in phrases(read)[:SHOWN_PHRASES]))
            if name.startswith("V"):
                numbers = [k for k, line in LINES.items() if LANGUAGE[k[0]] == name[-1] and len(line) > 1]
                print("\n".join(f"  {k[0]}.{k[1]:<3} {' '.join(map(eva, line))}\n         {' '.join(r)}" for k, line, r in zip(numbers, lines, read) if k in SHOWN))


if __name__ == "__main__":
    main()
