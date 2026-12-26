#!/usr/bin/env python3
"""Are lists of holy names as monotonous as the Voynich text? (user 2026-12-26: the "secret name for God" on f116v)
The charm name on f116v goes back to the Semiphoras lists of the Liber Razielis: words made of few letters, turned round and round.
h1/h2 = bits per letter alone / after the letter before it, on samples of one size, because short texts always look poorer.
Texts: data/holy_names/*.htm (esotericarchives.com: Raziel Sloane 3826/3846, Liber Juratus, Ars Notoria).
usage: PYTHONPATH=. python3 holy_names.py > holy_names.out"""
import html
import random
import re

import numpy as np

from entropy_languages import DATA, entropies
from recipe_repetition import RECIPES, recipe_book
from ring_syllables import LATIN_WORDS
from voynich_corpus import tokens

FOLDER = DATA / "holy_names"
NAME_LIST = re.compile(r"(?:\b[A-Za-z]{1,16}\b\s*[,.+|]\s*){6,}")  # six or more single words, each closed by a mark
MOSES = ("Here beginneth Sem", "Here endeth the booke")
AARON = ("Creato r Saday, hayloce", "keep well these")
ORDINARY = set("and of the to in is or et in de est non ad cum per that with for art not op gh lih cf ps sun moon".split())
SAMPLES, SEED = 200, 1


def page(name):
    text = re.sub(r"<!--.*?-->", " ", (FOLDER / f"{name}.htm").read_text(errors="replace"), flags=re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", text)))


def names(text):
    words = [w.lower() for run in NAME_LIST.findall(text) for w in re.findall("[A-Za-z]+", run)]
    return [w for w in words if w not in ORDINARY]


def between(text, marks):
    start = text.index(marks[0])
    return text[start:text.index(marks[1], start)]


def measure(words, letters, rng):
    """mean h1, h2 and share of different words over samples of whole words with about `letters` letters"""
    found = []
    for _ in range(SAMPLES):
        start, sample, size = rng.randrange(len(words)), [], 0
        while size < letters:
            word = words[(start + len(sample)) % len(words)]
            sample.append(word)
            size += len(word) + 1
        found.append((*entropies(list(" ".join(sample)))[:2], len(set(sample)) / len(sample)))
    return np.mean(found, axis=0)


def main():
    raziel = page("raziel")
    lists = {"names on Aaron (eya, hyeba …)": names(between(raziel, AARON)), "Semiphoras of Moses, all": names(between(raziel, MOSES)),
             "Liber Juratus, name lists": names(page("juratus")), "Ars Notoria, name lists": names(page("notoria"))}
    plain = {"Voynich": [t.word for t in tokens() if t.locus == "P" and t.word.isalpha()], "Latin": [w.lower() for w in LATIN_WORDS],
             "German recipes": [w for path in sorted(RECIPES.glob("b*.xml")) for w in recipe_book(path)[1]]}
    for name, words in lists.items():
        size = sum(len(w) + 1 for w in words)
        print(f"\n## {name}: {len(words)} words, {size} letters\n   {' '.join(words[:45])}\n{'':28}h1     h2   different words")
        for label, source in {name: words, **plain}.items():
            h1, h2, share = measure(source, size, random.Random(SEED))
            print(f"  {label[:24]:24}{h1:6.2f} {h2:6.2f}   {share:.0%}")


if __name__ == "__main__":
    main()
