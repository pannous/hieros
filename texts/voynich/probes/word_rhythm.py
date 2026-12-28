#!/usr/bin/env python3
"""The same word one place later (A x A) is 1.4-1.9x as common as the hand's word pairs make (far_phrases.py again); in Latin, Bavarian and German it
is rarer (0.7-0.9x). Three follow-ups (user's choice, 2026-12-28):
"page": the pair chain built page by page, so that a page's favourite words cannot make the excess.
"streams": two texts woven word by word (odd and even words)? Then a word tells more about the word two places on than about its neighbour. Bits that
word i tells about word i+1 and about word i+2, above the same words dealt inside their line; beside it Latin, Bavarian and German as written and
with two halves of the text woven word by word.
"swing": a shift that swings forward and back, so that every second word comes back to the same setting: pairs at one and at two places that are
ring turns of each other (turn 1-12 on the 13-place ring, not 0), above the same words dealt inside their line.
usage: PYTHONPATH=. python3 word_rhythm.py > word_rhythm.out"""
import math
import random
from collections import Counter, defaultdict

from far_phrases import chained, hands, in_lines, returns
from own_or_next import LANGUAGES
from page_turn import RING, signs, turned

SEED, DEALS = 1, 10


def by_page(lines, rng):
    pages = defaultdict(dict)
    for place, line in lines.items():
        pages[place[0]][place] = line
    out = {}
    for page in pages.values():
        out.update(chained(page, rng))
    return out


def information(lines, lag):
    pairs = Counter((a, b) for line in lines.values() for a, b in zip(line, line[lag:]))
    left, right, n = Counter(), Counter(), pairs.total()
    for (a, b), k in pairs.items():
        left[a] += k
        right[b] += k
    return sum(k * math.log2(k * n / (left[a] * right[b])) for (a, b), k in pairs.items()) / n


def turns(lines, lag):
    shaped = {}
    count = 0
    for line in lines.values():
        for a, b in zip(line, line[lag:]):
            if a == b or len(a) != len(b):
                continue
            x, y = shaped.setdefault(a, signs(a)), shaped.setdefault(b, signs(b))
            count += any(turned(x, step) == y for step in range(1, len(RING)))
    return count


def dealt(lines, rng):
    return {k: rng.sample(v, len(v)) for k, v in lines.items()}


def woven(words):
    half = len(words) // 2
    return [w for pair in zip(words[:half], words[half:]) for w in pair]


def main():
    rng = random.Random(SEED)
    voynich = {f"Voynich {h}": lines for h, lines in hands().items()}
    print("## page: A x A and A A per 1,000 places, real against the pair chain of the whole hand and of each page")
    for name, lines in voynich.items():
        real = returns(lines)
        hand = [returns(chained(lines, rng)) for _ in range(DEALS)]
        page = [returns(by_page(lines, rng)) for _ in range(DEALS)]
        mean = lambda xs, i: sum(x[i] for x in xs) / len(xs)
        print(f"{name:12} A x A {real[0]:5.1f}  hand chain {mean(hand, 0):5.1f}  page chain {mean(page, 0):5.1f}     A A {real[1]:5.1f}  hand {mean(hand, 1):5.1f}  page {mean(page, 1):5.1f}")
    texts = dict(voynich)
    for language, words in LANGUAGES.items():
        texts[language] = in_lines([w.lower() for w in words], voynich["Voynich B"])
        texts[f"{language}, two halves woven"] = in_lines(woven([w.lower() for w in words[:2 * 23062]]), voynich["Voynich B"])
    print("\n## streams: bits word i tells about word i+1 and i+2, above the words dealt inside their line")
    for name, lines in texts.items():
        chance = [dealt(lines, rng) for _ in range(DEALS)]
        row = []
        for lag in (1, 2):
            row.append(information(lines, lag) - sum(information(c, lag) for c in chance) / DEALS)
        print(f"{name:34} next word {row[0]:+.3f}   two on {row[1]:+.3f}   ratio {row[1] / row[0]:5.2f}")
    print("\n## swing: pairs of words that are ring turns of each other (turn 1-12), real against dealt inside the line")
    for name, lines in voynich.items():
        chance = [dealt(lines, rng) for _ in range(DEALS)]
        print(f"{name:12} " + "   ".join(f"{lag} on: {turns(lines, lag):5} against {sum(turns(c, lag) for c in chance) / DEALS:7.1f}" for lag in (1, 2)))


if __name__ == "__main__":
    main()
