#!/usr/bin/env python3
"""Collection of all paragraph openers with a tall sign (user's choice 2026-12-30, "Paragraph openers"); nothing is tested here.
For each opener: the word without its tall sign, how often that rest stands as a word of its own, and the three words after it.
Asked: is p- the word 凡 "every" or 本 "this, root" written in front, or a mere mark before a common word?
Writes notes/paragraph_openers_list.md.
usage: PYTHONPATH=. python3 paragraph_openers.py"""
import re
from collections import Counter, defaultdict

from entropy_languages import DATA
from homonyms import glyphs
from sky_phrases import SECTIONS
from voynich_corpus import tokens

NOTE = DATA.parent.parent / "notes" / "paragraph_openers_list.md"
TALL = "ptkf"
CONTEXT, LISTED, COMMON = 3, 20, 5  # a rest seen this often away from paragraph starts counts as a common word


def openers():
    """(tokens of the first line, words with unreadable signs left out) of every paragraph"""
    lines = defaultdict(list)
    for t in tokens():
        if t.locus == "P" and t.para_start and re.fullmatch("[a-z]+", t.word):
            lines[t.folio, t.line].append(t)
    return list(lines.values())


def show(word, count=None):
    return f"{word} {glyphs(word)}" + (f" {count}" if count is not None else "")


def cell(counter, least=1):
    return ", ".join(show(w, n) for w, n in counter.most_common(LISTED) if n >= least) or "–"


def main():
    paragraphs = openers()
    first = {id(line[0]) for line in paragraphs}
    elsewhere = Counter(t.word for t in tokens() if id(t) not in first)
    out = ["# Paragraph openers with a tall sign", "Written by probes/paragraph_openers.py; do not edit here. Rest = the word without its first sign; the number is how often that rest stands as a word of its own.  ", ""]
    summary = ["## Overview", "| First sign | Paragraphs | Rest is a common word | Rest is rare | Rest is not a word | Commonest rests | Second words used more than once |", "|---|---|---|---|---|---|---|"]
    lists = []
    for tall in TALL:
        rows = [line for line in paragraphs if line[0].word.startswith(tall)]
        kinds = Counter("common" if elsewhere[line[0].word[1:]] >= COMMON else "rare" if elsewhere[line[0].word[1:]] else "none" for line in rows)
        rests, seconds = Counter(line[0].word[1:] for line in rows if len(line[0].word) > 1), Counter(line[1].word for line in rows if len(line) > 1)
        summary.append(f"| {show(tall)} | {len(rows)} | {' | '.join(f'{kinds[k]} ({kinds[k] / len(rows):.0%})' for k in ('common', 'rare', 'none'))} | {cell(rests, 3)} | {cell(seconds, 2)} |")
        lists += [f"## {show(tall)}", "| Place | Opener | Rest (uses) | After |", "|---|---|---|---|"]
        for line in sorted(rows, key=lambda line: (-elsewhere[line[0].word[1:]], line[0].word)):
            t = line[0]
            rest = show(t.word[1:], elsewhere[t.word[1:]]) if len(t.word) > 1 else "nothing"
            lists.append(f"| {t.folio}.{t.line} {SECTIONS[t.I]} | {show(t.word)} | {rest} | {' '.join(show(x.word) for x in line[1:1 + CONTEXT])} |")
        lists.append("")
    NOTE.write_text("\n".join([*out, *summary, "", *lists]))


if __name__ == "__main__":
    main()
