"""The f116v spell "six marix morix vix" as a pattern with the letters swapped: which four words in a row are built the
same way? s-ix mar-ix mor-ix v-ix: one ending, middle pair differing in one place, outer pair in the first place."""
import random
import re
import sys
from collections import defaultdict

from voynich_corpus import tokens

BENCHES = {"cth": "T", "ckh": "K", "cph": "P", "cfh": "F", "ch": "C", "sh": "S", "iin": "N", "in": "M"}
SEED, SHUFFLES = 1, 100
UNIT = "{1,3}"
# groups: s ix m a r o v
EXACT = r"(.)(..) (.)(.)(.)\2 \3(.)\5\2 (.)\2"
WORDY = rf"(.{UNIT})(.{UNIT}) (.{UNIT})(.{UNIT})(.{UNIT})\2 \3(.{UNIT})\5\2 (.{UNIT})\2"
NO_R = rf"(.{UNIT})(.{UNIT}) (.{UNIT})(.{UNIT})()\2 \3(.{UNIT})\2 (.{UNIT})\2"
PATTERNS = {"exact, one sign per letter": EXACT, "1-3 signs per letter": WORDY, "same, the r not written": NO_R}


def units(word):
    for signs, one in BENCHES.items():
        word = word.replace(signs, one)
    return word


def plain(word):
    return "".join(next((s for s, one in BENCHES.items() if one == x), x) for x in word)


def hits(pages, pattern, turn):
    found, rule = [], re.compile(pattern)
    for page, words in pages.items():
        for i in range(len(words) - 3):
            four = [turn(w) for w in words[i:i + 4]]
            m = rule.fullmatch(" ".join(four))
            if m and len({g for g in m.groups() if g}) == len([g for g in m.groups() if g]):
                found.append((page, words[i:i + 4], m.groups()))
    return found


def main():
    pages = defaultdict(list)
    for t in tokens():
        pages[t.folio, t.locus].append(units(t.word))
    assert hits({"spell": "six marix morix vix".split()}, EXACT, str), "the spell must match its own pattern"
    rng = random.Random(SEED)
    for name, pattern in PATTERNS.items():
        for pen, turn in {"forwards": str, "each word backwards": lambda w: w[::-1]}.items():
            found, chance = hits(pages, pattern, turn), 0
            for _ in range(SHUFFLES):
                chance += len(hits({p: rng.sample(ws, len(ws)) for p, ws in pages.items()}, pattern, turn))
            print(f"\n### {name}, {pen}: {len(found)} found, {chance / SHUFFLES:.2f} with the words of each page stirred")
            for (folio, locus), four, groups in found:
                print(f"  {folio} {locus}: {' '.join(map(plain, four)):45} s ix m a r o v = {' '.join(plain(g if pen == 'forwards' else g[::-1]) or '-' for g in groups)}")


if __name__ == "__main__":
    sys.exit(main())
