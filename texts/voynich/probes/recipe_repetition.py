#!/usr/bin/env python3
"""Can formulaic recipe prose be as repetitive as the Voynich text? Every text is cut into windows of equal size and compared by
different words, share of the ten commonest words, a word repeated at once, and a word followed by a near twin (one letter changed).
Recipes: CoReMA, Cooking Recipes of the Middle Ages (Graz, CC BY 4.0), TEI files in probes/data/corema,
from https://gams.uni-graz.at/o:corema.<id>/TEI_SOURCE"""
import random
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

from ring_dot_vowels import german_words
from ring_syllables import LATIN_WORDS
from voynich_corpus import tokens

RECIPES = Path(__file__).resolve().parent / "data" / "corema"
TEI = "{http://www.tei-c.org/ns/1.0}"
LEFT_OUT = {TEI + tag for tag in ("note", "am", "del", "fw")}  # editors' notes, abbreviation marks (kept: their expansion), deletions, headers
WINDOW, TOP, TWIN_LENGTH, SEED = 3000, 10, 4, 1


def text_of(node):
    inside = "" if node.tag in LEFT_OUT else (node.text or "") + "".join(text_of(child) for child in node)
    if node.tag == TEI + "w":  # a word broken over two lines
        inside = re.sub(r"[\s=-]+", "", inside)
    return inside + (node.tail or "")


def plain_words(text):
    letters = "".join(c for c in unicodedata.normalize("NFD", text.lower().replace("ſ", "s")) if not unicodedata.combining(c))
    return re.findall(r"[^\W\d_]+", letters)


def recipe_book(path):
    root = ET.parse(path).getroot()
    date, body = root.find(f".//{TEI}origDate"), root.find(f".//{TEI}body")
    label = " ".join("".join(date.itertext()).split())[:34] if date is not None else ""
    return label, plain_words(text_of(body)) if body is not None else []


def near_twins(a, b):
    """one letter changed, added or dropped; equal words do not count"""
    if a == b or min(len(a), len(b)) < TWIN_LENGTH or abs(len(a) - len(b)) > 1:
        return False
    start = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
    return a[start + (len(a) >= len(b)):] == b[start + (len(b) >= len(a)):]


def measures(words):
    pairs = list(zip(words, words[1:]))
    counts = Counter(words)
    return (len(counts), 100 * sum(n for _, n in counts.most_common(TOP)) / len(words),
            100 * sum(a == b for a, b in pairs) / len(pairs), 100 * sum(near_twins(a, b) for a, b in pairs) / len(pairs))


def average(words):
    windows = [measures(words[i:i + WINDOW]) for i in range(0, len(words) - WINDOW + 1, WINDOW)]
    return [sum(column) / len(windows) for column in zip(*windows)]


def main():
    rng = random.Random(SEED)
    paragraphs = [t for t in tokens() if t.locus == "P"]
    texts = {"Voynich, all": [t.word for t in paragraphs]}
    for language in "AB":
        texts[f"Voynich, Currier {language}"] = [t.word for t in paragraphs if t.L == language]
    texts["Latin"], texts["Bavarian (Megenberg)"] = LATIN_WORDS, german_words()
    for path in sorted(RECIPES.glob("*.xml")):
        try:
            label, words = recipe_book(path)
        except ET.ParseError as error:
            print(f"UNREADABLE {path.name}: {error}", file=sys.stderr)
            continue
        texts[f"recipes {path.stem} {label}"] = words
    print(f"windows of {WINDOW} words; in brackets the same words in stirred order")
    print(f"{'text':52} {'words':>7} {'different':>9} {'top 10 %':>8} {'repeated %':>14} {'near twin %':>14}")
    for name, words in texts.items():
        if len(words) < WINDOW:
            continue
        stirred = words[:]
        rng.shuffle(stirred)
        different, top, repeated, twins = average(words)
        _, _, repeated_stirred, twins_stirred = average(stirred)
        print(f"{name:52} {len(words):7} {different:9.0f} {top:8.1f} {repeated:6.2f} ({repeated_stirred:4.2f}) {twins:7.2f} ({twins_stirred:4.2f})")
        print("    " + " ".join(f"{w} {100 * n / len(words):.1f}" for w, n in Counter(words).most_common(TOP)))


if __name__ == "__main__":
    sys.exit(main())
