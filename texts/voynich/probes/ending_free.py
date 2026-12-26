#!/usr/bin/env python3
"""Endings as free choices (night shift 2026-12-26). -y -dy -aiin -ar -ol … would be different ways to write any word ending, picked to suit
the next word; only the body carries letters. So every body is read from the f57v ring, and at every ending the reader puts the ending
that fits best (or none, and the word runs on into the next one: one Voynich word need not be one word).
Front marks qo-, o-, y- are left out, as they follow the word before. Backwards the endings become the starts of the words.
Beside it: ring signs dealt to the places at random with the same freedom, and a real text written this way and read back.
usage: PYTHONPATH=. python3 ending_free.py > ending_free.out"""
import random
import re
from collections import Counter
from multiprocessing import Pool

from own_or_next import ALPHABETS, LANGUAGES, SHOWN, SIGNS, spelled
from ring_syllables import interpolated_chance
from spell_key_checks import RING
from spell_key_without_x import LINES

DEALS, SIZE, SEED, BEST_LINES, FORMS = 60, 4000, 1, 8, 16
PARTS = re.compile(r"(qo(?=.)|o(?=[ktpfcsdlr].)|y(?=.))?(.*?)(a?i*n|a?i*r|[ao]?[lrm]|dy|[ydsgo])?")
VOWELS = {"a": "AU", "e": "EI", "i": "I", "n": "N", "o": "OA"}
OFFSETS = {"o = A": 0, "o = start, l = A": -1}
FREE = "*"


def units(word):
    """the signs of the body, then the ending as one unit; h only marks the bench"""
    _, body, ending = PARTS.fullmatch(word).groups()
    return [*body.replace("h", ""), *([FREE] if ending else [])]


def usual_edges(language, alphabet, size, backwards):
    """the commonest one- to three-letter word endings (or starts), at least a letter being left over"""
    edges = Counter()
    for w in LANGUAGES[language]:
        w = spelled([w], ALPHABETS[alphabet])
        for n in (1, 2, 3):
            if len(w) > n:
                edges[w[:n] if backwards else w[-n:]] += n
    return [e for e, _ in edges.most_common(size)]


def options(places, case):
    language, alphabet, offset, backwards = case
    letters = ALPHABETS[alphabet]
    table = VOWELS | {s: letters[(p - 1 + OFFSETS[offset]) % len(letters)] for s, p in places.items() if s != "o"}
    edges = ["", *usual_edges(language, alphabet, FORMS, backwards)]
    table = {s: list(x) for s, x in table.items()}
    return table | {FREE: [*edges, *((" " + e if backwards else e + " ") for e in edges)]}


def chance_of(case):
    language, alphabet, *_ = case
    return interpolated_chance(" ".join(spelled([w], ALPHABETS[alphabet]) for w in LANGUAGES[language]))


def likeliest(signs, table, chance):
    """(bits a sign, reading per sign) of the endings and vowels that together look most like the language"""
    paths = {("", " "): (0.0, None)}
    for s in signs:
        new = {}
        for (a, b), (score, past) in paths.items():
            for piece in table[s]:
                x, y, value = a, b, score
                for c in piece:
                    if c != " " or y != " ":
                        value -= chance(x, y, c)
                        x, y = y, c
                if (x, y) not in new or value < new[x, y][0]:
                    new[x, y] = value, (past, piece)
        paths = new
    score, past = min(paths.values(), key=lambda p: p[0])
    read = []
    while past:
        past, piece = past
        read.append(piece)
    return score / max(1, len(signs)), read[::-1]


def signs_of(line, backwards):
    signs = [s for w in line for s in units(w)]
    return signs[::-1] if backwards else signs


def sample(backwards):
    places = random.Random(SEED).sample(sorted(LINES), len(LINES))
    return [s for p in places for s in signs_of(LINES[p], backwards)][:SIZE]


def measured(job):
    case, places = job
    return likeliest(sample(case[3]), options(places, case), chance_of(case))[0]


def written_so(case):
    """the language written this way: usual endings become the free unit; share of letters that come back"""
    language, alphabet, _, backwards = case
    table = options(RING, case)
    sign_for = {x: s for s, letters in table.items() if s != FREE for x in letters}
    edges, plain, signs = sorted(usual_edges(language, alphabet, FORMS, backwards), key=len, reverse=True), [], []
    for w in LANGUAGES[language][:SIZE // 3]:
        w = spelled([w], ALPHABETS[alphabet])
        edge = next((e for e in edges if len(w) > len(e) and (w.startswith(e) if backwards else w.endswith(e))), "")
        body = [x for x in (w[len(edge):] if backwards else w[:len(w) - len(edge)]) if x in sign_for]
        plain += [" " + edge, *body] if backwards else [*body, edge + " "]
        signs += [FREE, *map(sign_for.get, body)] if backwards else [*map(sign_for.get, body), FREE]
    bits, read = likeliest(signs, table, chance_of(case))
    ends = [(a, b) for a, b, s in zip(plain, read, signs) if s == FREE]
    return bits, sum(a == b for a, b in ends) / len(ends)


def show(case):
    table, chance = options(RING, case), chance_of(case)
    print(f"\n### {name_of(case)}: " + " ".join(f"{s}={'/'.join(x)}" for s, x in table.items() if s != FREE))
    for p in SHOWN:
        print(f"  {p[0]}.{p[1]:<3} {''.join(likeliest(signs_of(LINES[p], case[3]), table, chance)[1])}")
    read = []
    for p, line in LINES.items():
        signs = signs_of(line, case[3])
        if len(signs) >= 18 and signs.count(FREE) <= len(signs) / 2:
            read.append((*likeliest(signs, table, chance), p))
    print("  closest lines of the book:")
    for bits, pieces, p in sorted(read)[:BEST_LINES]:
        print(f"  {bits:.2f} {p[0]}.{p[1]:<3} {''.join(pieces)}   <  {' '.join(LINES[p])}")


def name_of(case):
    return f"{case[0]}, {case[1]}, {case[2]}, {'whole line from the right' if case[3] else 'forwards'}"


def main():
    rng = random.Random(SEED)
    dealt = [RING | dict(zip(SIGNS, rng.sample([RING[s] for s in SIGNS], len(SIGNS)))) for _ in range(DEALS)]
    cases = [(language, a, o, b) for language in LANGUAGES for a in ALPHABETS for o in OFFSETS for b in (False, True)]
    with Pool() as pool:
        bits = pool.map(measured, [(case, places) for case in cases for places in [RING, *dealt]], chunksize=4)
        own = pool.map(written_so, cases)
    results = []
    print("## Bits a sign, lower = closer to the language")
    for i, case in enumerate(cases):
        real, *others = bits[i * (DEALS + 1):(i + 1) * (DEALS + 1)]
        results.append((sum(o <= real for o in others) / DEALS, real, case))
        print(f"  {name_of(case):78} ring {real:.2f}   dealt {sum(others) / DEALS:.2f}, best {min(others):.2f}, as good or better {results[-1][0]:.0%}   | the language written so {own[i][0]:.2f}, {own[i][1]:.0%} of the endings come back")
    for _, _, case in sorted(results)[:4]:
        show(case)


if __name__ == "__main__":
    main()
