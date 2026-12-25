#!/usr/bin/env python3
"""How many different words remain once assumed attachments are stripped and accepted spelling variants merged?
A one-word-one-syllable reading needs about 400-3,700 kinds in 30,000 units (pinyin to Tibetan); the raw Voynich has
about 6,400. After each step: kinds among the first SAMPLE words, tie of signs to word places (probes/positional_ties.py),
and the ending-to-opening link (probes/syllable_contact.py)."""
import random
import re
import sys

from positional_ties import tie
from repeat_pool import SEED
from seed_words import SIGN
from syllable_contact import entropy
from vc_units import boundary
from voynich_corpus import tokens

SAMPLE = 30_000
STEPS = [  # cumulative rewrites of the EVA word
    ("raw", []),
    ("o-, qo-, y- stripped (article)", [(r"^(qo|o|y)(?=.)", "")]),
    ("e-runs and i-runs as one", [(r"e+", "e"), (r"i+", "i")]),
    ("sh = ch", [(r"sh", "ch")]),
    ("k = t, p = f, all bench gallows alike", [(r"c[ktpf]h", "cth"), (r"k", "t"), (r"p", "f")]),
    ("a = o", [(r"a", "o")]),
]


def main():
    rng = random.Random(SEED)
    words = [t.word for t in tokens() if t.locus == "P"][:SAMPLE]
    rules = []
    print(f"{'step':42}{'kinds':>7}{'tie 3+':>8}{'link':>8}")
    for name, extra in STEPS:
        rules += extra
        for pattern, value in extra:
            words = [re.sub(pattern, value, w) for w in words]
        units = [SIGN.findall(w) for w in words]
        link = boundary(units, rng) / min(entropy([u[-1] for u in units]), entropy([u[0] for u in units]))
        print(f"{name:42}{len(set(words)):7}{tie([u for u in units if len(u) >= 3])[0]:8.2f}{link:8.1%}")


if __name__ == "__main__":
    sys.exit(main())
