#!/usr/bin/env python3
"""Is the first word of a line an empty word, chosen without regard to the page? For words at each place of a line:
how often does the word stand inside another line of the same page (pool = neither first nor last word of its line),
against the same with the words of that place dealt again among pages of equal section, language and hand (DRAWS draws).
Real / dealt above 1 = the word belongs to its page. Paragraph first lines are left out as targets.
Exact, as body (mark y/d/s and prefix qo-/o-/y- off) and fuzzy (near twins). Then the same for the kinds of first word."""
import random
import re
import sys
from collections import defaultdict
from functools import lru_cache

from line_marks import MARKED
from line_start_bodies import body
from recipe_repetition import near_twins
from repeat_pool import SEED
from voynich_corpus import tokens

DRAWS = 100
MIN_WORDS = 4  # shorter lines have no separate first, second, middle and last word
BENCH = re.compile(r"c?[sc]h")
MEASURES = {"exact": (lambda w, first: w, False), "body": (body, False), "fuzzy": (lambda w, first: w, True)}


@lru_cache(None)
def twins(a, b):
    return a == b or near_twins(a, b)


def belongs(word, line, pool, fuzzy):
    if fuzzy:
        return any(twins(word, other) for other, lines in pool.items() if lines - {line})
    return bool(pool.get(word, set()) - {line})


def share(words, places, pools, fuzzy):
    return sum(belongs(w, t.line, pools[t.folio], fuzzy) for w, t in zip(words, places)) / len(places)


def dealt(words, groups, rng):
    result = [None] * len(words)
    for members in groups.values():
        for i, j in zip(members, rng.sample(members, len(members))):
            result[i] = words[j]
    return result


def main():
    rng = random.Random(SEED)
    lines = defaultdict(list)
    for t in tokens():
        if t.locus == "P":
            lines[t.folio, t.line].append(t)
    lines = {k: v for k, v in lines.items() if len(v) >= MIN_WORDS}
    targets = defaultdict(list)
    for toks in lines.values():
        if toks[0].para_start:
            continue
        first = toks[0]
        kind = "marked ch/sh" if MARKED.match(first.word) else "bare ch/sh" if BENCH.match(first.word) else "other"
        targets["first"].append(first)
        targets["first, " + kind].append(first)
        targets["second"].append(toks[1])
        targets["middle"].append(rng.choice(toks[2:-1]))
        targets["last"].append(toks[-1])
    print("share of words found inside another line of the page: real / dealt (90 % of draws) = ratio")
    for measure, (reduce, fuzzy) in MEASURES.items():
        print(measure)
        pools = defaultdict(lambda: defaultdict(set))
        for (folio, number), toks in lines.items():
            for t in toks[1:-1]:
                pools[folio][reduce(t.word, False)].add(number)
        for place, toks in targets.items():
            words = [reduce(t.word, place.startswith("first")) for t in toks]
            groups = defaultdict(list)
            for i, t in enumerate(toks):
                groups[t.I, t.L, t.H].append(i)
            real = share(words, toks, pools, fuzzy)
            chance = sorted(share(dealt(words, groups, rng), toks, pools, fuzzy) for _ in range(DRAWS))
            mean = sum(chance) / DRAWS
            print(f"  {place:20} {len(toks):5}  {real:6.1%} / {mean:6.1%} ({chance[DRAWS // 20]:.1%}-{chance[-DRAWS // 20]:.1%}) = {real / mean:.2f}")


if __name__ == "__main__":
    sys.exit(main())
