#!/usr/bin/env python3
"""Free choice between a letter's own ring sign and its neighbour (night shift 2026-12-26). Isidore's shift "for A write B" used only when
the pen prefers it: a letter is written with its own ring sign or with the next one, whichever flows better after the word before. So the
word before would influence the next word without any key, and the same letter would have two signs.
Reading: every ring sign has two letters (its place, or the place before / after); the row of choices that looks most like Latin is taken.
Beside it: the same freedom with the ring signs dealt to the places at random, and Latin that really was written this way.
usage: PYTHONPATH=. python3 own_or_next.py > own_or_next.out"""
import random
from multiprocessing import Pool

from ring_syllables import DIRECTIONS, ISIDORE_LATIN, RUN, interpolated_chance
from spell_key_checks import RING
from spell_key_without_x import LINES
from spell_shift import LATIN

DEALS, SIZE, SEED, BEST_LINES = 100, 5000, 1, 14
SHOWN = [("f1r", 1), ("f1r", 2), ("f3r", 1), ("f78r", 3), ("f78r", 4), ("f103r", 1), ("f103r", 2), ("f116r", 1)]
FULL = LATIN.upper().replace("V", "")  # u and v are one letter; W and J do not exist
FULL = FULL.replace("T", "TU")
ALPHABETS = {"Isidore's 17": ISIDORE_LATIN, "full 22": FULL}
CHOICES = {"own or the letter before": (0, -1), "own or the letter after": (0, 1)}
OFF_RING = {"a": "AU", "e": "EI", "i": "I", "n": "NM"}  # o has a ring place but may also be the plain vowel; h only marks the bench
SIGNS = [s for s in RING if s != "o"]
chance = interpolated_chance(RUN)


def letters_of(places, alphabet, choice):
    """sign → the letters it may stand for"""
    size = len(alphabet)
    table = {s: "".join(dict.fromkeys(alphabet[(p - 1 + step) % size] for step in choice)) for s, p in places.items()}
    return OFF_RING | table | {"o": "OA"}


def latin_most(signs, table):
    """(bits a letter, reading) of the choices that together look most like Latin"""
    paths = {("", ""): (0.0, None)}
    for sign in signs:
        new = {}
        for (a, b), (score, past) in paths.items():
            for c in table[sign]:
                value = score - (chance(a, b, c) if a else 0)
                if (b, c) not in new or value < new[b, c][0]:
                    new[b, c] = value, (past, c)
        paths = new
    score, past = min(paths.values(), key=lambda x: x[0])
    read = []
    while past:
        past, letter = past
        read.append(letter)
    return score / max(1, len(signs) - 2), "".join(read[::-1])


def bare(line):
    return [w for w in (w.replace("h", "") for w in line) if w]


def written(direction):
    """all lines in this pen direction, h taken off"""
    return {place: DIRECTIONS[direction](bare(line)) for place, line in LINES.items()}


def spaced(words, table):
    bits, read = latin_most("".join(words), table)
    out, at = [], 0
    for w in words:
        out.append(read[at:at + len(w)])
        at += len(w)
    return bits, " ".join(out)


def sample(direction):
    """whole lines from the entire book"""
    text = written(direction)
    places = random.Random(SEED).sample(sorted(text), len(text))
    return "".join("".join(text[p]) for p in places)[:SIZE]


def measured(case):
    direction, alphabet, choice, places = case
    return latin_most(sample(direction), letters_of(places, ALPHABETS[alphabet], CHOICES[choice]))[0]


def written_latin(alphabet, choice):
    """Latin put into this cipher with random choices and read back: (bits, share of letters right)"""
    table, rng = letters_of(RING, ALPHABETS[alphabet], CHOICES[choice]), random.Random(SEED)
    signs_for = {}
    for sign, letters in table.items():
        for x in letters:
            signs_for.setdefault(x, []).append(sign)
    plain = [x for x in RUN[:SIZE * 2] if x in signs_for][:SIZE]
    bits, read = latin_most("".join(rng.choice(signs_for[x]) for x in plain), table)
    missing = "".join(x for x in ALPHABETS[alphabet] if x not in signs_for)
    return bits, sum(a == b for a, b in zip(plain, read)) / len(plain), missing


def main():
    rng = random.Random(SEED)
    dealt = [RING | dict(zip(SIGNS, rng.sample([RING[s] for s in SIGNS], len(SIGNS)))) for _ in range(DEALS)]
    cases = [(d, a, c) for d in DIRECTIONS if d != "every second word backwards" for a in ALPHABETS for c in CHOICES]
    with Pool() as pool:
        bits = pool.map(measured, [(*case, places) for case in cases for places in [RING, *dealt]], chunksize=8)
    plain = "".join(x for x in RUN[:SIZE])
    print(f"## Bits a letter (lower = more Latin); Latin itself {latin_most(plain, {x: x for x in plain})[0]:.2f}")
    results = []
    for i, case in enumerate(cases):
        real, *others = bits[i * (DEALS + 1):(i + 1) * (DEALS + 1)]
        results.append((sum(o <= real for o in others) / DEALS, real, case))
        latin_bits, right, missing = written_latin(*case[1:])
        print(f"  {', '.join(case):70} ring {real:.2f}   dealt {sum(others) / DEALS:.2f}, best {min(others):.2f}, as good or better {results[-1][0]:.0%}"
              f"   | Latin written so {latin_bits:.2f}, {right:.0%} of letters come back, no sign for {missing or '-'}")
    for _, _, (direction, alphabet, choice) in sorted(results)[:4]:
        table, text = letters_of(RING, ALPHABETS[alphabet], CHOICES[choice]), written(direction)
        print(f"\n### {direction}, {alphabet}, {choice}: " + " ".join(f"{s}={x}" for s, x in table.items()))
        for place in SHOWN:
            print(f"  {place[0]}.{place[1]:<3} {spaced(text[place], table)[1]}")
        read = sorted((*spaced(words, table), place) for place, words in text.items() if len("".join(words)) >= 25)
        print("  most Latin lines of the book:")
        for b, line, place in read[:BEST_LINES]:
            print(f"  {b:.2f} {place[0]}.{place[1]:<3} {line}   <  {' '.join(LINES[place])}")


if __name__ == "__main__":
    main()
