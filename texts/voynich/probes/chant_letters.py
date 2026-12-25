#!/usr/bin/env python3
"""Could the text be melodies written in letters (as in the Dijon tonary, 11th c., with a letter for every pitch)? Neighbouring note groups repeat and vary there.
GregoBase corpus 0.4 (CC0, github.com/bacor/gregobasecorpus): 9,130 chants, note letters a-m. Two ways to form words:
the notes of one syllable, or the notes of one Latin word. A line is a phrase up to the next bar. Near twins: one letter changed, four letters or more.
Only the first verse of a hymn is used, since the others have the same tune; chants shorter than MIN_WORDS are left out."""
import random
import re
import sys
from collections import Counter, defaultdict
from math import log2
from pathlib import Path

from repeat_pool import SEED, rates, stirred_rates
from ring_syllables import LATIN_WORDS
from voynich_corpus import tokens

CHANTS = Path(__file__).parent / "data/chant"
KINDS = {"an": "antiphons", "hy": "hymns", "al": "alleluias", "gr": "graduals", "rb": "short responses", "re": "responsories", "tr": "tracts", "in": "introits"}
MIN_WORDS, SAMPLE, SHOWN = 8, 30000, 24
SYLLABLE = re.compile(r"([^()]*)\(([^)]*)\)")
NO_PITCH = re.compile(r"\[[^\]]*\]|[cf]b?[1-4]|[a-m][xy#]|z0|[^a-mA-M]")
SECOND_VERSE = re.compile(r"\b2\.")


def phrases(path, by_word):
    head, _, body = path.read_text(errors="replace").partition("%%")
    lines, joined = [[]], False
    for text, notes in SYLLABLE.findall(SECOND_VERSE.split(body)[0]):
        pitches = NO_PITCH.sub("", notes).lower()
        if pitches and by_word and joined and not re.search(r"\s", text) and lines[-1]:
            lines[-1][-1] += pitches
        elif pitches:
            lines[-1].append(pitches)
        joined = joined and not re.search(r"\s", text) or bool(pitches)
        if re.search("[;:]", notes):
            lines.append([])
            joined = False
    kind = re.search(r"office-part:\s*(\w*)", head)
    return kind.group(1) if kind else "", [line for line in lines if line]


def next_letter_entropy(words):
    text = " ".join(words)
    pairs, first = Counter(zip(text, text[1:])), Counter(text[:-1])
    return -sum(n / (len(text) - 1) * log2(n / first[a]) for (a, _), n in pairs.items())


def show(name, lines, rng):
    words = [w for line in lines for w in line]
    top = 100 * sum(n for _, n in Counter(words[:SAMPLE]).most_common(10)) / len(words[:SAMPLE])
    cells = [rates(words), stirred_rates(lines, rng), stirred_rates([words], rng)]
    print(f"{name:27}{len(words):7}{len(set(words[:SAMPLE])):7}{top:6.1f}{sum(map(len, words)) / len(words):6.1f}{next_letter_entropy(words):6.2f}   "
          + "   ".join(f"{a:5.2f} / {b:5.2f}" for a, b in cells))


def main():
    rng, lines = random.Random(SEED), defaultdict(list)
    for t in tokens():
        if t.locus == "P":
            lines[t.folio, t.line].append(t.word)
    print(f"{'':27}{'words':>7}{'forms':>7}{'top10':>6}{'long':>6}{'h2':>6}   equal % / near twins %: real order, stirred in line, everywhere")
    show("Voynich (EVA)", list(lines.values()), rng)
    show("Latin", [LATIN_WORDS[i:i + 8] for i in range(0, SAMPLE, 8)], rng)
    for by_word in (False, True):
        books = defaultdict(list)
        for path in sorted(CHANTS.glob("*.gabc")):
            kind, found = phrases(path, by_word)
            if sum(map(len, found)) >= MIN_WORDS:
                books[KINDS.get(kind, "other")] += found
        print("\nnotes of one " + ("Latin word" if by_word else "syllable"))
        for kind, found in books.items():
            show(kind, found, rng)
            print("     " + " ".join(w for line in found[40:60] for w in line[:SHOWN])[:150])


if __name__ == "__main__":
    sys.exit(main())
