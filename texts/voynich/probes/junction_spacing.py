#!/usr/bin/env python3
"""Night shift: is "the ending of one word influences the beginning of the next" (notes/statistics.md: +0.178 bits above
shuffled order, Latin words +0.037) simply what happens when spaces are put into a running stream at places that are
not word boundaries? Cutting a stream splits natural letter pairs, so the sign before a space should predict the sign
after it. Measured the same way for: Voynich lines; Latin prose with its own spaces and with spaces at random; spelled
numbers (Hebrew, Italian) with spaces at number boundaries and at random. Junction information = mutual information
of (last sign of a word, first sign of the next) within a line, minus the same with the words shuffled in the line."""
import math
import random
import re
from collections import Counter, defaultdict

from entropy_languages import latin
from spelled_numbers import respaced, spell_big, spell_semitic
from voynich_corpus import glyphs, tokens

SEED, LINE_WORDS, SHUFFLES, NUMBERS, LATIN_CHARS = 11, 9, 5, 20_000, 200_000
TOP_PAIRS, PAIR_SHUFFLES, CUT_RATIO = 12, 20, 2.0  # pairs seen 2x more often than in stirred lines look like cut words
WORD_STARTS = ("qo", "o", "ch", "sh", "d", "y", "a", "s", "l", "k", "t", "p", "r")
WORD_ENDS = ("aiin", "ain", "dy", "y", "r", "l", "s", "m", "n", "d", "o")
SHOWN_ENDS = 11
START_MERGES = {"qo -> o": (("qo", "o"),), "sh -> ch": (("sh", "ch"),), "qo -> o, sh -> ch": (("qo", "o"), ("sh", "ch"))}
RING = "o l d r v x k m f @169 t s @170 @171 y c @172".split()  # f57v ring order; p shares f's place
RING_CODES = ("@169", "@170", "@171", "@172")
SHIFTS_TRIED = range(-3, 4)
HEBREW_MORPHEME_CUTS = {  # night shift: cut Hebrew number words only at morpheme boundaries, never at random
    "and as its own word": (re.compile(r"(?<!\S)ו(?=\S)"), "ו "),
    "and moved to the word before": (re.compile(r" ו(?=\S)"), "ו "),
    "plural ending moved to the next word": (re.compile(r"(ים|ות) (?=\S)"), r" \1"),
}


def information(pairs):
    joint = Counter(pairs)
    left, right = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    n = len(pairs)
    return sum(c / n * math.log2(c * n / (left[a] * right[b])) for (a, b), c in joint.items())


def junction(lines, rng):
    def pairs(lines_):
        return [(a[-1], b[0]) for words in lines_ for a, b in zip(words, words[1:])]
    real = information(pairs(lines))
    shuffled = sum(information(pairs([rng.sample(w, len(w)) for w in lines])) for _ in range(SHUFFLES)) / SHUFFLES
    return real - shuffled


def pair_counts(lines):
    return Counter((a[-1], b[0]) for words in lines for a, b in zip(words, words[1:]))


def junction_pairs(lines, rng):
    """Ping-pong question: is the junction excess spread over all word pairs or concentrated at a few? Returns
    each (last sign, first sign) pair's observed count, count in stirred lines, and share of the excess."""
    observed, expected = pair_counts(lines), Counter()
    for _ in range(PAIR_SHUFFLES):
        expected.update(pair_counts([rng.sample(w, len(w)) for w in lines]))
    total = sum(observed.values())
    rows = [(pair, count, expected[pair] / PAIR_SHUFFLES) for pair, count in observed.items() if expected[pair]]
    return sorted(((pair, count, e, count / total * math.log2(count / e)) for pair, count, e in rows),
                  key=lambda r: -r[3])


def rejoined(lines, pairs):
    out = []
    for words in lines:
        joined = [list(words[0])]
        for word in words[1:]:
            if (joined[-1][-1], word[0]) in pairs:
                joined[-1] += word
            else:
                joined.append(list(word))
        out.append(joined)
    return out


def report_pairs(rng):
    lines = voynich_lines()
    ranked = junction_pairs(lines, rng)
    excess = sum(r[3] for r in ranked)
    print(f"\nVoynich junction excess by sign pair (total {excess:.3f} bits):")
    running = 0
    for (a, b), count, expected, bits in ranked[:TOP_PAIRS]:
        running += bits
        print(f"  {a}|{b}  seen {count:5}  stirred {expected:7.1f}  ratio {count / expected:4.2f}  "
              f"cumulative share {running / excess:4.0%}")
    cuts = {pair for pair, count, expected, _ in ranked if count / expected > CUT_RATIO and count > 100}
    joined = rejoined(lines, cuts)
    print(f"rejoined pairs above ratio {CUT_RATIO}: {' '.join(a + '|' + b for a, b in sorted(cuts))}; "
          f"words {sum(map(len, lines))} -> {sum(map(len, joined))}, junction {junction(joined, rng):+.3f}")
    from codebook_numbers import without_front  # imported here: codebook_numbers imports this module
    bare = [[w for w in words if w] for words in without_front(joined)]
    bare = [words for words in bare if len(words) > 1]
    print(f"cut pairs rejoined and front marks off: junction {junction(bare, rng):+.3f}; what is left:")
    left = junction_pairs(bare, rng)
    left_total = sum(r[3] for r in left)
    for (a, b), count, expected, bits in left[:TOP_PAIRS]:
        print(f"  {a}|{b}  seen {count:5}  stirred {expected:7.1f}  ratio {count / expected:4.2f}  "
              f"share {bits / left_total:4.0%}")


def piece(word, pieces, at_start):
    text = "".join(word)
    return next((p for p in pieces if (text.startswith(p) if at_start else text.endswith(p))),
                text[0] if at_start else text[-1])


def merged_starts(lines, merges):
    def merge(text):
        for old, new in merges:
            if text.startswith(old):
                return new + text[len(old):]
        return text
    return [[list(merge("".join(w))) for w in words] for words in lines]


def report_endings(rng):
    """Night shift: which word start follows which ending (observed / expected), and how much of the junction
    goes away if alternating starts (qo/o, sh/ch) are written as one."""
    lines = voynich_lines()
    pairs = [(piece(a, WORD_ENDS, False), piece(b, WORD_STARTS, True)) for w in lines for a, b in zip(w, w[1:])]
    starts, by_end = Counter(b for _, b in pairs), defaultdict(Counter)
    for a, b in pairs:
        by_end[a][b] += 1
    print("\nnext word's start after each ending, observed / expected:")
    print("  end      n  " + " ".join(f"{x:>5}" for x in WORD_STARTS))
    for end, row in sorted(by_end.items(), key=lambda kv: -sum(kv[1].values()))[:SHOWN_ENDS]:
        total = sum(row.values())
        print(f"  {end:5}{total:6}  " + " ".join(f"{row[x] / total / (starts[x] / len(pairs)):5.2f}"
                                               for x in WORD_STARTS))
    for name, merges in START_MERGES.items():
        print(f"junction with {name:18} {junction(merged_starts(lines, merges), rng):+.3f}")


def ring_place(stem):
    places = {sign: i for i, sign in enumerate(RING)} | {"p": RING.index("f")}
    return places.get(next((code for code in RING_CODES if stem.startswith(code)), stem[:1]))


def report_ring_shift():
    """Night shift: if a -y ending meant "read the next word one ring place on" (Isidore's next letter carried over),
    the stems' first ring places after -y would be those after -n/-r/-l moved by one place. Distance between the
    two distributions for each shift; the best shift wins."""
    from codebook_numbers import front  # imported here: codebook_numbers imports this module
    counts = {"y": Counter(), "n/r/l": Counter()}
    for words in voynich_lines():
        for a, b in zip(words, words[1:]):
            word = "".join(b)
            place = ring_place(word[len(front(word)):] or word)
            kind = "y" if a[-1] == "y" else "n/r/l" if a[-1] in "nrl" else None
            if kind and place is not None:
                counts[kind][place] += 1
    after_y, after_nrl = ([c[i] / sum(c.values()) for i in range(len(RING))] for c in counts.values())
    print("\nstem's first ring place after -y against after -n/-r/-l, moved by a shift (distance, lower = closer):")
    for shift in SHIFTS_TRIED:
        distance = sum(abs(after_y[(i + shift) % len(RING)] - after_nrl[i]) for i in range(len(RING)))
        print(f"  shift {shift:+d}: {distance:.3f}")


def as_lines(chars):
    words = "".join(chars).split()
    return [[list(w) for w in words[i:i + LINE_WORDS]] for i in range(0, len(words) - LINE_WORDS, LINE_WORDS)]


def voynich_lines():
    lines = defaultdict(list)
    for t in tokens():
        if t.locus == "P":
            lines[(t.folio, t.line)].append(glyphs(t.word))
    return [w for w in lines.values() if len(w) > 1]


def main():
    rng = random.Random(SEED)
    big = range(1, 10000)
    weights = [1 / n for n in big]
    prose = latin()[:LATIN_CHARS]
    hebrew = list(" ".join(spell_semitic("Hebrew", n) for n in rng.choices(big, weights, k=NUMBERS)))
    italian = list(" ".join(spell_big("Italian", n) for n in rng.choices(big, weights, k=NUMBERS)))
    rows = {"Voynich lines": voynich_lines(),
            "Latin prose, own spaces": as_lines(prose), "Latin prose, random spaces": as_lines(respaced(prose, rng)),
            "Hebrew numbers, own spaces": as_lines(hebrew), "Hebrew numbers, random spaces": as_lines(respaced(hebrew, rng)),
            "Italian numbers, own spaces": as_lines(italian),
            "Italian numbers, random spaces": as_lines(respaced(italian, rng))}
    hebrew_text = "".join(hebrew)
    for name, (pattern, replacement) in HEBREW_MORPHEME_CUTS.items():
        rows[f"Hebrew numbers, {name}"] = as_lines(pattern.sub(replacement, hebrew_text))
    for title, lines in rows.items():
        print(f"{title:52} junction information above shuffled {junction(lines, rng):+.3f} bits")
    report_pairs(rng)
    report_endings(rng)
    report_ring_shift()


if __name__ == "__main__":
    main()
