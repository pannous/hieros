#!/usr/bin/env python3
"""Several signs for one letter, and spaces put anywhere: do longer phrases come back once both are taken away? (night shift 2026-12-26)
A real text repeats phrases. If the scribe chose freely between signs for one letter and cut the stream where he liked, no phrase looks the same
twice, but it does as soon as the right signs are put together and the spaces are closed. No key is needed. All combinations of MERGES are tried on
the joined lines; counted are equal stretches of signs in two places, beside the same words dealt again inside their line. The stretch is taken as long
as makes about CHANCE_PAIRS pairs by chance. Second chance level ("joints"): words change places only inside their page and only with words that begin
and end alike, so that the known link from an ending to the next beginning stays. Beside it Latin and Bavarian, every letter with two signs chosen freely, cut into pieces at random places; "half" = only every other
letter's two signs put together again.
usage: PYTHONPATH=. python3 phrases_across_spaces.py > phrases_across_spaces.out"""
import random
import re
from collections import Counter, defaultdict
from itertools import combinations
from multiprocessing import Pool

from free_spellings import LANGUAGES, spelled
from letter_per_word import LANGUAGE
from own_or_next import FULL
from spell_key_without_x import LINES

SEED, DEALS, CHANCE_PAIRS, LENGTHS, SHOWN, EXAMPLES = 1, 5, 30, range(5, 40), 6, 12
MERGES = {"t k p f": ("[kpf]", "t"), "ch sh": ("sh", "ch"), "e runs": ("e+", "e"), "i runs": ("i+", "i"), "a o y": ("[ay]", "o"),
          "r s": ("s(?!h)", "r"), "l d": ("d", "l"), "n m": ("m", "n"), "no q": ("q", "")}
ORDER = sorted(MERGES, key=lambda name: name != "ch sh")  # sh must go before s


def merged(word, names):
    for name in (n for n in ORDER if n in names):
        word = re.sub(*MERGES[name], word)
    return word


def equal_pairs(streams, length):
    return sum(n * (n - 1) // 2 for n in Counter(s[i:i + length] for s in streams for i in range(len(s) - length + 1)).values())


def same_joints(lines, pages, rng):
    """words dealt inside their page among the words with the same first and last sign"""
    spots = defaultdict(list)
    for i, (line, page) in enumerate(zip(lines, pages)):
        for k, w in enumerate(line):
            spots[page, w[0], w[-1]].append((i, k))
    out = [list(line) for line in lines]
    for group in spots.values():
        for (i, k), (j, m) in zip(group, rng.sample(group, len(group))):
            out[i][k] = lines[j][m]
    return out


def measured(job):
    """stretch length, pairs found, pairs by chance (dealt in the line, dealt with the joints kept), for the stretch with about CHANCE_PAIRS and
    one a quarter longer"""
    name, lines, pages = job
    rng = random.Random(SEED)
    streams = ["".join(line) for line in lines]
    dealt = [["".join(rng.sample(line, len(line))) for line in lines] for _ in range(DEALS)]
    joints = [["".join(line) for line in same_joints(lines, pages, rng)] for _ in range(DEALS)]
    chance = lambda length, deals=dealt: sum(equal_pairs(d, length) for d in deals) / DEALS
    length = next(n for n in LENGTHS if chance(n) <= CHANCE_PAIRS)
    return name, [(n, equal_pairs(streams, n), chance(n), chance(n, joints)) for n in (length, length * 5 // 4)]


def cut_anywhere(text, shape, rng):
    """the text in lines and pieces as long as the Voynich's, piece lengths dealt, so the cuts know nothing of the words"""
    lengths = [len(w) for line in shape for w in line]
    rng.shuffle(lengths)
    sizes, at, out = iter(lengths), 0, []
    for line in shape:
        row = []
        for _ in line:
            size = next(sizes)
            row.append(text[at:at + size])
            at += size
        out.append([piece for piece in row if piece])
    return out


def examples(lines, places, names, length):
    """the longest stretches that come back, with the words they stand in"""
    found = defaultdict(list)
    for place, line in zip(places, lines):
        letters = [(s, k) for k, w in enumerate(line) for s in merged(w, names)]
        for i in range(len(letters) - length + 1):
            found["".join(s for s, _ in letters[i:i + length])].append((place, " ".join(line[letters[i][1]:letters[i + length - 1][1] + 1])))
    taken = set()
    for stretch, where in sorted(found.items(), key=lambda x: -len(x[1])):
        if len(where) > 1 and not taken & {p for p, _ in where}:
            taken |= {p for p, _ in where}
            yield stretch, where


def main():
    rng = random.Random(SEED)
    combos = [c for n in range(len(MERGES) + 1) for c in combinations(MERGES, n)]
    places = {hand: [p for p, line in LINES.items() if LANGUAGE[p[0]] == hand and len(line) > 1] for hand in "AB"}
    pages = {hand: [p[0] for p in places[hand]] for hand in "AB"}
    voynich = {hand: [LINES[p] for p in places[hand]] for hand in "AB"}
    jobs = [((f"Voynich {hand}", c), [[m for w in line if (m := merged(w, c))] for line in voynich[hand]], pages[hand]) for hand in "AB" for c in combos]
    for language in LANGUAGES:
        for hand in "AB":
            plain = spelled(LANGUAGES[language], FULL)
            two_signs = "".join(x.lower() if rng.random() < .5 else x for x in plain)
            half = "".join(x.upper() if x.upper() in FULL[::2] else x for x in two_signs)
            for state, text in (("one sign a letter", plain), ("two signs a letter", two_signs), ("two signs a letter, half", half)):
                jobs.append(((f"{language}, as long as {hand}", state), cut_anywhere(text, voynich[hand], rng), pages[hand]))
    with Pool() as pool:
        results = pool.map(measured, jobs, chunksize=1)
    show = lambda name, rows: print(f"{name[0]:26} " + "   ".join(f"{n:2} signs: {k:5} pairs, dealt {c:6.1f}, joints {j:6.1f}" for n, k, c, j in rows)
                                    + f"   {name[1] if isinstance(name[1], str) else ' + '.join(name[1]) or 'as written'}")
    for name, rows in results[2 * len(combos):]:
        show(name, rows)
    for hand in "AB":
        own = [r for r in results if r[0][0] == f"Voynich {hand}"]
        print()
        show(*own[0])
        best = sorted(own, key=lambda r: -r[1][0][1] / max(r[1][0][3], .2))[:SHOWN]
        for r in best:
            show(*r)
        (_, names), rows = best[0]
        for stretch, where in list(examples(voynich[hand], places[hand], names, rows[0][0]))[:EXAMPLES]:
            print(f"    {stretch:26} " + " | ".join(f"{p[0]}.{p[1]} {words}" for p, words in where[:4]))


if __name__ == "__main__":
    main()
