#!/usr/bin/env python3
"""One model word per paragraph, every word a variation of it, the variation is the message (night shift 2026-12-26; follow-up of
ring_syllables.py --changes, which measured each word against the word before).
1 is there a model word? likeness of a paragraph's words to its own candidate, beside the candidates of the other paragraphs nearby
2 does the likeness fade down the paragraph (copying from word to word) or stay (always the same model)?
3 read by eye: what each word changes, as ring letters, one letter back (Isidore), and as steps on the ring; forwards and from the right.
usage: PYTHONPATH=. python3 model_word.py > model_word.out"""
import difflib
import math
import random
from collections import Counter
from functools import cache
from statistics import mean

from ring_syllables import ISIDORE_LATIN, RING_LETTERS, change, shifted
from voynich_corpus import tokens

MIN_WORDS, NEAR, SEED = 24, 6, 1
SHOWN = ("f1r", "f3r", "f49v", "f78r", "f103r", "f116r")
SHOWN_LINES = 4
PLAIN = RING_LETTERS | {"o": "O", "a": "A", "n": "N", "i": "I", "e": "E", "C": "S", "S": "S", "q": "Q"}


def paragraphs():
    """[(folio, first line, language, lines)]"""
    found = []
    for t in tokens():
        if t.locus != "P" or not t.word.isalpha():
            continue
        if not found or found[-1][0] != t.folio or (t.para_start and t.line not in found[-1][3]):
            found.append((t.folio, t.line, t.L, {}))
        found[-1][3].setdefault(t.line, []).append(t.word)
    return [p for p in found if sum(map(len, p[3].values())) >= MIN_WORDS]


@cache
def likeness(a, b):
    return difflib.SequenceMatcher(None, a, b, False).ratio()


def most_central(words):
    kinds = Counter(words)
    return max(kinds, key=lambda w: sum(n * likeness(w, v) for v, n in kinds.items()))


# every candidate is chosen from the first half; the second half is what it is measured on
CANDIDATES = {"first word": lambda half: half[0], "first word without its opening gallows": lambda half: half[0].lstrip("ptkf") or half[0],
              "second word": lambda half: half[1], "most frequent word": lambda half: Counter(half).most_common(1)[0][0], "most central word": most_central}


def halves(paragraph):
    words = [w for line in paragraph[3].values() for w in line]
    return words[:len(words) // 2], words[len(words) // 2:]


def told(run):
    single, pairs = Counter(run), Counter(zip(run, run[1:]))
    return sum(n / len(run) * math.log2(n * len(run) / single[a] / single[b]) for (a, b), n in pairs.items())


def is_there_a_model(texts):
    print("## 1 Likeness (0-1) of the second half of a paragraph to the candidate from its first half")
    for name, choose in CANDIDATES.items():
        own, near, wins = [], [], 0
        for i, p in enumerate(texts):
            rest = halves(p)[1]
            others = [q for q in texts[max(0, i - NEAR):i] + texts[i + 1:i + 1 + NEAR] if q[2] == p[2]]
            if not others:
                continue
            own.append(mean(likeness(choose(halves(p)[0]), w) for w in rest))
            near.append(mean(likeness(choose(halves(q)[0]), w) for q in others for w in rest))
            wins += own[-1] > near[-1]
        print(f"  {name:40} own {mean(own):.3f}   nearby paragraphs {mean(near):.3f}   own closer in {wins} of {len(own)} ({wins / len(own):.0%})")


def does_it_fade(texts):
    print("\n## 2 Likeness to an earlier word, by distance in words, same paragraph")
    steps = (1, 2, 3, 5, 8, 12, 20, 30, 45)
    for name, at in (("to the first word", lambda words, d: [(words[0], words[d])] if d < len(words) else []),
                     ("to any word", lambda words, d: list(zip(words, words[d:])))):
        runs = [sum(halves(p), []) for p in texts]
        print(f"  {name:18} " + "  ".join(f"{d}: {mean(likeness(a, b) for words in runs for a, b in at(words, d)):.3f}" for d in steps))


def ring_steps(out, put):
    old, new = ([x for x in signs if x in RING_LETTERS] for signs in (out, put))
    return "".join(ISIDORE_LATIN[(ISIDORE_LATIN.index(RING_LETTERS[b]) - ISIDORE_LATIN.index(RING_LETTERS[a]) - 1) % 17] for a, b in zip(old, new))


WAYS = {"signs put in": lambda out, put: "".join(PLAIN.get(x, "") for x in put),
        "ring signs put in, one letter back": lambda out, put: "".join(shifted(RING_LETTERS[x], -1, ISIDORE_LATIN) for x in put if x in RING_LETTERS),
        "ring signs put in, one letter on": lambda out, put: "".join(shifted(RING_LETTERS[x], 1, ISIDORE_LATIN) for x in put if x in RING_LETTERS),
        "ring signs taken out": lambda out, put: "".join(RING_LETTERS[x] for x in out if x in RING_LETTERS),
        "steps on the ring from the model's sign to the new one": ring_steps}


def read(texts):
    print("\n## 3 What each word changes against the most central word of its paragraph")
    rng = random.Random(SEED)
    models = [most_central(sum(halves(p), [])) for p in texts]
    for name, way in WAYS.items():
        run = "".join(way(*change(m, w)) for p, m in zip(texts, models) for w in sum(halves(p), []))
        stirred = "".join(way(*change(m, w)) for p, m in zip(texts, models) for line in p[3].values() for w in rng.sample(line, len(line)))
        print(f"\n### {name}: {len(run)} letters; one tells {told(run):.3f} bits about the next, stirred {told(stirred):.3f}; " + " ".join(f"{x}{n / len(run):.0%}" for x, n in Counter(run).most_common(8)))
        for folio in SHOWN:
            p, m = next((p, m) for p, m in zip(texts, models) if p[0] == folio)
            print(f"  {folio} model {m}")
            for number, line in list(p[3].items())[:SHOWN_LINES]:
                letters = [way(*change(m, w)) for w in line]
                print(f"    .{number:<3} {' '.join(x or '-' for x in letters):70} | from the right: {''.join(letters)[::-1]}")


if __name__ == "__main__":
    texts = paragraphs()
    print(f"{len(texts)} paragraphs of {MIN_WORDS} words or more; most central words: " + ", ".join(f"{w} {n}" for w, n in Counter(most_central(sum(halves(p), [])) for p in texts).most_common(20)) + "\n")
    is_there_a_model(texts)
    does_it_fade(texts)
    read(texts)
