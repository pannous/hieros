#!/usr/bin/env python3
"""Voynich dictionary: every candidate word from homonyms.WORDS plus the most frequent words still without one.
Each row: EVA, glyphs, our reading, count, sections, candidate characters with certainty (no mark = best lead, ~ possible, ? long shot).
usage: PYTHONPATH=. python3 dictionary.py   (writes notes/dictionary.md; add words and certainty in homonyms.py)"""
from collections import Counter, defaultdict

from chinese_varieties import readings

from homonyms import CERTAINTY, LONG_SHOT, NOTE, WORDS, glyphs
from read_aloud import shown
from voynich_corpus import tokens

OUT = NOTE.parent / "dictionary.md"
MOST_FREQUENT = 60  # frequent words listed even without a candidate
SECTIONS_SHOWN = 2
# numeral signs (theories/f57v_dial.md ring 2, theories/f49v_numerals.md column): value, f57v ring sign, f49v column sign, Chinese, remark
NUMERALS = [(1, "o", "o", "一", "alone o = ᴵ = y + i = yī; first letter = 1 as α / aleph; inside words o = U"), (2, "l", "r", "二/兩", "r looks like the medieval 2 ꝛ"), (3, "d", "y", "三", "y = the nasal ending, as in oteey 天 tian : 三 sã / sam"),
            (4, "r", "c", "四", ""), (5, "v", "v", "五", "Roman V"), (6, "x", "k", "六", "column k = the -k of luk"), (7, "k", "s", "七", ""),
            (8, "m", "p", "八", ""), (9, "f/p", "", "九", "f in quarters 1–2, p in 3–4"), (10, "@169", "", "十", "兩五 two fives: ∟ = L + y + v (5)"),
            (11, "t", "", "十一", "one-one"), (12, "r", "", "十二", "the unit 2 alone"), (13, "@170", "", "十三", ""), (14, "@171", "", "十四", "two signs joined?"),
            (15, "y", "", "十五", "column 3, offset 12"), (16, "c", "", "十六", "column 4, offset 12"), (17, "@172", "", "十七", "darker in two of four copies")]
RING_ONLY_GLYPHS = {"@169": "\U000ff469", "@170": "\U000ff46a", "@171": "\U000ff46b"}  # as written in theories/f57v_dial.md; @172 has no font glyph yet
# -l = stopped syllable (-p/-t/-k), -r = open (user 2026-12-23); a candidate whose old/southern reading disagrees is flagged and ranked last
STOPPED_READINGS = ("db:ct", "盛唐.tsv")  # Cantonese, Tang: stopped if either ends in a stop
STOP_FINALS = tuple("ptk")
ENDING_WANTS_STOP = {"l": True, "r": False}
ENDING_MISMATCH = "✗"
UNREAD_QO = "(qo)"  # left out of the reading column (user's edit 2026-12-23)
CANDIDATE_SEPARATOR = " / "
SECTION_NAMES = {"H": "herbal", "P": "pharma", "S": "recipes", "B": "baths", "T": "text", "C": "cosmo", "A": "astro", "Z": "zodiac"}


def is_stopped(character, tables=tuple(readings(t) for t in STOPPED_READINGS)):
    return any(table.get(character, "").endswith(STOP_FINALS) for table in tables)


def ending_fits(word, character):
    wants = ENDING_WANTS_STOP.get(word[-1:])
    return wants is None or is_stopped(character) == wants


def ranked_senses(with_source=True):
    """{word: [(rank, gloss)]}, fitting endings first, then by rank (best lead first)"""
    out = defaultdict(list)
    for character, (words, english, standing) in WORDS.items():
        source = f" ({standing.split(',')[0]})" if with_source else ""
        for w in words:
            fits = ending_fits(w, character)
            out[w].append((not fits, CERTAINTY.get(character, LONG_SHOT), f"{'' if fits else ENDING_MISMATCH}{character} {english.split(';')[0]}{source}"))
    return {w: [(rank, gloss) for _, rank, gloss in sorted(glosses, key=lambda g: g[:2])] for w, glosses in out.items()}


def senses(with_source=True):
    return {w: [gloss for _, gloss in glosses] for w, glosses in ranked_senses(with_source).items()}


def sign(eva):
    return " / ".join(f"{s} {RING_ONLY_GLYPHS.get(s) or (glyphs(s) if not s.startswith('@') else '')}".strip() for s in eva.split("/")) if eva else ""


def numeral_rows():
    rows = ["", "## Numeral signs", "Single signs used as numbers: the f57v alphabet ring (17 per quarter) and the f49v column (Arabic 1–5 written beside it). Same caveat: everything is speculative.", "",
            "| value | f57v ring | f49v column | Chinese | remark |", "|---|---|---|---|---|"]
    return rows + [f"| {n} | {sign(ring)} | {sign(column)} | {chinese} | {remark} |" for n, ring, column, chinese, remark in NUMERALS]


def main():
    counts, sections = Counter(), defaultdict(Counter)
    for t in tokens():
        counts[t.word] += 1
        sections[t.word][t.I] += 1
    meaning = senses(with_source=False)
    words = sorted(set(meaning) | {w for w, _ in counts.most_common(MOST_FREQUENT)}, key=lambda w: -counts[w])
    rows = ["# Voynich dictionary", "KEY 󿐉:N   󿐌󿐏:aspiration,ch,h,x alone => 󿐌󿐣󿐏 tʰ",
            "Written by probes/dictionary.py from homonyms.py WORDS and CERTAINTY; edit there and rerun. Everything here is speculative, so candidates carry no certainty marks; they are ordered best lead first. — = no candidate yet. **✗** = the ending disagrees: -l wants a stopped syllable (-p/-t/-k in Cantonese or Tang), -r an open one; listed last.  ",
            "Reading: capitals are collapsed sounds (K = k/g/ts/tɕ, H = h/ḫ/ch/x/tsʰ, S/Š = s/ʂ/ɕ, E = e/i/ia, N = n or m), rhymes in pinyin.", "",
            "| EVA | glyphs | reading | count | where | candidates |", "|---|---|---|---|---|---|"]
    for w in words:
        where = ", ".join(SECTION_NAMES.get(s, s) for s, _ in sections[w].most_common(SECTIONS_SHOWN))
        rows.append(f"| {w} | {glyphs(w)} | {shown(w).removeprefix(UNREAD_QO)} | {counts[w]} | {where} | {CANDIDATE_SEPARATOR.join(meaning.get(w, [])) or '—'} |")
    OUT.write_text("\n".join(rows + numeral_rows()) + "\n")
    print(f"{len(words)} words, {sum(1 for w in words if meaning.get(w))} with candidates -> {OUT}")


if __name__ == "__main__":
    main()
