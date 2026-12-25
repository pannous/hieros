#!/usr/bin/env python3
"""Is y- after a pause (line start, drawing) the pause form of qo- and o-, or a sign put before a finished word?
One prefix in three forms must stand before the same signs. An added sign leaves a common word when taken away.
For words opening with y-, o-, qo-, d-, s-: what follows the prefix, and how often the rest is a word that
stands at least COMMON times inside lines; first words of a paragraph left out.
Last: words opening with ch or sh, bare and with one of MARKS in front."""
import sys
from collections import Counter

from seed_words import SIGN
from voynich_corpus import tokens

COMMON = 10
MARKS, BENCHES = "yds", ("ch", "sh")
PREFIXES = ("y", "d", "s", "o", "qo")
SHOWN = 6
MIN_WORDS = 30
MIN_REST = 2  # signs left after the prefix


def split(word, prefix):
    signs = SIGN.findall(word)
    size = len(SIGN.findall(prefix))
    return "".join(signs[size:]) if signs[:size] == SIGN.findall(prefix) and len(signs) >= size + MIN_REST else None


def main():
    found = [t for t in tokens() if t.locus == "P"]
    place = {"line start": [t.word for t in found if t.line_pos == "first" and not t.para_start],
             "after a drawing": [t.word for t in found if t.after_gap],
             "inside the line": [t.word for t in found if t.line_pos == "mid" and not t.after_gap]}
    common = {w for w, n in Counter(place["inside the line"]).items() if n >= COMMON}
    for name, words in place.items():
        print(f"{name}: {len(words)} words")
        for prefix in PREFIXES:
            rests = [rest for w in words if (rest := split(w, prefix))]
            if len(rests) < MIN_WORDS:
                continue
            following = Counter(SIGN.findall(rest)[0] for rest in rests).most_common(SHOWN)
            print(f"  {prefix + '-':4}{len(rests):6} ({len(rests) / len(words):4.0%})  rest is a common word {sum(r in common for r in rests) / len(rests):4.0%}   before: "
                  + "  ".join(f"{sign} {n / len(rests):.0%}" for sign, n in following))
        bare = sum(w.startswith(BENCHES) for w in words) / len(words)
        marked = sum(w[0] in MARKS and w[1:].startswith(BENCHES) for w in words) / len(words)
        print(f"  ch-/sh- words: bare {bare:.1%}, with y-, d- or s- in front {marked:.1%}\n")


if __name__ == "__main__":
    sys.exit(main())
