#!/usr/bin/env python3
"""Gallows open a word after -y in Currier A, after -l in Currier B (link_cells). Does the swap follow the hand or the section?
observed/expected of -y|gallows and -l|gallows, 90 % range from pages drawn with return; once for all spaces and once
without the doubtful ones (comma in the transcription). Beside it the same signs joined in one word (lk, lt; yk, yt),
for l|k may be a word with lk that got a space. Stricter views: without first lines of paragraphs (rich in gallows),
and only after words of 3+ signs (no lone y, ol, al)."""
import random
import sys
from collections import defaultdict

from repeat_pool import SEED
from seed_words import SIGN
from voynich_corpus import CORPUS, GAP_MARK, LINE, clean, tokens

GALLOWS = "ktpf"
ENDINGS = "yl"
LONG = 3
MIN_PAIRS = 400
DRAWS = 1000
RANGE = (0.05, 0.95)


def doubtful_words():
    """(folio, line, place) of words with a doubtful space before them"""
    found = set()
    for raw in CORPUS.read_text().splitlines():
        if not (line := LINE.match(raw)):
            continue
        folio, number, *_, text = line.groups()
        place = 0
        for certain in clean(text).replace(GAP_MARK, ".").split("."):
            for i, word in enumerate(w for w in certain.replace(" ", ",").split(",") if w):
                if i:
                    found.add((folio, int(number), place))
                place += 1
    return found


def pairs_by_page(wanted):
    """group -> page -> [(last sign, first sign)]"""
    lines, groups = defaultdict(list), defaultdict(lambda: defaultdict(list))
    for t in tokens():
        lines[t.folio, t.line].append(t)
    for (folio, number), words in lines.items():
        if words[0].locus != "P":
            continue
        for i, (a, b) in enumerate(zip(words, words[1:]), 1):
            if not b.after_gap and wanted((folio, number, i), a):
                groups[f"hand {a.H}, {a.L}, {a.I}"][folio].append((SIGN.findall(a.word)[-1], SIGN.findall(b.word)[0]))
    return groups


def lift(pairs, ending):
    after = [b in GALLOWS for a, b in pairs if a == ending]
    overall = sum(b in GALLOWS for _, b in pairs) / len(pairs)
    return sum(after) / len(after) / overall if after and overall else 0.0


def spread(pages, ending, rng):
    pages = list(pages.values())
    values = sorted(lift([p for page in rng.choices(pages, k=len(pages)) for p in page], ending) for _ in range(DRAWS))
    return [values[int(q * DRAWS)] for q in RANGE]


def main():
    rng = random.Random(SEED)
    doubtful = doubtful_words()
    views = {"all spaces": lambda place, before: True,
             "certain spaces": lambda place, before: place not in doubtful,
             "no first lines": lambda place, before: not before.para_start,
             "after 3+ signs": lambda place, before: len(SIGN.findall(before.word)) >= LONG}
    words = defaultdict(list)
    for t in tokens():
        if t.locus == "P":
            words[f"hand {t.H}, {t.L}, {t.I}"].append(t.word)
    for title, wanted in views.items():
        print(f"{title:18}{'pages':>6}{'pairs':>7}{'gallows first':>15}" + "".join(f"{'-' + e + '|gallows':>22}{'n':>5}" for e in ENDINGS)
              + "".join(f"{'joined ' + e + 'k,' + e + 't':>15}" for e in ENDINGS))
        for name, pages in sorted(pairs_by_page(wanted).items()):
            pairs = [p for page in pages.values() for p in page]
            if len(pairs) < MIN_PAIRS:
                continue
            cells = f"{name:18}{len(pages):6}{len(pairs):7}{sum(b in GALLOWS for _, b in pairs) / len(pairs):15.1%}"
            for ending in ENDINGS:
                low, high = spread(pages, ending, rng)
                cells += f"{lift(pairs, ending):9.2f} ({low:4.2f}-{high:4.2f}){sum(a == ending and b in GALLOWS for a, b in pairs):5}"
            for ending in ENDINGS:
                joined = sum(ending + g in w for w in words[name] for g in "kt")
                cells += f"{joined / len(words[name]):15.1%}"
            print(cells)
        print()


if __name__ == "__main__":
    sys.exit(main())
