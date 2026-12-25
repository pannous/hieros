#!/usr/bin/env python3
"""After -y the next word tends to open with a gallows, after -n -r -l with a bench (front marks qo-, o-, y- … taken
off). Two readings: two kinds of word alternate, or the ending itself picks the next sign.
1. Kinds of word: the opening of a word would tell about the opening one and two words on, whatever the ending is.
2. The ending: the link dies at distance 2, and stays when the rest of the word is held fixed (okal, okar, okain, oky:
   one body, other endings). Everything against the same lines in stirred order."""
import random
from collections import Counter, defaultdict

from codebook_numbers import without_front
from homonyms import glyphs as drawn
from junction_spacing import information, voynich_lines
from number_order import SEED

ROUNDS, DISTANCES, LEAST_PER_SIDE, SHOWN = 100, (1, 2, 3), 15, 14
GALLOWS_SIGNS, BENCH_SIGNS = set("ktpf"), set("cs")
ENDINGS = {"y": "y", "n": "n/r/l", "r": "n/r/l", "l": "n/r/l"}


def opening(stem):
    """gallows, bench or other; s counts as a bench only in sh"""
    if stem and stem[0] in GALLOWS_SIGNS:
        return "gallows"
    return "bench" if len(stem) > 1 and stem[0] in BENCH_SIGNS and stem[1] in "hktpf" else "other"


def body(word):
    """the word without its ending: okain → ok, okal → ok, okedy → oke"""
    text = "".join(word)
    for ending in ("aiiin", "aiin", "ain", "al", "ar", "am", "ol", "or", "dy", "y"):
        if text.endswith(ending):
            return text[:-len(ending)]
    return text


def conditional(triples):
    """information between the first two, with the third held fixed"""
    groups = defaultdict(list)
    for a, b, held in triples:
        groups[held].append((a, b))
    return sum(len(g) * information(g) for g in groups.values()) / len(triples)


def links(lines, distance):
    """lines of (ending, opening, body); the link of this word's ending and of its opening with a later opening"""
    pairs = [(a, b) for x in lines for a, b in zip(x, x[distance:])]
    return {"ending → opening": information([(a[0], b[1]) for a, b in pairs]),
            "opening → opening": information([(a[1], b[1]) for a, b in pairs]),
            "ending → opening, same opening": conditional([(a[0], b[1], a[1]) for a, b in pairs]),
            "opening → opening, same ending": conditional([(a[1], b[1], a[0]) for a, b in pairs]),
            "ending → opening, same body": conditional([(a[0], b[1], a[2]) for a, b in pairs])}


def above_chance(lines, rng):
    stirred = [[rng.sample(x, len(x)) for x in lines] for _ in range(ROUNDS)]
    for distance in DISTANCES:
        real, chance = links(lines, distance), [links(s, distance) for s in stirred]
        print(f"distance {distance}:")
        for name, bits in real.items():
            by_chance = [c[name] for c in chance]
            print(f"   {name:34} {bits - sum(by_chance) / ROUNDS:+.4f} bits, "
                  f"as high in {sum(c >= bits for c in by_chance)}/{ROUNDS} stirred texts")


def by_body(lines):
    """for one body with both kinds of ending: how often the next stem opens with a gallows or a bench"""
    seen = defaultdict(Counter)
    for x in lines:
        for a, b in zip(x, x[1:]):
            if a[0] in ENDINGS:
                seen[a[2]][ENDINGS[a[0]], b[1]] += 1
    rows, agree = [], Counter()
    for stem, c in seen.items():
        size = {e: sum(n for (e2, _), n in c.items() if e2 == e) for e in ("y", "n/r/l")}
        if min(size.values()) >= LEAST_PER_SIDE:
            share = {(e, o): c[e, o] / size[e] for e in size for o in ("gallows", "bench")}
            rows.append((sum(size.values()), stem, size, share))
            agree["gallows more after y"] += share["y", "gallows"] > share["n/r/l", "gallows"]
            agree["bench more after n/r/l"] += share["y", "bench"] < share["n/r/l", "bench"]
    print(f"\nSame body, other ending ({len(rows)} bodies): " + ", ".join(f"{k} in {v}" for k, v in agree.items()))
    for _, stem, size, share in sorted(rows, reverse=True)[:SHOWN]:
        print(f"   {stem or '(ending alone)':14} {drawn(stem) if stem else '':8} next gallows {share['y', 'gallows']:4.0%} after -y ({size['y']}), "
              f"{share['n/r/l', 'gallows']:4.0%} after -n -r -l ({size['n/r/l']});  next bench {share['y', 'bench']:4.0%} / "
              f"{share['n/r/l', 'bench']:4.0%}")


def main():
    written = voynich_lines()
    lines = [[(w[-1], opening(s), body(w)) for w, s in zip(line, stems)]
             for line, stems in zip(written, without_front(written))]
    print("openings: " + "  ".join(f"{k} {v}" for k, v in Counter(w[1] for x in lines for w in x).most_common()))
    above_chance(lines, random.Random(SEED))
    by_body(lines)


if __name__ == "__main__":
    main()
