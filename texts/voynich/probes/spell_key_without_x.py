#!/usr/bin/env python3
"""Does the spell key need r = x? (user 2026-12-26: "we can't have r equals x, or is there any reason?") The ring has its own sign x,
so x is given to that sign and r has to take another letter; what does each letter for r cost, and how does the text then read?
usage: PYTHONPATH=. python3 spell_key_without_x.py > spell_key_without_x.out"""
import random
import re
from collections import Counter
from multiprocessing import Pool

from holy_names import MOSES, between, names, page
from ring_full_alphabet import joined
from spell_key_checks import S1
from spell_shift import LATIN, RHYMES, SEED, best_keys, costs
from voynich_corpus import tokens

SAMPLES, SHOWN_LINES = ("f1r", "f3r", "f49v", "f78r", "f103r", "f116r"), 4
RING_X = "x"  # the ring's own x sign, left out of the counted words because it is so rare
HOLY = [w for w in names(between(page("raziel"), MOSES)) if len(w) > 1]


def paragraph_lines():
    lines = {}
    for t in tokens():
        if t.locus == "P" and re.fullmatch("[acdefhiklmnopqrsty]+", t.word):
            lines.setdefault((t.folio, t.line), []).append(t.word)
    return lines


LINES = paragraph_lines()
WORDS = Counter(joined(w) for line in LINES.values() for w in line)
SIGNS = [s for s, _ in Counter(s for w, n in WORDS.items() for s in w * n).most_common(len(LATIN) - 1)] + [RING_X]


def fitted(case):
    """(name, bits, key): the best key with some letters given"""
    name, spells, fixed = case
    words = Counter({w: n for w, n in WORDS.items() if set(w) <= set(SIGNS)})
    return (name, *best_keys(costs(spells), words, SIGNS, random.Random(SEED), fixed)[0])


def read(line, key):
    return " ".join("".join(key.get(s, "?") for s in joined(w)) for w in line)


def main():
    both = RHYMES + HOLY
    ring_x = {RING_X: "x"}
    cases = [("nothing given", both, {}), ("ring x = x", both, ring_x), ("names of the Semiphoras only, ring x = x", HOLY, ring_x),
             ("every sign that looks Latin is that letter", both, {s: s for s in "oldrkmfptsycq" + RING_X})]
    cases += [(f"r = {b}", both, {"r": b} if b == "x" else ring_x | {"r": b}) for b in LATIN]
    with Pool() as pool:
        found = pool.map(fitted, cases, chunksize=1)
    print("## Bits a letter against the spells; the lower the closer")
    for name, bits, key in found:
        print(f"  {bits:.3f}  {name:42} " + " ".join(f"{s}={key[s]}" for s in SIGNS))
    shown = [k for folio in SAMPLES for k in [k for k in LINES if k[0] == folio][:SHOWN_LINES]]
    print("\n## S1, r = x\n" + "\n".join(f"  {k[0]}.{k[1]:<3} {read(LINES[k], S1)}" for k in shown))
    for name, _, key in found[1:4]:
        print(f"\n## {name}\n" + "\n".join(f"  {k[0]}.{k[1]:<3} {read(LINES[k], key)}" for k in shown))
    print("\n## EVA\n" + "\n".join(f"  {k[0]}.{k[1]:<3} {' '.join(LINES[k])}" for k in shown))
    for name, spells in (("rhyming spells", RHYMES), ("names of the Semiphoras", HOLY)):
        print(f"\n{name}: words ending in x {sum(w.endswith('x') for w in spells)} of {len(spells)}")
    print(f"Voynich words ending in r: {sum(n for w, n in WORDS.items() if w.endswith('r')) / WORDS.total():.1%}; r not at the end: {sum(n * w[:-1].count('r') for w, n in WORDS.items()) / sum(n * w.count('r') for w, n in WORDS.items()):.0%} of all r")


if __name__ == "__main__":
    main()
