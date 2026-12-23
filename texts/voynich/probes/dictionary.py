#!/usr/bin/env python3
"""Voynich dictionary: every candidate word from homonyms.WORDS plus the most frequent words still without one.
Each row: EVA, glyphs, our reading, count, sections, candidate characters with certainty (no mark = best lead, ~ possible, ? long shot).
usage: PYTHONPATH=. python3 dictionary.py   (writes notes/dictionary.md; add words and certainty in homonyms.py)"""
from collections import Counter, defaultdict

from homonyms import CERTAINTY, NOTE, SPECULATIVE, WORDS, glyphs
from read_aloud import shown
from voynich_corpus import tokens

OUT = NOTE.parent / "dictionary.md"
MOST_FREQUENT = 60  # frequent words listed even without a candidate
SECTIONS_SHOWN = 2
SECTION_NAMES = {"H": "herbal", "P": "pharma", "S": "recipes", "B": "baths", "T": "text", "C": "cosmo", "A": "astro", "Z": "zodiac"}


def senses():
    out = defaultdict(list)
    for character, (words, english, standing) in WORDS.items():
        for w in words:
            out[w].append(f"{CERTAINTY.get(character, SPECULATIVE)}{character} {english.split(';')[0]} ({standing.split(',')[0]})")
    return out


def main():
    counts, sections = Counter(), defaultdict(Counter)
    for t in tokens():
        counts[t.word] += 1
        sections[t.word][t.I] += 1
    meaning = senses()
    words = sorted(set(meaning) | {w for w, _ in counts.most_common(MOST_FREQUENT)}, key=lambda w: -counts[w])
    rows = ["# Voynich dictionary (tentative)",
            "Written by probes/dictionary.py from homonyms.py WORDS and CERTAINTY; edit there and rerun. Everything here is speculative. Marks per gloss: no mark = best lead, **~** possible, **?** long shot. — = no candidate yet.  ",
            "Reading: capitals are collapsed sounds (K = k/g/ts/tɕ, H = h/x/tsʰ, S/Š = s/ʂ/ɕ, E = e/i, nᵈ = n or m), rhymes in pinyin.", "",
            "| EVA | glyphs | reading | count | where | candidates |", "|---|---|---|---|---|---|"]
    for w in words:
        where = ", ".join(SECTION_NAMES.get(s, s) for s, _ in sections[w].most_common(SECTIONS_SHOWN))
        rows.append(f"| {w} | {glyphs(w)} | {shown(w)} | {counts[w]} | {where} | {'<br>'.join(meaning[w]) or '—'} |")
    OUT.write_text("\n".join(rows) + "\n")
    print(f"{len(words)} words, {sum(1 for w in words if meaning[w])} with candidates -> {OUT}")


if __name__ == "__main__":
    main()
