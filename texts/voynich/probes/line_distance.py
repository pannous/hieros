#!/usr/bin/env python3
"""How far does the likeness of lines reach down a page? Every pair of lines of one page, by the number of lines between them:
share of word pairs that are equal or near twins, for lines of the same paragraph and of different paragraphs at the same distance.
Second table: the same, divided by the page's own average, so that pages with many alike words do not colour a distance.
Copying from the lines just written fades with distance; a key, topic or table for the unit stays level. First lines of paragraphs are left out.
Error: spread over pages drawn again at random. Timm's generator has pages but no paragraphs.
Real texts: German cookery books (CoReMA) with the lines and pages of the manuscripts; Macer's Latin herbal, verses of one plant = one page."""
import random
import re
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict
from itertools import combinations

from litany_twins import EDIT_LINK, LITANIES, PLANT_HEADING
from recipe_repetition import RECIPES, TEI, near_twins, plain_words, text_of
from repeat_pool import SEED, TIMM_LINES_PER_PAGE, pieces, timm_sample
from voynich_corpus import tokens

BANDS, REDRAWS, MIN_LINES, LINE, PAGE = ((1, 1), (2, 2), (3, 4), (5, 7), (8, 12), (13, 20), (21, 40)), 200, 200, "\n", "\f"  # a cookery book needs MIN_LINES lines to count
SECTIONS = {"Voynich, all": "", "herbal A": "HA", "herbal B": "HB", "baths": "BB", "stars": "SB"}


def voynich_pages():
    """page: section and language, lines as (line number on the page, paragraph, words)"""
    pages, paragraph, lines = defaultdict(list), 0, {}
    for t in tokens():
        if t.locus != "P":
            continue
        paragraph += t.para_start and t.line_pos in ("first", "only")
        lines.setdefault((t.I + t.L, t.folio, t.line, paragraph, t.para_start), []).append(t.word)
    for (kind, folio, line, paragraph, opening), words in lines.items():
        if not opening:
            pages[kind, folio].append((line, paragraph, words))
    return pages


def cookery_pages():
    pages = []
    for path in sorted(RECIPES.glob("*.xml")):
        body = ET.parse(path).getroot().find(f".//{TEI}body")
        if body is None or len(list(body.iter(TEI + "lb"))) < MIN_LINES:
            continue
        for tag, mark in (("lb", LINE), ("pb", PAGE), ("cb", PAGE)):
            for node in body.iter(TEI + tag):
                node.tail = mark + (node.tail or "").lstrip()
        pages += [[plain_words(line) for line in page.split(LINE)] for page in text_of(body).split(PAGE)]
    return pages


def macer_pages():
    plants = PLANT_HEADING.split((LITANIES / "macer.txt").read_text())[1:]
    pages = [[re.findall(r"[a-zë]+", line.lower()) for line in plant.splitlines() if line.strip()] for plant in plants]
    return [page[1:] for page in pages if EDIT_LINK in page[0]]


def one_block(pages):
    """pages without known paragraphs"""
    return [counts([(i, 0, words) for i, words in enumerate(filter(None, page))]) for page in pages if any(page)]


def counts(lines):
    """(band, same paragraph): [alike, pairs]"""
    table = defaultdict(lambda: [0, 0])
    for (n, par, a), (m, other, b) in combinations(lines, 2):
        band = next((i for i, (low, high) in enumerate(BANDS) if low <= m - n <= high), None)
        if band is not None:
            cell = table[band, par == other]
            cell[0] += sum(x == y or near_twins(x, y) for x in a for y in b)
            cell[1] += len(a) * len(b)
    return table


def against_own_page(table):
    """pairs replaced by the number of alike pairs expected from the page's average"""
    alike, pairs = (sum(cell[i] for cell in table.values()) for i in (0, 1))
    return {key: [a, 100 * n * alike / pairs] for key, (a, n) in table.items()} if alike else {}


def rate(tables, key):
    alike, pairs = (sum(t[key][i] for t in tables if key in t) for i in (0, 1))
    return 100 * alike / pairs if pairs else None


def row(tables, same, rng):
    cells = []
    for band in range(len(BANDS)):
        value = rate(tables, (band, same))
        drawn = [v for _ in range(REDRAWS) if (v := rate(rng.choices(tables, k=len(tables)), (band, same))) is not None]
        mean = sum(drawn) / len(drawn) if drawn else 0
        error = (sum((v - mean) ** 2 for v in drawn) / len(drawn)) ** .5 if drawn else 0
        cells.append(f"{value:6.2f} ±{error:4.2f}" if value is not None else f"{'-':>12}")
    return "".join(cells)


def main():
    rng, pages = random.Random(SEED), voynich_pages()
    voynich = [(kind, counts(lines)) for (kind, _), lines in pages.items()]
    whole = {"Timm": one_block(pieces(timm_sample()[1], TIMM_LINES_PER_PAGE)), "Cookery": one_block(cookery_pages()), "Macer": one_block(macer_pages())}
    for title, change in (("equal or near-twin word pairs, %, by distance in lines", dict), ("\nthe same against the page's own average = 1", against_own_page)):
        print(title + "\n" + " " * 28 + "".join(f"{f'{a}-{b}' if a != b else a:>12}" for a, b in BANDS))
        for name, kind in SECTIONS.items():
            tables = [change(table) for page_kind, table in voynich if page_kind.startswith(kind)]
            for label, same in (("same paragraph", True), ("different", False)):
                print(f"{name:13}{label:15}" + row(tables, same, rng))
        for name, tables in whole.items():
            print(f"{name:13}{'same page':15}" + row([change(table) for table in tables], True, rng))


if __name__ == "__main__":
    sys.exit(main())
