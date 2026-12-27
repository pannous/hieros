#!/usr/bin/env python3
"""Do the Voynich units fall into couples? (user's choice 2026-12-27, night shift) Cut into units (any o a y e-run before one other sign: ok, ol,
ed, eed, aiin, ar, ch …), the Voynich has about 32 common units where Latin has 16 common letters: perhaps two spellings for each letter.
Two spellings of one letter are followed by the same things. If the unit before chooses which one is written, they stand after different things.
For every pair of common units: likeness of what follows them (after) and of what stands before them (before), cosine of the counts within the
line. The pairs are matched greedily, most alike after first. Beside it Latin and German with two spellings for every letter, chosen by the letter
before (vowel or not) or freely, and as written.
usage: PYTHONPATH=. python3 couples.py > couples.out"""
import math
import random
import re
from collections import Counter

from free_spellings import one_sign
from letter_per_word import LANGUAGE
from own_or_next import FULL, LANGUAGES, spelled
from spell_key_without_x import LINES

SEED, COVERED, SHOWN = 1, .95, 20
SIGN = re.compile(r"i+[nrlm]?|e+|.")
HOLDING = {"o", "a", "y"}
VOWELS = set("AEIOU")


def units(word):
    out, held = [], ""
    for x in SIGN.findall(one_sign(word)):
        if x in HOLDING or x[0] == "e":
            held += x
        else:
            out.append(held + x)
            held = ""
    return out + [held] * bool(held)


def likeness(a, b):
    return sum(n * b[k] for k, n in a.items()) / math.sqrt(sum(n * n for n in a.values()) * sum(n * n for n in b.values()))


def couples(name, lines):
    count = Counter(u for line in lines for u in line)
    common, total = [], 0
    for u, n in count.most_common():
        if total >= COVERED * count.total():
            break
        common.append(u)
        total += n
    after, before = {u: Counter() for u in common}, {u: Counter() for u in common}
    for line in lines:
        for a, b in zip(line, line[1:]):
            if a in after:
                after[a][b] += 1
            if b in before:
                before[b][a] += 1
    pairs = sorted(((likeness(after[u], after[v]), likeness(before[u], before[v]), u, v) for i, u in enumerate(common) for v in common[i + 1:]), reverse=True)
    used, matched = set(), []
    for r, l, u, v in pairs:
        if u not in used and v not in used:
            used |= {u, v}
            matched.append((r, l, u, v))
    half = matched[:len(common) // 4]
    print(f"\n## {name}: {len(common)} units cover 95 %; best half of the matched pairs: after {sum(m[0] for m in half) / len(half):.2f}, before {sum(m[1] for m in half) / len(half):.2f}")
    print("   " + "   ".join(f"{u}/{v} {r:.2f} {l:.2f}" for r, l, u, v in matched[:SHOWN]))


def two_spellings(text, rng, chosen):
    out, before = [], ""
    for x in text:
        second = (before in VOWELS) if chosen else rng.random() < .5
        out.append(x + "'" * second)
        before = x
    return out


rng = random.Random(SEED)
for hand in "AB":
    couples(f"Voynich {hand} (pair: after, before)", [[u for w in line for u in units(w)] for (folio, _), line in LINES.items() if LANGUAGE.get(folio) == hand])
for language, words in LANGUAGES.items():
    text = spelled(words, FULL)[:60000]
    lines = [text[i:i + 30] for i in range(0, len(text), 30)]
    couples(f"{language} as written", [list(x) for x in lines])
    couples(f"{language}, two spellings, chosen by the letter before", [two_spellings(x, rng, True) for x in lines])
    couples(f"{language}, two spellings, free", [two_spellings(x, rng, False) for x in lines])
