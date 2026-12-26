#!/usr/bin/env python3
"""Could one part of each word (ending, opening, joint …) carry the letters of a running text, the rest being filler? (night shift 2026-12-26)
No key is needed to answer. In a real text one letter tells about the next one. Whatever the key, also with several signs for a letter,
the reading of a part can never hold more of this link than the part itself. If the word before shifts the next one (autokey), the link
moves one step on: the part before tells about the part after, the middle one being known. So two numbers per part:
  next       bits a part tells about the same part in the next word
  over one   bits it tells about the part after the next, the middle one known (this is where a carried shift would show)
Chance (same parts dealt again, the middle part kept for the second number) is taken off. Beside it real texts in such ciphers.
usage: PYTHONPATH=. python3 letter_per_word.py > letter_per_word.out"""
import math
import random
from collections import Counter, defaultdict

from ending_free import PARTS
from own_or_next import FULL, LANGUAGES, spelled
from spell_key_without_x import LINES
from voynich_corpus import tokens

DEALS, SEED, COMMON = 10, 1, 60
SIZE = len(FULL)
LANGUAGE = {t.folio: t.L for t in tokens()}


def parts(word):
    """front mark, opening (first sign of the body, bench as one sign), rest of the body, ending"""
    front, body, ending = (x or "" for x in PARTS.fullmatch(word).groups())
    first = body[:2] if body[1:2] == "h" else body[:3] if body[2:3] == "h" and len(body) > 2 and body[0] == "c" else body[:1]
    return front, first, body[len(first):], ending


def bits(pairs):
    joint, left, right, n = Counter(pairs), Counter(a for a, _ in pairs), Counter(b for _, b in pairs), len(pairs)
    return sum(k / n * math.log2(k * n / left[a] / right[b]) for (a, b), k in joint.items())


def given(triples):
    """bits a tells about c when b is known"""
    groups = defaultdict(list)
    for a, b, c in triples:
        groups[b].append((a, c))
    return sum(len(g) * bits(g) for g in groups.values()) / len(triples)


def dealt(pairs, rng):
    rights = [b for _, b in pairs]
    rng.shuffle(rights)
    return [(a, b) for (a, _), b in zip(pairs, rights)]


def dealt_given(triples, rng):
    groups = defaultdict(list)
    for a, b, c in triples:
        groups[b].append((a, c))
    return [(a, b, c) for b, g in groups.items() for a, c in dealt(g, rng)]


def links(lines):
    """(next, over one), chance taken off; never across a line break"""
    rng = random.Random(SEED)
    pairs = [p for line in lines for p in zip(line, line[1:])]
    triples = [t for line in lines for t in zip(line, line[1:], line[2:])]
    return (bits(pairs) - sum(bits(dealt(pairs, rng)) for _ in range(DEALS)) / DEALS,
            given(triples) - sum(given(dealt_given(triples, rng)) for _ in range(DEALS)) / DEALS)


def information(lines):
    count = Counter(x for line in lines for x in line)
    return -sum(n / count.total() * math.log2(n / count.total()) for n in count.values())


def report(name, lines):
    following, over = links(lines)
    print(f"  {name:66} {len({x for line in lines for x in line}):4} kinds  {information(lines):.2f} bits each   next {following:.3f}   over one {over:.3f}")


def cut_like(units, lines):
    """a running text cut into lines as long as the Voynich ones"""
    source, out = iter(units), []
    for line in lines:
        out.append([x for _, x in zip(line, source)])  # line first: zip would otherwise take one unit too many
    return [line for line in out if len(line) > 1]


def plain_autokey(line):
    return [FULL[(FULL.index(x) + (FULL.index(line[i - 1]) if i else 0)) % SIZE] for i, x in enumerate(line)]


def cipher_autokey(line):
    out = []
    for x in line:
        out.append(FULL[(FULL.index(x) + (FULL.index(out[-1]) if out else 0)) % SIZE])
    return out


def main():
    rng = random.Random(SEED)
    for hand in "AB":
        text = [[parts(w) for w in line] for place, line in LINES.items() if LANGUAGE[place[0]] == hand and len(line) > 1]
        words = Counter(w for place, line in LINES.items() if LANGUAGE[place[0]] == hand for w in line)
        common = {w for w, _ in words.most_common(COMMON)}
        print(f"\n## Voynich, Currier {hand}: {sum(map(len, text))} words")
        for name, take in (("front mark", lambda p: p[0]), ("opening", lambda p: p[1]), ("front mark + opening", lambda p: p[:2]), ("rest of the body", lambda p: p[2] if len(p[2]) < 3 else "long"),
                           ("ending", lambda p: p[3]), ("opening + ending", lambda p: (p[1], p[3])), ("all but the front mark, long bodies as one", lambda p: (p[1], p[2] if len(p[2]) < 3 else "long", p[3]))):
            report(name, [[take(p) for p in line] for line in text])
        report("joint: ending + front mark and opening of the next word", [[(a[3], *b[:2]) for a, b in zip(line, line[1:])][::2] for line in text])
        report(f"{COMMON} commonest words, others by their ending", [[w if w in common else parts(w)[3] for w in line] for place, line in LINES.items() if LANGUAGE[place[0]] == hand and len(line) > 1])
    shape = [line for place, line in LINES.items() if LANGUAGE[place[0]] == "B" and len(line) > 1]
    for language, words in LANGUAGES.items():
        letters = cut_like(spelled(words, FULL), shape)
        print(f"\n## {language}, one letter a word, lines as in B")
        report("plain, or any fixed key", letters)
        report("two signs for every letter, chosen at random", [[(x, rng.random() < .5) for x in line] for line in letters])
        report("shifted by the letter before", [plain_autokey(line) for line in letters])
        report("shifted by the sign before", [cipher_autokey(line) for line in letters])
        report("shifted by the sign before, two signs for every letter", [[(x, rng.random() < .5) for x in cipher_autokey(line)] for line in letters])
        report("every second word is filler", [[x if i % 2 else rng.choice(FULL) for i, x in enumerate(line)] for line in letters])
        report("one word a unit (the first letter of every word)", cut_like([x[0] for w in words if (x := spelled([w], FULL))], shape))
        report("one word a unit (the last letter of every word)", cut_like([x[-1] for w in words if (x := spelled([w], FULL))], shape))


if __name__ == "__main__":
    main()
