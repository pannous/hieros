#!/usr/bin/env python3
"""Does a paragraph's first line draw on the line just above it, or on the first lines of other paragraphs?
Words not first in their line (Voynich: also without p/f); share of them with a word at most one sign away
in one comparison line. The same comparisons run on German cookery books with true manuscript lines
(CoReMA, one recipe = one paragraph) as the real-text control."""
import random
import re
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict

from line_distance import MIN_LINES
from recipe_repetition import RECIPES, TEI, plain_words, text_of
from seed_words import SIGN, close
from voynich_corpus import tokens

SEED = 1
FULL = 6  # usable words that make a comparison line count as full
LINE, PAGE, RECIPE = "\x02", "\x03", "\x01"  # markers that never occur in the text and are not whitespace


def voynich_pages():
    """pages -> paragraphs -> lines -> usable words (as sign lists)"""
    lines = defaultdict(list)
    for t in tokens():
        if t.locus == "P":
            lines[t.folio, t.line].append(t)
    pages = defaultdict(list)
    for (folio, _), toks in lines.items():
        if toks[0].para_start or not pages[folio]:
            pages[folio].append([])
        words = [x.word for x in toks]
        pages[folio][-1].append([SIGN.findall(w) for w in words[1:] if not re.search("[pf]", w)])
    return list(pages.values())


def cookery_pages():
    """pages -> recipes -> lines -> usable words; a recipe opening in mid-line stays in the paragraph above"""
    pages = []
    for path in sorted(RECIPES.glob("*.xml")):
        body = ET.parse(path).getroot().find(f".//{TEI}body")
        if body is None or len(list(body.iter(TEI + "lb"))) < MIN_LINES:
            continue
        for node in body.iter(TEI + "seg"):
            if node.get("type") is None:
                node.text = RECIPE + (node.text or "")
        for tag, mark in (("lb", LINE), ("pb", PAGE), ("cb", PAGE)):
            for node in body.iter(TEI + tag):
                node.tail = mark + (node.tail or "")
        text = re.sub(f"{RECIPE}(\\s*){LINE}", LINE + RECIPE, text_of(body))
        for page in text.split(PAGE):
            paragraphs = []
            for line in page.split(LINE):
                if line.strip().startswith(RECIPE) or not paragraphs:
                    paragraphs.append([])
                paragraphs[-1].append(plain_words(line)[1:])
            pages.append([p for p in paragraphs if any(p)])
    return pages


def rate(words, other):
    return sum(any(close(w, o) for o in other) for w in words), len(words)


def compare(pages, rng):
    totals = defaultdict(lambda: [0, 0])
    for paragraphs in pages:
        for i, p in enumerate(paragraphs):
            others = [q for j, q in enumerate(paragraphs) if j != i and len(q) > 1]
            if i == 0 or not others:
                continue
            above = paragraphs[i - 1]
            comparisons = {"line 1 vs last line of the paragraph above": (p[0], above[-1]),
                           "line 1 vs first line of another paragraph": (p[0], rng.choice(others)[0]),
                           "line 1 vs a middle line of another paragraph": (p[0], rng.choice(rng.choice(others)[1:]))}
            if len(above[-1]) >= FULL:
                comparisons["line 1 vs last line above, only full last lines"] = (p[0], above[-1])
            if len(p) > 1 and len(p[0]) >= FULL:
                comparisons["line 2 vs line 1 (same paragraph, full line 1)"] = (p[1], p[0])
            if len(p) > 2:
                comparisons["line 3 vs line 2 (same paragraph)"] = (p[2], p[1])
                comparisons["line 3 vs first line of another paragraph"] = (p[2], rng.choice(others)[0])
                comparisons["line 3 vs a middle line of another paragraph"] = (p[2], rng.choice(rng.choice(others)[1:]))
            for name, (words, other) in comparisons.items():
                hit, n = rate(words, other)
                totals[name][0] += hit
                totals[name][1] += n
    return totals


def main():
    for label, pages in (("Voynich", voynich_pages()), ("German cookery books (CoReMA)", cookery_pages())):
        print(f"{label}: {sum(len(p) for p in pages)} paragraphs on {len(pages)} pages")
        for name, (hit, n) in compare(pages, random.Random(SEED)).items():
            print(f"  {name:48} {hit / max(n, 1):6.1%} of {n}")


if __name__ == "__main__":
    sys.exit(main())
