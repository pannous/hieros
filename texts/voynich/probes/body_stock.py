#!/usr/bin/env python3
"""If front mark and ending are only joining forms, the value of a word sits in its body. How many bodies remain, is
that stock like the vocabulary of prose or of spelled-out numbers, and how much of a word is thrown away with the
ending? Same number of running words for every text. The link across the space is measured from the last sign left."""
import math
import random
from collections import Counter

from ending_or_class import ENDINGS, body, opening
from entropy_languages import latin
from homonyms import glyphs as drawn
from junction_spacing import information, junction, voynich_lines
from codebook_numbers import front
from number_order import SEED
from numeral_slots import benford_numbers
from spelled_numbers import row, signs_as_text

LARGEST, SHOWN, BARE, ROUNDS = 9999, 30, "-", 20


def entropy(items):
    n = sum((c := Counter(items)).values())
    return -sum(k / n * math.log2(k / n) for k in c.values())


def stock(title, words, size):
    words = words[:size]
    c = Counter(words)
    ranked = [k for _, k in c.most_common()]
    half = next(i for i in range(len(ranked)) if sum(ranked[:i + 1]) >= len(words) / 2) + 1
    print(f"{title:36} {len(words)} words, {len(c):5} different ({len(c) / len(words):4.0%}), once only "
          f"{sum(k == 1 for k in ranked) / len(c):.0%} of them, {half:4} make half the text, top 10 {sum(ranked[:10]) / len(words):.0%}, "
          f"{entropy(words):.2f} bits per word")


def main():
    rng = random.Random(SEED)
    lines = voynich_lines()
    versions = {"Voynich, whole words": lines,
                "without the front mark": [[w[len(front(w)):] for w in x] for x in lines],
                "without the ending": [[list(body(w)) or [BARE] for w in x] for x in lines]}
    versions["body only"] = [[list(body(w[len(front(w)):])) or [BARE] for w in x] for x in lines]
    size = sum(map(len, lines))
    for title, version in versions.items():
        stock(title, ["".join(w) for x in version for w in x], size)
    prose = [w for w in "".join(latin()).split() if w.isalpha()]
    size = min(size, len(prose))
    numbers = [str(n) for n in benford_numbers(rng) + benford_numbers(rng)]
    stock("Latin prose (Caesar)", prose, size)
    stock("numbers 1-9,999, small ones commoner", numbers, size)
    stock("numbers 1-9,999, evenly drawn", [str(rng.randint(1, LARGEST)) for _ in range(size)], size)
    print()
    for title, version in versions.items():
        row(title, signs_as_text([w for x in version for w in x]))
        print(f"   link across the space {junction(version, rng):+.3f}")
    print()
    ends = [("".join(body(w)), "".join(w)[len(body(w)):] or BARE, opening(n[len(front(n)):]))
            for x in lines for w, n in zip(x[1:-1], x[2:])]
    held = sum(k / len(ends) * entropy([e for b, e, _ in ends if b == stem])
               for stem, k in Counter(b for b, _, _ in ends).items())

    def told(rows):
        return information([((b, e), o) for b, e, o in rows]) - information([(b, o) for b, _, o in rows])

    def stirred():
        by_body = {}
        for b, _, o in ends:
            by_body.setdefault(b, []).append(o)
        for group in by_body.values():
            rng.shuffle(group)
        return [(b, e, by_body[b].pop()) for b, e, _ in ends]
    chance = sum(told(stirred()) for _ in range(ROUNDS)) / ROUNDS
    print(f"Choice of ending once the body is known: {held:.2f} bits; the next opening explains {told(ends) - chance:.3f} of them "
          f"({(told(ends) - chance) / held:.1%})")
    two = [(b, ENDINGS[e[-1]], o) for b, e, o in ends if e[-1] in ENDINGS]
    print(f"   only -y against -n/-r/-l: {sum(k / len(two) * entropy([e for b, e, _ in two if b == s]) for s, k in Counter(b for b, _, _ in two).items()):.2f} bits")
    print("\ncommonest bodies: " + "  ".join(f"{b} {drawn(b) if b != BARE else ''} {c}" for b, c in
                                            Counter("".join(w) for x in versions["body only"] for w in x).most_common(SHOWN)))


if __name__ == "__main__":
    main()
