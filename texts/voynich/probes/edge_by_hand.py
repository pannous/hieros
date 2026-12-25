#!/usr/bin/env python3
"""Does the link from the last sign of a word to the first sign of the next follow the hand or Currier's language?
Hand 3 writes both. Link = information in bits within lines minus the same with words stirred inside their lines;
every group cut to the same number of pairs (whole lines drawn at random, repeated), since small samples inflate it.
Also: words after -y that open with qo-, against words after other endings."""
import random
import sys
from collections import defaultdict
from statistics import mean, stdev

from seed_words import SIGN
from syllable_contact import entropy
from repeat_pool import SEED
from voynich_corpus import tokens

PAIRS = 400  # per draw; small, so that hand 3 in A (f58) and hand 5 take part
DRAWS = 200
GROUPINGS = {"hand and language": lambda t: f"hand {t.H}, {t.L}", "hand, language and section": lambda t: f"hand {t.H}, {t.L}, {t.I}"}


def neighbours(lines):
    return [pair for line in lines for pair in zip(line, line[1:])]


def information(pairs):
    lasts, firsts = zip(*((SIGN.findall(a)[-1], SIGN.findall(b)[0]) for a, b in pairs))
    return entropy(lasts) + entropy(firsts) - entropy(list(zip(lasts, firsts)))


def draw(lines, rng):
    chosen, count = [], 0
    for line in rng.sample(lines, len(lines)):
        if count >= PAIRS:
            break
        chosen.append(line)
        count += len(line) - 1
    return information(neighbours(chosen)) - information(neighbours([rng.sample(line, len(line)) for line in chosen]))


def share_qo(pairs, after_y):
    nexts = [b for a, b in pairs if a.endswith("y") == after_y]
    return sum(b.startswith("qo") for b in nexts) / len(nexts)


def main():
    rng = random.Random(SEED)
    for title, key in GROUPINGS.items():
        groups = defaultdict(lambda: defaultdict(list))
        for t in tokens():
            if t.locus == "P":
                groups[key(t)][t.folio, t.line].append(t.word)
        print(f"{title:28}{'pairs':>7}{'link, bits':>16}{'qo- after -y':>14}{'after others':>14}")
        for name, lines in sorted(groups.items()):
            lines = [line for line in lines.values() if len(line) > 1]
            pairs = neighbours(lines)
            if len(pairs) < PAIRS:
                continue
            values = [draw(lines, rng) for _ in range(DRAWS)]
            print(f"  {name:26}{len(pairs):7}{mean(values):9.3f} ± {stdev(values):.3f}{share_qo(pairs, True):13.0%}{share_qo(pairs, False):14.0%}")
        print()


if __name__ == "__main__":
    sys.exit(main())
