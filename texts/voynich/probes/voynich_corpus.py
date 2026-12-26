#!/usr/bin/env python3
"""IVTFF EVA transcription (voynich.zl3b.txt, Zandbergen ZL 3b, with paragraph markup <%> … <$>) as records with page metadata, plus a claim checker.

Every word token carries: folio, line, locus (P paragraph text, L label, C circular, R radial),
paragraph position (first line / last line), word position in line, and the page variables
I (illustration: H herbal, A astro, Z zodiac, B bio, C cosmo, P pharma, S stars, T text),
L (Currier language), H (hand), Q (quire), B (bifolio in quire), P (page position in quire).

usage: voynich_corpus.py REGEX [--by FIELD] [--where FIELD=VALUE ...] [--glyphs]
  REGEX is matched against whole EVA words (re.fullmatch), or against glyph sequences with --glyphs (re.search).
  e.g.  voynich_corpus.py daiin --by L          voynich_corpus.py 'q.*' --by line_pos
        voynich_corpus.py '.*m' --where locus=P --by line_pos"""
import argparse
import re
from collections import Counter
from dataclasses import dataclass, replace
from pathlib import Path

CORPUS = Path(__file__).resolve().parent.parent / "voynich.zl3b.txt"
PARAGRAPH_START, PARAGRAPH_END = "<%>", "<$>"
PAGE_HEADER = re.compile(r"^<(f\w+)>\s+<!(.*)>")
PAGE_VARIABLE = re.compile(r"\$(\w)=(\w+)")
LINE = re.compile(r"^<(f\w+)\.(\d+),(.)(\w)(\w*)>\s*(.*)$")
DRAWING_GAP = re.compile(r"<[-~]>")  # a drawing or column gap interrupts the line: the words beside it are separate
GAP_MARK = "|"  # stands for a drawing gap between the words of a line until tokens() turns it into Token.after_gap
INLINE_COMMENT = re.compile(r"<[^>]*>")
ALTERNATIVE = re.compile(r"\[([^:\]]*):[^\]]*\]")  # keep the first reading of [a:b]
WORD_SPLIT = re.compile(r"[.,\s]+")
GLYPH = re.compile(r"@\d+;|.")
# qo-, o-, y- are chosen by the ending of the word before and leave the word after unchanged: forms of one word (notes/statistics.md → The prefix follows
# the ending before it). Only before a consonant sign, with at least one more sign after it: ol, or, oaiin stay whole
PREFIX = re.compile(r"^(qo|o|y)(?=[ktpfcsdlr].)")


@dataclass
class Token:
    word: str
    folio: str
    line: int
    locus: str  # P L C R …
    para_start: bool  # line opens a paragraph (<%>)
    para_end: bool  # line closes a paragraph (<$>)
    line_pos: str  # first / mid / last / only
    I: str
    L: str
    H: str
    Q: str
    B: str  # bifolio number within the quire
    P: str  # page position within the quire (A = first page)
    locus_type: str = ""  # ZL locus code after the letter: Lz zodiac nymph, Ls star, Lp plant, Lf plant part, Lc jar,
    # Ln nymph, Lt tube, La astronomical, L0 other label, Lx outside; Cc circular; Ri/Ro radial inner/outer
    prefix: str = ""  # filled by stem_tokens only
    after_gap: bool = False  # a drawing or column gap stands between this word and the one before it


def split_prefix(word):
    """(prefix or "", stem): qokaiin, okaiin, ykaiin, kaiin all have the stem kaiin"""
    prefix = m.group() if (m := PREFIX.match(word)) else ""
    return prefix, word[len(prefix):]


def stem(word):
    return split_prefix(word)[1]


def clean(text):
    text = DRAWING_GAP.sub(f".{GAP_MARK}.", text)
    text = INLINE_COMMENT.sub("", text)
    text = ALTERNATIVE.sub(lambda m: m.group(1), text)
    return re.sub(r"[{}!*?']", "", text)


def tokens():
    page = {}
    for raw in CORPUS.read_text().splitlines():
        if header := PAGE_HEADER.match(raw):
            page = dict(PAGE_VARIABLE.findall(header.group(2)))
            continue
        if not (line := LINE.match(raw)):
            continue
        folio, number, marker, locus, locus_type, text = line.groups()
        pieces = [w for w in WORD_SPLIT.split(clean(text)) if w]
        words = [w for w in pieces if w != GAP_MARK]
        gaps = [i > 0 and pieces[i - 1] == GAP_MARK for i, w in enumerate(pieces) if w != GAP_MARK]
        for i, word in enumerate(words):
            position = ("only" if len(words) == 1 else "first" if i == 0
                        else "last" if i == len(words) - 1 else "mid")
            yield Token(word, folio, int(number), locus, PARAGRAPH_START in text, PARAGRAPH_END in text, position,
                        page.get("I", "?"), page.get("L", "?"), page.get("H", "?"), page.get("Q", "?"),
                        page.get("B", "?"), page.get("P", "?"), locus + locus_type, after_gap=gaps[i])


def stem_tokens():
    """tokens() with the forms of one word merged: word is the stem, prefix what stood before it. For everything that counts or compares words"""
    for t in tokens():
        prefix, rest = split_prefix(t.word)
        yield replace(t, word=rest, prefix=prefix)


def glyphs(word):
    return GLYPH.findall(word)


def check(pattern, by=None, where=(), as_glyphs=False):
    regex = re.compile(pattern)
    filters = [f.split("=", 1) for f in where]
    selected = [t for t in tokens() if all(str(getattr(t, k)) == v for k, v in filters)]
    matches = [t for t in selected if (regex.search(t.word) if as_glyphs else regex.fullmatch(t.word))]
    print(f"/{pattern}/ {' '.join(where)}: {len(matches)} of {len(selected)} tokens, "
          f"{len({t.word for t in matches})} types")
    if by:
        total, hit = Counter(getattr(t, by) for t in selected), Counter(getattr(t, by) for t in matches)
        for key, n in hit.most_common():
            print(f"  {by}={key:8} {n:6}  ({100 * n / total[key]:.2f}% of {total[key]})")
    print("  top:", Counter(t.word for t in matches).most_common(12))
    return matches


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("pattern")
    cli.add_argument("--by")
    cli.add_argument("--where", nargs="*", default=[])
    cli.add_argument("--glyphs", action="store_true")
    args = cli.parse_args()
    check(args.pattern, args.by, args.where, args.glyphs)
