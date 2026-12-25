#!/usr/bin/env python3
"""Partner's question: e-strokes counted as vowels (dot cipher). Consonant from the ring (line before), vowel from the number of
e-strokes in one of several orders, a/o as further vowels, ending dropped or read. Words are matched FUZZY against the Latin
vocabulary (edit distance <= 1 for 4+ letters, exact below); side note: the same with the stroke values stirred."""
import itertools
import random
import re
import sys
from collections import Counter, defaultdict

from ring_syllables import LATIN_WORDS
from voynich_corpus import tokens

OPEN = {"k": "F", "t": "M", "p": "P", "f": "PH", "ch": "S", "sh": "SC", "cth": "ST", "ckh": "SC", "cph": "SP", "cfh": "SPH",
        "d": "B", "s": "N", "l": "L", "r": "R", "": ""}
ORDERS = {"Boniface I A E": "IAE", "alphabetic A E I": "AEI", "E I A": "EIA", "A I E": "AIE"}
OA = {"o and a as O, U": ("O", "U"), "o and a as O, A": ("O", "A"), "o and a as U, A": ("U", "A")}
ENDINGS = {"ending dropped": {}, "Latin endings": {"y": "US", "dy": "T", "aiin": "UM", "ain": "AM", "l": "L", "r": "R", "n": "N",
           "iin": "M", "in": "N", "s": "S", "m": "M", "d": "D", "o": "O", "ey": "ES", "eey": "IS"}}
SYLLABLE = re.compile(r"(?:qo|o|y)?(c[ktpf]h|[ktpf](?:[cs]h)?|[cs]h|[dslr])?(e{1,3})?([ao])?(i*n|i*r|dy|y|l|r|m|s|d)?$")
SAMPLES, SHOWN = ["f1r", "f78r", "f103r"], 16


def read(word, vowels, oa, endings):
    m = SYLLABLE.match(word)
    if not m:
        return None
    opening, strokes, extra, ending = m.groups()
    opening = OPEN.get(opening or "", "")
    if len(opening) > 1 and opening[1] in "HSC" and opening not in ("SC", "ST", "SP"):
        opening = opening[0]
    vowel = (vowels[len(strokes) - 1] if strokes else "") + ({"o": oa[0], "a": oa[1]}[extra] if extra else "")
    return opening + vowel + endings.get(ending or "", "")


def near(word, vocab, by_length):
    if word in vocab:
        return True
    if len(word) < 4:
        return False
    for other in by_length[len(word)] | by_length[len(word) - 1] | by_length[len(word) + 1]:
        if distance1(word, other):
            return True
    return False


def distance1(a, b):
    if len(a) == len(b):
        return sum(x != y for x, y in zip(a, b)) <= 1
    if len(a) > len(b):
        a, b = b, a
    return any(a == b[:i] + b[i + 1:] for i in range(len(b)))


def main():
    vocab = {w for w, n in Counter(LATIN_WORDS).items() if n >= 2}
    by_length = defaultdict(set)
    for w in vocab:
        by_length[len(w)].add(w)
    lines = defaultdict(list)
    for t in tokens():
        if t.locus == "P":
            lines[t.folio].append(t.word)
    words = [w for page in lines.values() for w in page]
    common = Counter(words).most_common(400)
    total = sum(n for _, n in common)
    results = []
    for (on, order), (an, oa), (en, endings) in itertools.product(ORDERS.items(), OA.items(), ENDINGS.items()):
        hits = Counter()
        for w, n in common:
            r = read(w, order, oa, endings)
            if r and near(r, vocab, by_length):
                hits[w, r] = n
        results.append((sum(hits.values()) / total, on, an, en, hits))
    results.sort(key=lambda r: -r[0])
    for share, on, an, en, hits in results:
        print(f"{share:6.1%}  {on:18} {an:18} {en:15}  " + " ".join(f"{w}={r}" for (w, r), _ in hits.most_common(12)))
    share, on, an, en, _ = results[0]
    order, oa, endings = ORDERS[on], OA[an], ENDINGS[en]
    print(f"\nbest: {on}, {an}, {en}")
    for folio in SAMPLES:
        print(f"  {folio:6} " + " ".join(lines[folio][:SHOWN]))
        print(f"  {'':6} " + " ".join(read(w, order, oa, endings) or "?" for w in lines[folio][:SHOWN]))


if __name__ == "__main__":
    sys.exit(main())
