#!/usr/bin/env python3
"""After a syllable ending in a consonant, does the next syllable shun consonants, as Voynich words after -n, -r, -s
shun qo-, gallows, l-, r- (probes/shunned_openings.py)? Observed/expected of the next opening after each kind of ending,
in chant Latin (editors' syllables), prose Latin and Bavarian (our splitter); all neighbours, and split into
neighbours inside one word and across a word edge. Expected = shares of the same neighbour set."""
import re
import sys
from collections import Counter

from chant_letters import CHANTS
from ring_dot_vowels import german_words
from ring_syllables import LATIN_WORDS
from scribal_ties import GERMAN_SYLLABLE, INITIAL_V_AS_U, SYLLABLE
from underlay_syllables import underlay

VOWELS = "aeiouyäöü"
CODAS = {"vowel": VOWELS, "n": "n", "r": "r", "s": "s", "m": "m", "t": "t", "n/r/s": "nrs"}
ONSETS = {"vowel": VOWELS, "h": "h", "stop": "pbtdckgq", "l/r": "lr", "s": "s", "m/n": "mn", "f/v/other": "fvwjxz"}


def split(words, pattern):
    """Each word as a list of its syllables; words that do not split without loss are left out."""
    pieces = ((w, pattern.findall(w)) for w in (re.sub(INITIAL_V_AS_U, "u", w.lower()) for w in words))
    return [syllables for w, syllables in pieces if "".join(syllables) == w]


def neighbours(words):
    """(last letter, first letter, inside one word?) for every two syllables in a row"""
    flat = [(syllable.lower(), i) for word in words for i, syllable in enumerate(word) if syllable]
    return [(a[-1], b[0], i > 0) for (a, _), (b, i) in zip(flat, flat[1:])]


def show(title, pairs):
    n = len(pairs)
    print(f"  {title} ({n})\n    {'after':8}{'n':>7}" + "".join(f"{o:>11}" for o in ONSETS))
    openings = Counter(o for _, b in pairs for o, letters in ONSETS.items() if b in letters)
    for coda, ends in CODAS.items():
        after = [b for a, b in pairs if a in ends]
        if after:
            print(f"    -{coda:7}{len(after):7}" + "".join(
                f"{sum(b in letters for b in after) * n / (len(after) * max(openings[o], 1)):11.2f}" for o, letters in ONSETS.items()))


def main():
    texts = {"chant Latin": [w for path in sorted(CHANTS.glob("*.gabc")) for w in underlay(path)],
             "prose Latin": split(LATIN_WORDS, SYLLABLE),
             "Bavarian": split(german_words(), GERMAN_SYLLABLE)}
    for name, words in texts.items():
        print(name)
        found = neighbours(words)
        show("all neighbours", [(a, b) for a, b, _ in found])
        show("inside a word", [(a, b) for a, b, inside in found if inside])
        show("across a word edge", [(a, b) for a, b, inside in found if not inside])


if __name__ == "__main__":
    sys.exit(main())
