#!/usr/bin/env python3
"""Do the Voynich units fall into couples? (user's choice 2026-12-27, night shift) Cut into units (any o a y e-run before one other sign: ok, ol,
ed, eed, aiin, ar, ch …), the Voynich has about 32 common units where Latin has 16 common letters: perhaps two spellings for each letter.
Two spellings of one letter are followed by the same things. If the unit before chooses which one is written, they stand after different things.
For every pair of common units: likeness of what follows them (after) and of what stands before them (before), cosine of the counts within the
line. The pairs are matched greedily, most alike after first. Beside it Latin and German with two spellings for every letter, chosen by the letter
before (vowel or not) or freely, and as written.
usage: PYTHONPATH=. python3 couples.py > couples.out
"groups": three or more spellings for one letter. The common units are joined into groups while every pair inside a group is at least LIKE alike
in what follows (complete linkage); printed: how many groups, and the groups. Beside it texts with 1, 2 or 3 spellings for every letter, chosen
freely or by the letter before. PYTHONPATH=. python3 couples.py groups > couples_groups.out
"phrases": every group written as one letter, lines joined across the spaces: do phrases come back? Counted as in phrases_across_spaces.py (equal
stretches, words dealt inside the line as chance). Controls: Latin, Bavarian, German with 2 or 3 free spellings, grouped the same way from the data.
PYTHONPATH=. python3 couples.py phrases > couples_phrases.out"""
import math
import random
import re
import sys
from collections import Counter

from free_spellings import one_sign
from phrases_across_spaces import measured
from letter_per_word import LANGUAGE
from own_or_next import FULL, LANGUAGES, spelled
from spell_key_without_x import LINES

SEED, COVERED, SHOWN = 1, .95, 20
LIKE = .9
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


def contexts(lines):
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
    return common, after, before


def couples(name, lines):
    common, after, before = contexts(lines)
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


def groups(name, lines):
    common, after, _ = contexts(lines)
    like = {(u, v): likeness(after[u], after[v]) for u in common for v in common}
    clusters = [[u] for u in common]
    while True:
        best = max(((min(like[u, v] for u in a for v in b), i, j) for i, a in enumerate(clusters) for j, b in enumerate(clusters) if i < j), default=(0, 0, 0))
        if best[0] < LIKE:
            break
        _, i, j = best
        clusters[i] += clusters.pop(j)
    shown = sorted(clusters, key=len, reverse=True)
    print(f"{name:52} {len(common):3} units → {len(clusters):3} groups: " + "  ".join("/".join(c) for c in shown if len(c) > 1))
    return clusters


def as_groups(word_lines, clusters):
    """every unit written as one letter for its group; rare units keep a letter of their own"""
    letter = {u: chr(0x100 + i) for i, c in enumerate(clusters) for u in c}
    own = lambda u: letter.setdefault(u, chr(0x100 + len(letter)))
    return [["".join(own(u) for u in w) for w in line] for line in word_lines]


def main_phrases():
    """missing phrases once every group of units is one letter: words are kept, dealt inside their line as chance"""
    rng, jobs = random.Random(SEED), []
    for hand in "AB":
        chosen = [(folio, [units(w) for w in line]) for (folio, _), line in LINES.items() if LANGUAGE.get(folio) == hand]
        word_lines = [line for _, line in chosen]
        clusters = groups(f"Voynich {hand}", [[u for w in line for u in w] for line in word_lines])
        jobs.append((f"Voynich {hand}, groups", as_groups(word_lines, clusters), [f for f, _ in chosen]))
        jobs.append((f"Voynich {hand}, units", as_groups(word_lines, [[u] for line in word_lines for w in line for u in w]), [f for f, _ in chosen]))
    for language, words in LANGUAGES.items():
        text = spelled(words, FULL)[:60000]
        for kinds in (2, 3):
            written = [spellings(text[i:i + 30], rng, kinds, False) for i in range(0, len(text), 30)]
            word_lines = [[line[k:k + 4] for k in range(0, len(line), 4)] for line in written]
            clusters = groups(f"{language}, {kinds} free spellings", written)
            pages = [i // 20 for i in range(len(word_lines))]
            jobs.append((f"{language}, {kinds} free spellings, groups", as_groups(word_lines, clusters), pages))
            jobs.append((f"{language}, {kinds} free spellings, as written", as_groups(word_lines, [[u] for line in written for u in line]), pages))
    print()
    for name, rows in map(measured, jobs):
        print(f"{name:42} " + "   ".join(f"{n:2} signs: {found:6} pairs, dealt {dealt:6.1f}, joints {joints:6.1f}" for n, found, dealt, joints in rows))


def spellings(text, rng, kinds, chosen):
    out, before = [], ""
    for x in text:
        k = (FULL.index(before) % kinds if before else 0) if chosen else rng.randrange(kinds)
        out.append(x + "'" * k)
        before = x
    return out


def main_groups():
    rng = random.Random(SEED)
    print(f"groups of units, every pair inside at least {LIKE} alike in what follows")
    for hand in "AB":
        groups(f"Voynich {hand}", [[u for w in line for u in units(w)] for (folio, _), line in LINES.items() if LANGUAGE.get(folio) == hand])
    for language, words in LANGUAGES.items():
        text = spelled(words, FULL)[:60000]
        lines = [text[i:i + 30] for i in range(0, len(text), 30)]
        for kinds in (1, 2, 3):
            for chosen in (False, True)[:2 if kinds > 1 else 1]:
                groups(f"{language}, {kinds} spellings{', chosen by the letter before' if chosen else ''}", [spellings(x, rng, kinds, chosen) for x in lines])


def main():
    rng = random.Random(SEED)
    for hand in "AB":
        couples(f"Voynich {hand} (pair: after, before)", [[u for w in line for u in units(w)] for (folio, _), line in LINES.items() if LANGUAGE.get(folio) == hand])
    for language, words in LANGUAGES.items():
        text = spelled(words, FULL)[:60000]
        lines = [text[i:i + 30] for i in range(0, len(text), 30)]
        couples(f"{language} as written", [list(x) for x in lines])
        couples(f"{language}, two spellings, chosen by the letter before", [two_spellings(x, rng, True) for x in lines])
        couples(f"{language}, two spellings, free", [two_spellings(x, rng, False) for x in lines])


if __name__ == "__main__":
    main_phrases() if "phrases" in sys.argv else main_groups() if "groups" in sys.argv else main()
