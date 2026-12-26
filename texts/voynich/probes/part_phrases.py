#!/usr/bin/env python3
"""One part of every word carries the text, the rest is free filler (night shift 2026-12-26): whole words then never repeat as phrases, but the carrying
part alone does. Every word is cut into front mark, opening, rest of the body, ending (letter_per_word.parts); every choice of parts, and a few others
(tall sign, first or last sign, number of signs …), gives one symbol a word. The symbols run on over the lines of a page. Counted: equal stretches of symbols
in two places, as long as gives at most CHANCE_PAIRS by chance (words dealt inside their line), and a quarter longer. Words that have nothing in the part are kept, or left out.
Beside it Latin and Bavarian, one letter a word, all letters or put together until only 12 or 6 kinds are left.
usage: PYTHONPATH=. python3 part_phrases.py > part_phrases.out"""
import random
import re
from collections import Counter
from itertools import combinations, groupby
from multiprocessing import Pool

from free_spellings import LANGUAGES, one_sign, spelled
from letter_per_word import LANGUAGE, parts
from own_or_next import FULL
from phrases_across_spaces import equal_pairs
from spell_key_without_x import LINES

SEED, DEALS, CHANCE_PAIRS, LENGTHS, KINDS, EXAMPLES = 1, 6, 30, range(2, 80), (12, 6), 6
NAMES = ("front", "opening", "rest", "ending")
OTHERS = {"tall sign": lambda w: "".join(re.findall("[tkpfTKPF]", one_sign(w))), "benches": lambda w: "".join(re.findall("[CSTKPF]", one_sign(w))),
          "first sign": lambda w: one_sign(w)[0], "last sign": lambda w: w[-1], "middle signs": lambda w: one_sign(w)[1:-1],
          "number of signs": lambda w: str(len(one_sign(w))), "e and i counted": lambda w: f"{w.count('e')}{w.count('i')}",
          "ring signs, no a o y": lambda w: re.sub("[aoyeihn]", "", one_sign(w).replace("C", "c")), "no e i, no a o y": lambda w: re.sub("[aoyei]", "", one_sign(w))}


def measured(job):
    """symbols by page and line → stretch, pairs, pairs by chance"""
    name, pages = job
    rng, number = random.Random(SEED), {}
    pages = [[[chr(0x100 + number.setdefault(x, len(number))) for x in line] for line in page] for page in pages]
    joined = lambda ps: ["".join(x for line in page for x in line) for page in ps]
    own, dealt = joined(pages), [joined([[rng.sample(line, len(line)) for line in page] for page in pages]) for _ in range(DEALS)]
    chance = lambda n: sum(equal_pairs(d, n) for d in dealt) / DEALS
    length = next(n for n in LENGTHS if chance(n) <= CHANCE_PAIRS)
    return name, len(number), [(n, equal_pairs(own, n), chance(n)) for n in (length, length + max(1, length // 4))]


def main():
    rng, jobs = random.Random(SEED), []
    ways = {" + ".join(c): (lambda w, c=c: "|".join(x for n, x in zip(NAMES, parts(w)) if n in c).strip("|")) for k in range(1, 5) for c in combinations(NAMES, k)} | OTHERS
    for hand in "AB":
        pages = [[line for _, line in page] for _, page in groupby(((p[0], line) for p, line in LINES.items() if LANGUAGE[p[0]] == hand), key=lambda x: x[0])]
        for name, way in ways.items():
            taken = [[[way(w) for w in line] for line in page] for page in pages]
            jobs.append(((hand, "Voynich", name), taken))
            if any(not x for page in taken for line in page for x in line):
                jobs.append(((hand, "Voynich", f"{name}, empty left out"), [[[x for x in line if x] for line in page] for page in taken]))
        for language in LANGUAGES:
            plain = spelled(LANGUAGES[language], FULL)
            for kinds in (len(FULL), *KINDS):
                joined, text = {x: i % kinds for i, x in enumerate(rng.sample(FULL, len(FULL)))}, iter(plain)
                jobs.append(((hand, language, f"a letter a word, {kinds} kinds"), [[[joined[next(text)] for _ in line] for line in page] for page in pages]))
    with Pool() as pool:
        results = pool.map(measured, jobs, chunksize=1)
    for (hand, text, name), kinds, rows in sorted(results, key=lambda r: (r[0][0], r[0][1] == "Voynich", -r[2][0][1] / max(r[2][0][2], .2))):
        print(f"{hand}  {text:15} {name:44} {kinds:5} kinds   " + "   ".join(f"{n:2} words: {k:6} pairs, dealt {c:5.1f} = {k / max(c, .2):6.1f}x" for n, k, c in rows))


if __name__ == "__main__":
    main()
