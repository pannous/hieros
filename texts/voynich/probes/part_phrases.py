#!/usr/bin/env python3
"""One part of every word carries the text, the rest is free filler (night shift 2026-12-26): whole words then never repeat as phrases, but the carrying
part alone does. Every word is cut into front mark, opening, rest of the body, ending (letter_per_word.parts); every choice of parts, and a few others
(tall sign, first or last sign, number of signs …), gives one symbol a word. The symbols run on over the lines of a page. Counted: equal stretches of symbols
in two places, as long as gives at most CHANCE_PAIRS by chance (words dealt inside their line), and a quarter longer. Words that have nothing in the part are kept, or left out.
Beside it Latin and Bavarian, one letter a word, all letters or put together until only 12 or 6 kinds are left.
usage: PYTHONPATH=. python3 part_phrases.py > part_phrases.out
"chosen": only some words count, the others are nulls; a sign tells the reader which (words with a certain front mark, body, ending, the word after such a
one, every second or third word, a fixed place in the line). Every choice with every single part. Chance = the chosen symbols dealt inside their page.
Latin is cut down to as few letters as the choice leaves. Only varied stretches on two different pages count: runs of words without the part repeat by themselves. PYTHONPATH=. python3 part_phrases.py chosen > part_phrases_chosen.out"""
import random
import re
import sys
from collections import Counter
from itertools import combinations, groupby
from multiprocessing import Pool

from free_spellings import LANGUAGES, one_sign, spelled
from letter_per_word import LANGUAGE, parts
from own_or_next import FULL
from phrases_across_spaces import equal_pairs
from spell_key_without_x import LINES

SIGNALS, SHORT, STEPS, FEWEST, SIZES, TOP = "eioaylrdsn", 4, (2, 3, 4, 5), 600, (600, 1500, 4000), 16
SEED, DEALS, CHANCE_PAIRS, LENGTHS, KINDS, EXAMPLES = 1, 6, 30, range(2, 80), (12, 6), 6
NAMES = ("front", "opening", "rest", "ending")
OTHERS = {"tall sign": lambda w: "".join(re.findall("[tkpfTKPF]", one_sign(w))), "benches": lambda w: "".join(re.findall("[CSTKPF]", one_sign(w))),
          "first sign": lambda w: one_sign(w)[0], "last sign": lambda w: w[-1], "middle signs": lambda w: one_sign(w)[1:-1],
          "number of signs": lambda w: str(len(one_sign(w))), "e and i counted": lambda w: f"{w.count('e')}{w.count('i')}",
          "ring signs, no a o y": lambda w: re.sub("[aoyeihn]", "", one_sign(w).replace("C", "c")), "no e i, no a o y": lambda w: re.sub("[aoyei]", "", one_sign(w))}


def varied_pairs(pages, length):
    """stretch → pairs of different pages that have it; stretches filled to more than half by one symbol do not count"""
    where = Counter(x for s in pages for x in {s[i:i + length] for i in range(len(s) - length + 1)})
    return {x: n * (n - 1) // 2 for x, n in where.items() if n > 1 and 2 * max(map(x.count, set(x))) <= length}


def on_two_pages(pages, length):
    return sum(varied_pairs(pages, length).values())


def measured(job, count=equal_pairs):
    """symbols by page and line → stretch, pairs, pairs by chance"""
    name, pages = job
    rng, number = random.Random(SEED), {}
    pages = [[[chr(0x100 + number.setdefault(x, len(number))) for x in line] for line in page] for page in pages]
    joined = lambda ps: ["".join(x for line in page for x in line) for page in ps]
    own, dealt = joined(pages), [joined([[rng.sample(line, len(line)) for line in page] for page in pages]) for _ in range(DEALS)]
    chance = lambda n: sum(count(d, n) for d in dealt) / DEALS
    length = next((n for n in LENGTHS if chance(n) <= CHANCE_PAIRS), None)  # a bare next() would end the pool's work silently
    if length is None:
        return name, len(number), None
    if count is on_two_pages:
        symbols, found = {i: x for x, i in number.items()}, varied_pairs(own, length)
        name = (*name[:2], name[2] + "\n      " + "  |  ".join(" ".join(str(symbols[ord(c) - 0x100]) or "-" for c in x) for x in sorted(found, key=found.get, reverse=True)[:EXAMPLES])) if name[1] == "Voynich" else name
    return name, len(number), [(n, count(own, n), chance(n)) for n in (length, length + max(1, length // 4))]


def measured_on_two_pages(job):
    return measured(job, on_two_pages)


def marks(word):
    """everything that could tell the reader that a word counts"""
    front, first, rest, ending = parts(word)
    yield f"front {front or 'none'}"
    yield f"opening {first or 'none'}"
    yield f"ending {ending or 'none'}"
    yield f"last sign {word[-1]}"
    yield from (f"has {sign}" if sign in one_sign(word) else f"has no {sign}" for sign in SIGNALS)
    yield "has a tall sign" if re.search("[tkpf]", word) else "has no tall sign"
    yield "has a bench" if re.search("[cs]h|c[tkpf]h", word) else "has no bench"
    yield "short word" if len(one_sign(word)) < SHORT else "long word"


def choices(page):
    """choice → words of the page that count, in order"""
    out, before = {}, None
    for line in page:
        for i, word in enumerate(line):
            names = {f"has: {m}" for m in marks(word)} | {f"word {i + 1} of the line", f"word {len(line) - i} from the end"}
            if i:
                names |= {f"after: {m}" for m in marks(line[i - 1])}
            for name in names:
                out.setdefault(name, []).append(word)
    words = [w for line in page for w in line]
    return out | {f"every {n}. word": words[n - 1::n] for n in STEPS} | {f"every {n}. word of the line": [w for line in page for w in line[k::n]] for n in STEPS for k in (0,)}


def chosen():
    rng, jobs = random.Random(SEED), []
    single = {n: (lambda w, i=i: parts(w)[i]) for i, n in enumerate(NAMES)} | OTHERS | {"whole word": lambda w: w, "front + opening": lambda w: "".join(parts(w)[:2])}
    for hand in "AB":
        pages, taken = [[line for _, line in page] for _, page in groupby(((p[0], line) for p, line in LINES.items() if LANGUAGE[p[0]] == hand), key=lambda x: x[0])], {}
        for number, page in enumerate(pages):
            for name, words in choices(page).items():
                taken.setdefault(name, {})[number] = words
        for choice, by_page in taken.items():
            if sum(map(len, by_page.values())) >= FEWEST:
                jobs += [((hand, "Voynich", f"{choice} | {name}"), [[[way(w) for w in words]] for words in by_page.values()]) for name, way in single.items()]
        for size in SIZES:
            for language in LANGUAGES:
                plain = spelled(LANGUAGES[language], FULL)[:size]
                for kinds in KINDS:
                    joined = {x: i % kinds for i, x in enumerate(rng.sample(FULL, len(FULL)))}
                    jobs.append(((hand, language, f"{size} letters, {kinds} kinds"), [[[joined[x] for x in plain[i:i + size // len(pages) + 1]]] for i in range(0, size, size // len(pages) + 1)]))
    with Pool() as pool:
        results = pool.map(measured_on_two_pages, jobs, chunksize=8)
    empty = [r for r in results if r[2] is None]
    print(f"{len(empty)} of {len(results)} readings left out: nearly always the same symbol ({max((r[1] for r in empty), default=0)} kinds at most)")
    results = [r for r in results if r[2]]
    score = lambda r: r[2][0][1] / max(r[2][0][2], 1)
    for hand in "AB":
        for kind in ("texts", "Voynich"):
            some = sorted((r for r in results if r[0][0] == hand and (r[0][1] == "Voynich") == (kind == "Voynich")), key=score, reverse=True)
            print(f"\n## {hand}, {kind}: {len(some)} readings, half of them above {score(some[len(some) // 2]):.1f}x")
            for (_, text, name), kinds, rows in some[:TOP]:
                name, _, shown = name.partition("\n")
                print(f"{text:15} {name:52} {kinds:5} kinds   " + "   ".join(f"{n:2} words: {k:6} pairs, dealt {c:5.1f}" for n, k, c in rows) + (f"\n{shown}" if shown else ""))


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
    chosen() if "chosen" in sys.argv else main()
