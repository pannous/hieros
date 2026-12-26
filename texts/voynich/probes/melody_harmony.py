#!/usr/bin/env python3
"""Notes in order round the f57v ring, moved on by 0 to 16 places: when do the signs of one word harmonize? (user 2026-12-26, for melody.html)
Every ring place is one step of a scale: white keys (A B C D …), half tones (A A# B C C# …), the medieval gamut with G before A and others.
A word is a chord if all its notes lie in one major or minor triad (one note, or two that belong together, count too); it is smooth if no two
of its notes rub (half tone or tritone). Words of one sounding sign are left out. e and i hold, h is silent, as in the player.
Beside it: the best of the 17 shifts when the signs are dealt to other places of the ring.
usage: PYTHONPATH=. python3 melody_harmony.py > melody_harmony.out"""
import random
from collections import Counter
from itertools import combinations

from spell_key_without_x import LINES

SEED, DEALS, SIZE = 1, 200, 17
PLACE = {s: i for i, s in enumerate("oldrvxkmf1t234yc5")} | {"a": 0, "p": 8, "s": 11, "n": 11, "q": 16}
SCALES = {"white keys from A (A B C D)": (0, 2, 3, 5, 7, 8, 10), "white keys from G (G A B C)": (0, 2, 4, 5, 7, 9, 10), "white keys from C (C D E F)": (0, 2, 4, 5, 7, 9, 11),
          "half tones (A A# B C C#)": tuple(range(12)), "five tones (A C D E G)": (0, 3, 5, 7, 10), "fifths (A E B F#)": tuple(7 * i % 12 for i in range(12))}
TRIADS = [{(r + x) % 12 for x in shape} for r in range(12) for shape in ((0, 4, 7), (0, 3, 7))]
RUB = {1, 6, 11}


def is_chord(notes):
    return any(notes <= t for t in TRIADS)


def is_smooth(notes):
    return not any((a - b) % 12 in RUB for a, b in combinations(notes, 2))


def shares(words, place, scale, shift):
    chord = smooth = 0
    for w, n in words.items():
        notes = {scale[(place[s] + shift) % SIZE % len(scale)] for s in w}
        chord += n * is_chord(notes)
        smooth += n * is_smooth(notes)
    return chord / words.total(), smooth / words.total()


def dealt(rng):
    """places that share signs (a = o, p = f, n = s) stay together"""
    new = rng.sample(range(SIZE), SIZE)
    return {s: new[i] for s, i in PLACE.items()}


def main():
    words = Counter(frozenset(s for s in w if s in PLACE) for line in LINES.values() for w in line)
    words = Counter({w: n for w, n in words.items() if len({PLACE[s] for s in w}) > 1})
    common = Counter(dict(words.most_common(150)))
    print(f"{words.total()} words with two or more different notes")
    rng = random.Random(SEED)
    rings = [dealt(rng) for _ in range(DEALS)]
    for name, scale in SCALES.items():
        found = [shares(words, PLACE, scale, k) for k in range(SIZE)]
        print(f"\n## {name}\n  chord  " + " ".join(f"+{k}:{c:.0%}" for k, (c, _) in enumerate(found)) + "\n  smooth " + " ".join(f"+{k}:{s:.0%}" for k, (_, s) in enumerate(found)))
        for i, what in enumerate(("chord", "smooth")):
            own = max(shares(common, PLACE, scale, k)[i] for k in range(SIZE))
            others = sorted(max(shares(common, ring, scale, k)[i] for k in range(SIZE)) for ring in rings)
            print(f"  best shift, {what}, 150 commonest sign sets: ring {own:.0%}; dealt rings middle {others[DEALS // 2]:.0%}, top {others[-1]:.0%}; {sum(o >= own for o in others) / DEALS:.0%} do as well")


if __name__ == "__main__":
    main()
