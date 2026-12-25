#!/usr/bin/env python3
"""If words are spelled-out numbers (user's assumption, 2026-12-25) and any of them are counted off (21, 22, 23 …),
neighbouring words keep one block and change the other, and the changing block moves in ONE direction: ein → zwei → drei.
That would give the order of the digits without any sign-to-digit key. For neighbours in a line that share one block, the
changes x → y are counted against y → x and compared with the same lines in stirred order. Controls: German numbers
1-9,999 with the same line lengths, with and without false spaces, in random order or with a part of the lines counted
off. A count moves one way at every distance (21, 22, 23: 21 → 23 too); a grammar habit between two neighbours does not."""
import random
from collections import Counter, defaultdict
from itertools import islice

from homonyms import glyphs as drawn
from entropy_languages import latin
from numeral_slots import GRAMMAR, benford_numbers, false_spaces
from spelled_numbers import spell_big, syllables
from voynich_corpus import tokens

SEED, ROUNDS, SHOWN, START_SLOTS = 11, 200, 12, 4
DISTANCES = (1, 2, 3)
COUNTED_SHARES = (0, 0.05, 0.2, 1)  # share of the control lines that count upwards
EMPTY = "-"


def voynich_lines():
    """Words as (start block, end block); None where the grammar fails; first and last words of a line are left out,
    since the edges have forms of their own"""
    lines = defaultdict(list)
    for t in tokens():
        if t.locus == "P" and t.line_pos == "mid":
            m = GRAMMAR.match(t.word)
            blocks = [f or "" for f in m.groups()] if m else None
            lines[t.folio, t.line].append(blocks and ("".join(blocks[:START_SLOTS]) or EMPTY,
                                                      "".join(blocks[START_SLOTS:]) or EMPTY))
    return list(lines.values())


def german_lines(lengths, counted, cut, rng):
    """First syllable = start block, last syllable = end block, one-syllable pieces have an empty end block"""
    pool = benford_numbers(rng)
    lines = []
    for length in lengths:
        first = rng.choice(pool)
        numbers = range(first, first + length) if rng.random() < counted else rng.choices(pool, k=length)
        words = [syllables(spell_big("German", n)) for n in numbers]
        words = false_spaces(words, rng)[:length] if cut else words
        lines.append([outer_syllables(w) for w in words])
    return lines


def outer_syllables(word):
    return word[0], word[-1] if len(word) > 1 else EMPTY


def latin_lines(lengths):
    """Prose control: Caesar cut into lines of the same lengths, words as first and last syllable"""
    words = iter([outer_syllables(syllables(w)) for w in "".join(latin()).split()])
    return [list(islice(words, length)) for length in lengths]


def changes(lines, kept, distance=1):
    """x → y in the other block, for words at this distance that share the kept block"""
    return Counter((a[1 - kept], b[1 - kept]) for line in lines for a, b in zip(line, line[distance:])
                   if a and b and a[kept] == b[kept] and a != b)


def one_way(steps):
    """mean of (there - back)² / (there + back) over the pairs; about 1 when both directions are equally likely"""
    pairs = {tuple(sorted(p)) for p in steps}
    return sum((steps[p] - steps[p[::-1]]) ** 2 / (steps[p] + steps[p[::-1]]) for p in pairs) / max(len(pairs), 1)


def report(title, lines, rng, show=None):
    shuffled = [[rng.sample(x, len(x)) for x in lines] for _ in range(ROUNDS)]
    for kept, name in ((1, "end kept, start changes"), (0, "start kept, end changes")):
        by_distance = [changes(lines, kept, d) for d in DISTANCES]
        real = by_distance[0]
        print(f"{title}; {name}: {sum(real.values())} neighbour steps")
        for d, steps in zip(DISTANCES, by_distance):
            ways = [one_way(changes(s, kept, d)) for s in shuffled]
            print(f"   distance {d}: one-way {one_way(steps):5.2f} (stirred {sum(ways) / ROUNDS:.2f}, "
                  f"as high in {sum(w >= one_way(steps) for w in ways)}/{ROUNDS})")
        if show:
            for x, y in sorted(real, key=lambda p: real[p[::-1]] - real[p])[:SHOWN]:
                there = "  ".join(f"{s[x, y]}:{s[y, x]}" for s in by_distance)
                print(f"      {x} {show(x)} → {y} {show(y)}   {there}")


def main():
    rng = random.Random(SEED)
    lines = voynich_lines()
    report("Voynich, mid-line words", lines, rng, lambda b: "" if b == EMPTY else drawn(b))
    lengths = [len(x) for x in lines]
    report("Latin prose (Caesar)", latin_lines(lengths), rng, lambda b: "")
    for cut in (False, True):
        for share in COUNTED_SHARES:
            report(f"German, {share:.0%} of lines counted, {'false' if cut else 'no false'} spaces",
                   german_lines(lengths, share, cut, rng), rng)


if __name__ == "__main__":
    main()
