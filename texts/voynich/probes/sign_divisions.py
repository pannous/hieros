#!/usr/bin/env python3
"""Does the Voynich tie of letters to word places survive coarser sign divisions?
Same measure as probes/positional_ties.py, overall and at equal word length (probes/scribal_ties.py)."""
import random
import re
import sys

from positional_ties import tie
from repeat_pool import SEED
from scribal_ties import by_length
from voynich_corpus import tokens

DIVISIONS = {  # each a regex that cuts an EVA word into signs; earlier alternatives win
    "every stroke (ch sh cth one sign)": r"c[ktpf]h|[cs]h|@\d+;|.",
    "i-runs + final, e-runs as one": r"c[ktpf]h|[cs]h|i+[nrlm]?|e+|@\d+;|.",
    "also ch/sh + e, a/o + iin, qo": r"qo|c[ktpf]he*|[cs]he*|[ao]i+[nrlm]?|i+[nrlm]?|e+|@\d+;|.",
    "also ol or al ar am dy as one": r"qo|c[ktpf]he*|[cs]he*|[ao]i+[nrlm]?|i+[nrlm]?|[oa][lrm]|dy|e+|@\d+;|.",
}


def main():
    words = [t.word for t in tokens() if t.locus == "P"]
    for name, pattern in DIVISIONS.items():
        sign = re.compile(pattern)
        units = [sign.findall(w) for w in words]
        long_enough = [u for u in units if len(u) >= 3]
        mean = sum(map(len, units)) / len(units)
        print(f"{name}: mean {mean:.1f} signs, all words of 3+ signs {tie(long_enough)[0]:.2f} bits")
        by_length("  by length 3 4 5 6 7", units)


if __name__ == "__main__":
    random.seed(SEED)
    sys.exit(main())
