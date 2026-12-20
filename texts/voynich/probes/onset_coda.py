#!/usr/bin/env python3
"""Onset × coda co-occurrence gaps in Voynich words, the sound-free analogue of Chinese syllable constraints
(e.g. Middle Chinese avoids a labial initial with a labial coda). A word = optional prefix + onset + … + coda.
Prints observed/expected for each onset/coda pair; strong avoidances (O/E ≪ 1 with enough expected) group
signs into classes without assigning sounds."""
import re
from collections import Counter
from voynich_corpus import tokens

PREFIX = r"(?:qo|q|o|y|a)?"
ONSETS = ["ckh", "cth", "cph", "cfh", "ch", "sh", "k", "t", "p", "f", "d", "s", "l", "r"]
CODAS = {"aiin": r"a?i+n", "aiir": r"a?i+r", "ain": r"ain", "dy": r"dy", "ey": r"e+y", "y": r"y", "l": r"l",
         "r": r"r", "m": r"m", "s": r"s", "o": r"o"}
WORD = re.compile("^" + PREFIX + "(" + "|".join(ONSETS) + ")")
CODA = re.compile("(?:" + "|".join(f"(?P<{name}>{pattern})" for name, pattern in CODAS.items()) + ")$")
MIN_EXPECTED = 30
SHOWN = 15


def pairs():
    for t in tokens():
        onset, coda = WORD.match(t.word), CODA.search(t.word)
        if onset and coda and coda.start() >= onset.end(1):
            yield onset.group(1), coda.lastgroup


def main():
    observed = Counter(pairs())
    by_onset, by_coda, total = Counter(), Counter(), sum(observed.values())
    for (o, c), n in observed.items():
        by_onset[o] += n
        by_coda[c] += n
    codas = [c for c, _ in by_coda.most_common()]
    print("O/E   " + " ".join(f"{c:>5}" for c in codas))
    for o, n in by_onset.most_common():
        print(f"{o:4}{n:6} " + " ".join(f"{observed[o, c] / (n * by_coda[c] / total):5.2f}" for c in codas))
    scored = [(observed[o, c] / (by_onset[o] * by_coda[c] / total), o, c, observed[o, c])
              for o in by_onset for c in codas if by_onset[o] * by_coda[c] / total >= MIN_EXPECTED]
    print("\nstrongest avoidances (O/E, onset, coda, observed):")
    for row in sorted(scored)[:SHOWN]:
        print(f"  {row[0]:.2f} {row[1]:4} {row[2]:5} {row[3]}")


if __name__ == "__main__":
    main()
