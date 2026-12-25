#!/usr/bin/env python3
"""Four ways from the low-entropy word pieces to full words (user's choice, 2026-12-25), all built on the Greek
letter-numeral reading of the f57v ring (notes/theories/f57v_dial.md):
1. fixed word + numeral: which words are followed by a small a-word (aiin ar al am air …) far more often than chance,
   as "oteos aiin" ("… 30") on the zodiac pages; control: words shuffled inside their lines.
2. numbers into a code list: if words are numerals, each value should have one spelling and the values should fill a
   low range densely; control: the same signs dealt out at random over the same word lengths.
3. name totals mod 30 (onomancy, Sphere of Apuleius / Petosiris): zodiac label totals reduced by 30, distinct residues
   per page against labels drawn at random from all labels.
4. gallows only: the gallows k t p f of each paragraph as the carrier, read in pairs as a 4 x 4 square (16 letters) and
   singly on the ring; printed for eyeballing."""
import random
import re
from collections import Counter, defaultdict
from math import sqrt

from greek_numerals import TOKEN, value
from voynich_corpus import tokens

SEED, SHUFFLES, MIN_LEFT, SHOW = 5, 20, 12, 15
A_WORD = re.compile(r"a(i*[nrlm]|l[ao]?r?)")  # aiin ain an air ar al am alar alal …
GALLOWS = re.compile(r"[ktpf]")
SQUARE = "ABCDEFGILMNOPRST"  # Isidore's 17 without U, as a 4 x 4 square for gallows pairs
GALLOWS_INDEX = {"k": 0, "t": 1, "p": 2, "f": 3}
RING_LETTER = {"k": "F", "t": "M", "p": "I", "f": "I"}  # 17.md: k at F, t at M, f/p at I
DAYS = 30
PARAGRAPHS_SHOWN = ("f1r", "f2r", "f26r", "f75r", "f103r", "f111r")


def lines():
    grouped = defaultdict(list)
    for t in tokens():
        grouped[(t.folio, t.line)].append(t)
    return list(grouped.values())


def word_value(word):
    """Greek value of the signs that have one (e, h, s, i alone add nothing); None if no sign has a value"""
    values = [value(t) for t in TOKEN.findall(word)]
    values = [v for v in values if v]
    return sum(values) if values else None


def follow_rates(word_lines):
    left, hits = Counter(), Counter()
    for words in word_lines:
        for a, b in zip(words, words[1:]):
            left[a] += 1
            hits[a] += bool(A_WORD.fullmatch(b))
    total = sum(hits.values()) / sum(left.values())
    scored = []
    for word, n in left.items():
        if n >= MIN_LEFT:
            expected = n * total
            scored.append(((hits[word] - expected) / sqrt(expected * (1 - total)), word, hits[word], n))
    return total, sorted(scored, reverse=True)


def fixed_plus_numeral(all_lines, rng):
    word_lines = [[t.word for t in line] for line in all_lines]
    base, real = follow_rates(word_lines)
    print(f"# 1. fixed word + a-word: base rate {base:.1%} of words are followed by an a-word")
    controls = [follow_rates([rng.sample(w, len(w)) for w in word_lines])[1] for _ in range(SHUFFLES)]
    control_top = sorted(c[0][0] for c in controls)
    beating = [s for s in real if s[0] > control_top[-1]]
    print(f"  best z with words shuffled in their lines: {control_top[0]:.1f}-{control_top[-1]:.1f}; "
          f"real words above the best control: {len(beating)}")
    for z, word, hit, n in real[:SHOW]:
        print(f"  {word:12} z {z:5.1f}  {hit}/{n} followed by an a-word")


def spellings_and_density(words):
    by_value = defaultdict(set)
    for w in words:
        if (v := word_value(w)) is not None:
            by_value[v].add(w)
    low = sum(1 for v in by_value if v < 100)
    return sum(map(len, by_value.values())) / len(by_value), low


def code_list(all_lines, rng):
    words = [t.word for line in all_lines for t in line]
    types = [w for w, n in Counter(words).items() if n >= 2]
    real = spellings_and_density(types)
    signs = [s for w in types for s in TOKEN.findall(w)]
    controls = []
    for _ in range(SHUFFLES):
        rng.shuffle(signs)
        dealt, i = [], 0
        for w in types:
            n = len(TOKEN.findall(w))
            dealt.append("".join(signs[i:i + n]))
            i += n
        controls.append(spellings_and_density(dealt))
    print(f"\n# 2. numbers into a code list ({len(types)} word types seen twice or more)")
    print(f"  spellings per value: real {real[0]:.2f}, random signs {min(c[0] for c in controls):.2f}-"
          f"{max(c[0] for c in controls):.2f} (a numeral code predicts about 1)")
    print(f"  values below 100 in use (of 99): real {real[1]}, random signs {min(c[1] for c in controls)}-"
          f"{max(c[1] for c in controls)} (a dense code predicts nearly all)")


def residues(labels):
    return {v % DAYS for w in labels if (v := word_value(w)) is not None}


def name_totals(all_lines, rng):
    pages = defaultdict(list)
    pool = []
    for line in all_lines:
        for t in line:
            if t.locus_type.startswith("L"):
                pool.append(t.word)
                if t.locus_type == "Lz":
                    pages[t.folio].append(t.word)
    print(f"\n# 3. zodiac label totals mod {DAYS}: distinct residues per page (random labels from all {len(pool)})")
    for folio, labels in pages.items():
        real = len(residues(labels))
        drawn = sorted(len(residues(rng.sample(pool, len(labels)))) for _ in range(SHUFFLES * 10))
        print(f"  {folio:6} {len(labels):2} labels: real {real:2}, random median {drawn[len(drawn) // 2]:2} "
              f"(range {drawn[0]}-{drawn[-1]})  residues {sorted(residues(labels))}")


def gallows_only(all_lines):
    print("\n# 4. gallows only, per paragraph (pairs on a 4 x 4 square of Isidore's letters; singles on the ring)")
    paragraph, folio = [], None
    for line in all_lines:
        first = line[0]
        if first.para_start and paragraph:
            show(folio, paragraph)
            paragraph = []
        folio = first.folio
        paragraph += GALLOWS.findall(" ".join(t.word for t in line))
    show(folio, paragraph)


def show(folio, gallows):
    if folio not in PARAGRAPHS_SHOWN or not gallows:
        return
    pairs = "".join(SQUARE[4 * GALLOWS_INDEX[a] + GALLOWS_INDEX[b]] for a, b in zip(gallows[::2], gallows[1::2]))
    print(f"  {folio:6} {''.join(gallows)}\n  {'':6} pairs {pairs}\n  {'':6} ring  "
          f"{''.join(RING_LETTER[g] for g in gallows)}")


def main():
    rng = random.Random(SEED)
    all_lines = lines()
    fixed_plus_numeral(all_lines, rng)
    code_list(all_lines, rng)
    name_totals(all_lines, rng)
    gallows_only(all_lines)


if __name__ == "__main__":
    main()
