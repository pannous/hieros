#!/usr/bin/env python3
"""How strong is the word-edge link in a text whose scribe wrote a sound rule across words?
Notker of St Gallen (about 1000): a word opens with p t k after a pause or a voiceless sound, with b d g after a vowel or l r m n.
Text: his Boethius, prologue and first chapters (Bibliotheca Augustana, data/notker/boethius.html, not committed), Latin phrases included.
Link in bits as in edge_by_length (400 pairs per draw), against the same text with the rule undone (p t k written b d g)
and against the Voynich. Pairs across punctuation are left out, as pairs across drawings are in the Voynich."""
import html
import random
import re
import sys
import unicodedata
from pathlib import Path
from statistics import mean, stdev

from edge_by_length import DRAWS, LANGUAGES, draw, lines_of, pairs_of
from repeat_pool import SEED

TEXT = Path(__file__).parent / "data/notker/boethius.html"
START, END = "S anctus", "bibliotheca Augustana"
UNDONE = str.maketrans("ptkc", "bdgg")
STOPS = "bdgptkc"
VOICED_ENDS = "aeiouylrmn"
HARD = "ptkc"


def phrases():
    text = re.sub(r"(?s)<(script|style).*?</\1>", "", TEXT.read_bytes().decode("latin-1"))
    text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", text)))
    text = text[text.index(START):].split(END)[0].replace(START, "Sanctus")
    plain = "".join(ch for ch in unicodedata.normalize("NFD", text.lower()) if not unicodedata.combining(ch))
    return [words for part in re.split(r"[.,;:?!()]", plain) if (words := re.findall(r"[a-z]+", part))]


def undone(word):
    return word[0].translate(UNDONE) + word[1:]


def main():
    rng = random.Random(SEED)
    text = phrases()
    pairs = [p for words in text for p in zip(words, words[1:])]
    print(" / ".join(" ".join(words) for words in text[:12]))
    print(f"{sum(map(len, text))} words, {len(pairs)} pairs inside phrases\n")
    for name, wanted in (("after vowel, l r m n", True), ("after other sounds", False)):
        stops = [b[0] for a, b in pairs if b[0] in STOPS and (a[-1] in VOICED_ENDS) == wanted]
        print(f"  {name:24} p t k: {sum(s in HARD for s in stops) / len(stops):5.0%} of {len(stops)} words opening with b d g p t k")
    opening = [words[0][0] for words in text if words[0][0] in STOPS]
    print(f"  {'after punctuation':24} p t k: {sum(s in HARD for s in opening) / len(opening):5.0%} of {len(opening)}\n")
    texts = {"Notker": pairs, "Notker, rule undone": [(a, undone(b)) for a, b in pairs]}
    for name, language in LANGUAGES.items():
        texts[f"Voynich, {name}"] = [p for line in lines_of(lambda t, language=language: t.L == language) for p in pairs_of(line) if p]
    for name, found in texts.items():
        values = [draw(found, rng) for _ in range(DRAWS)]
        print(f"  {name:24}{len(found):7} pairs  link {mean(values):.3f} ± {stdev(values):.3f} bits")


if __name__ == "__main__":
    sys.exit(main())
