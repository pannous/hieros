#!/usr/bin/env python3
"""A negation fused into the word ("facit … non facit", "kann … kann-nit"): two words near each other in one line
with the same body and a different front mark, or one bare and one marked. Which marks stand against each other this
way, how often against the same lines shuffled within their page, and the pairs themselves for reading by eye.
Front marks as in edge_words / prefix_drop: qo, o, y, d, s (s of sh excluded), or none."""
import random
import re
from collections import Counter, defaultdict

from eyeball_lists import glyphs
from voynich_corpus import tokens

MARK = re.compile(r"^(qo|o|y|d|s(?!h))(?=..)")
NEAR = 3  # words apart at most
SHUFFLES = 50
SHOW_PER_PAIR = 12


def split(word):
    m = MARK.match(word)
    return (m.group(1), word[m.end():]) if m else ("-", word)


def page_lines():
    lines = defaultdict(list)
    for t in tokens():
        lines[(t.folio, t.line)].append(t.word)
    return lines


def contrasts(lines):
    """(first mark, second mark) → examples, for near words with the same body and different marks"""
    found = defaultdict(list)
    for key, words in lines.items():
        parts = [split(w) for w in words]
        for i, (mark, body) in enumerate(parts):
            for j in range(i + 1, min(i + 1 + NEAR, len(parts))):
                other_mark, other_body = parts[j]
                if body == other_body and mark != other_mark:
                    found[(mark, other_mark)].append((key, words[i], words[j], j - i))
    return found


def shuffled_counts(lines, rng):
    by_page = defaultdict(list)
    for (folio, line), words in lines.items():
        by_page[folio].append((line, len(words)))
    pool = defaultdict(list)
    for (folio, _), words in lines.items():
        pool[folio] += words
    fake = {}
    for folio, rows in by_page.items():
        words = rng.sample(pool[folio], len(pool[folio]))
        start = 0
        for line, size in rows:
            fake[(folio, line)] = words[start:start + size]
            start += size
    return Counter({pair: len(v) for pair, v in contrasts(fake).items()})


def main():
    lines = page_lines()
    real = contrasts(lines)
    rng = random.Random(1)
    expected = Counter()
    for _ in range(SHUFFLES):
        expected.update(shuffled_counts(lines, rng))
    print(f"## Near words (≤{NEAR} apart, same line) with one body and different front marks; "
          f"words shuffled within the page as yardstick")
    print("first → second   found  shuffled  ratio")
    for pair, examples in sorted(real.items(), key=lambda kv: -len(kv[1])):
        e = expected[pair] / SHUFFLES
        print(f"  {pair[0]:3} → {pair[1]:3}   {len(examples):5}  {e:8.1f}  {len(examples) / max(e, 0.1):5.2f}")
    print("\n## Examples for reading by eye")
    for pair, examples in sorted(real.items(), key=lambda kv: -len(kv[1])):
        print(f"\n# {pair[0]} → {pair[1]}")
        for (folio, line), a, b, gap in examples[:SHOW_PER_PAIR]:
            print(f"  {folio}.{line:<4} {a} {glyphs(a)}  {'…' * (gap - 1) or '·'}  {b} {glyphs(b)}")


if __name__ == "__main__":
    main()
