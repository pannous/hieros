#!/usr/bin/env python3
"""Do the cardinal-direction syllables 東 南 西 北 中 cluster the way Chinese direction words do?

Each word is read with the current key (read_aloud.read) and cut into syllables. A syllable counts as a
direction when its reading matches the pattern below. Chinese pairs directions constantly (東南, 西北,
東西, 南北, 東西南北), so if the key is right, direction syllables should stand next to each other, and
several different ones should share a line, more often than when each page's words are shuffled among its lines
(the shuffle keeps each page's vocabulary, so section and Currier-language effects cancel).

usage: PYTHONPATH=. python3 directions.py"""
import random
import re
from collections import Counter, defaultdict

import read_aloud
import voynich_corpus

DIRECTIONS = {  # reading patterns under the current key; Middle Chinese / Mandarin / Cantonese in the comment
    "東": r"t(?:[əoE]|ᴵ)?ng|tuang|teng",  # tuwng / dōng / dung
    "南": r"Nu?a[nm]",  # nom / nán / naam
    "西": r"[SŠ](?:[əE]|i)?ⁿ|[SŠ]E",  # sej / xī / sai
    "北": r"pʰ?ᵊ?(?:[əE]|i)?ⁿ|pᵊ",  # pok / běi / bak
    "中": r"K(?:[əoE]|ᴵ)?ng|Kuang|Keng",  # trjuwng / zhōng / zung
}
SHUFFLES = 1000
SEED = 1
SYLLABLE_CUT = re.compile(r"·|(?<=^ᴵ)")  # syllables, and the o- article in front
PATTERNS = {name: re.compile(pattern) for name, pattern in DIRECTIONS.items()}


def direction_syllables(word):
    """the direction (or None) of each syllable of the word, prefix sounds dropped"""
    pieces = [piece for piece in SYLLABLE_CUT.split(read_aloud.read(word)) if piece]
    if word.startswith(("o", "qo")) and len(pieces) > 1:
        pieces = pieces[1:]
    return [next((name for name, rx in PATTERNS.items() if rx.fullmatch(piece)), None) for piece in pieces]


def lines_of_words():
    """the words of each line, lines grouped by page"""
    pages = defaultdict(lambda: defaultdict(list))
    for token in voynich_corpus.tokens():
        pages[token.folio][token.line].append(token.word)
    return [list(lines.values()) for lines in pages.values()]


def shuffled_within_pages(pages, rng):
    """the same lines, each page's words shuffled among that page's lines (keeps page vocabulary and Currier language)"""
    result = []
    for page in pages:
        words = [word for line in page for word in line]
        rng.shuffle(words)
        position = 0
        for line in page:
            result.append(words[position:position + len(line)])
            position += len(line)
    return result


def statistics(lines, reading):
    """adjacent direction pairs (distinct directions, across word boundaries) and lines holding ≥ 3 distinct directions"""
    pairs, rich_lines = Counter(), 0
    for words in lines:
        sequence = [d for word in words for d in reading[word]]
        pairs.update(frozenset((a, b)) for a, b in zip(sequence, sequence[1:]) if a and b and a != b)
        rich_lines += len({d for d in sequence if d}) >= 3
    return pairs, rich_lines


def main():
    pages = lines_of_words()
    lines = [line for page in pages for line in page]
    reading = {word: direction_syllables(word) for words in lines for word in words}
    counts = Counter(d for words in lines for word in words for d in reading[word] if d)
    print("direction syllables:", dict(counts))
    for name in DIRECTIONS:
        examples = Counter(word for words in lines for word in words if name in reading[word]).most_common(6)
        print(f"  {name}: {', '.join(f'{w} {read_aloud.read(w)} ×{n}' for w, n in examples)}")
    observed_pairs, observed_rich = statistics(lines, reading)
    rng = random.Random(SEED)
    pair_hits, rich_hits, pair_means, rich_mean = Counter(), 0, Counter(), 0
    for _ in range(SHUFFLES):
        pairs, rich = statistics(shuffled_within_pages(pages, rng), reading)
        for pair in set(pairs) | set(observed_pairs):
            pair_means[pair] += pairs[pair] / SHUFFLES
            pair_hits[pair] += pairs[pair] >= observed_pairs[pair]
        rich_mean += rich / SHUFFLES
        rich_hits += rich >= observed_rich
    print("\nadjacent pairs: observed / shuffled mean / p (one-sided, more than chance)")
    for pair in sorted(pair_means, key=lambda p: -observed_pairs[p]):
        print(f"  {''.join(sorted(pair))}: {observed_pairs[pair]} / {pair_means[pair]:.1f} / {(pair_hits[pair] + 1) / (SHUFFLES + 1):.3f}")
    total_observed, total_mean = sum(observed_pairs.values()), sum(pair_means.values())
    print(f"  all: {total_observed} / {total_mean:.1f}")
    print(f"\nlines with ≥ 3 distinct directions: {observed_rich} / {rich_mean:.1f} / p {(rich_hits + 1) / (SHUFFLES + 1):.3f}")


if __name__ == "__main__":
    main()
