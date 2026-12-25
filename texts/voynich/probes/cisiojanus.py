#!/usr/bin/env python3
"""Cisiojanus (calendar verse, one syllable per day, saints' names cut short; Grotefend's common Latin text in
data/cisiojanus/latin_grotefend.txt) against the Voynich (user's choice, 2026-12-25):
1. h2 on samples of the Cisiojanus' own length: Voynich, Latin prose, spelled-out Italian numbers.
2. each zodiac page's figure labels (ZL order, the month written on the page by a later hand) beside that month's
   syllables, day by day, for the eye. The syllable split is a rough Latin rule (one vowel group per syllable,
   one consonant goes to the next syllable); its count is printed next to the days of the month."""
import random
import re
from collections import defaultdict
from pathlib import Path

from entropy_languages import entropies, latin, voynich
from spelled_numbers import spell_big
from voynich_corpus import tokens
from eyeball_lists import glyphs

TEXT = Path(__file__).resolve().parent / "data" / "cisiojanus" / "latin_grotefend.txt"
SEED, SAMPLES, NUMBERS = 1, 30, 3000
DAYS = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
# month written on each zodiac page (Aries and Taurus have two pages of 15 figures each)
PAGES = {"f70v2": 3, "f70v1": 4, "f71r": 4, "f71v": 5, "f72r1": 5, "f72r2": 6, "f72r3": 7, "f72v3": 8, "f72v2": 9,
         "f72v1": 10, "f73r": 11, "f73v": 12}
NUCLEUS = re.compile(r"ae|au|oe|[aeiouy]", re.I)  # diphthongs ae au oe are one syllable, other vowel pairs two
GLIDE_U = re.compile(r"(?<=[qg])u(?=[aeiou])", re.I)  # qu, gu before a vowel: u is not a syllable


def syllables(line):
    out = []
    for word in GLIDE_U.sub("w", line).split():
        nuclei = [m.span() for m in NUCLEUS.finditer(word)]
        cuts = [0]
        for (_, end), (start, _) in zip(nuclei, nuclei[1:]):
            gap = start - end  # consonants between two vowels: one goes to the next syllable, of two the second
            cuts.append(end + max(gap - 1, 0) if gap < 2 else end + gap - 1)
        out += [word[a:b].replace("w", "u") for a, b in zip(cuts, cuts[1:] + [len(word)])]
    return out


def entropy_row(months):
    chars = list(" ".join(" ".join(months).lower().split()))
    rng = random.Random(SEED)
    numbers = list(" ".join(spell_big("Italian", n) for n in
                            rng.choices(range(1, 10000), [1 / n for n in range(1, 10000)], k=NUMBERS)))

    def sampled(text):
        starts = [rng.randrange(len(text) - len(chars)) for _ in range(SAMPLES)]
        return sum(entropies(text[s:s + len(chars)])[1] for s in starts) / SAMPLES

    print(f"# 1. h2 on {len(chars)}-character samples: Cisiojanus {entropies(chars)[1]:.2f}, Voynich "
          f"{sampled(voynich()):.2f}, Latin prose {sampled(latin()):.2f}, Italian numbers {sampled(numbers):.2f}")


def labels_by_page():
    """one entry per figure label (a label of several words joined with spaces)"""
    lines = defaultdict(list)
    for t in tokens():
        if t.locus_type == "Lz" and t.folio in PAGES:
            lines[(t.folio, t.line)].append(t.word)
    pages = defaultdict(list)
    for (folio, _), words in lines.items():
        pages[folio].append(" ".join(words))
    return pages


def main():
    months = TEXT.read_text().splitlines()
    entropy_row(months)
    print("\n# 2. zodiac figure labels beside the month's Cisiojanus syllables (day = label position in ZL order)")
    start = defaultdict(int)  # Aries and Taurus continue on their second page
    for folio, labels in labels_by_page().items():
        month = PAGES[folio]
        days = syllables(months[month - 1])
        print(f"\n## {folio}, month {month} ({DAYS[month - 1]} days, {len(days)} syllables split)")
        for i, label in enumerate(labels):
            day = start[month] + i
            print(f"  {day + 1:2} {days[day] if day < len(days) else '-':8} {label:18} "
                  f"{' '.join(glyphs(w) for w in label.split())}")
        start[month] += len(labels)


if __name__ == "__main__":
    main()
