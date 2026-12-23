#!/usr/bin/env python3
"""p 󿐡 and f 󿐠 crowd into the first line of paragraphs (user 2026-12-23: a gap in our b/p/f mapping, "some unexplained religion").
Three outcome measures:
1. rates per 1000 words of every gallows on paragraph-first lines and elsewhere: do p/f replace t/k there (sum constant) or come on top?
2. first-line words with p/f: what is left when p/f is dropped or swapped for t/k, and is that a common running-text word?
   Control: the same for t/k words on first lines.
3. what follows p/f, on first lines and elsewhere
usage: PYTHONPATH=. python3 first_line_gallows.py   (writes first_line_gallows.out)"""
import re
from collections import Counter
from pathlib import Path

from homonyms import glyphs
from voynich_corpus import tokens

GALLOWS = ["p", "f", "t", "k", "cph", "cfh", "cth", "ckh"]
SWAPS = {"p": ["", "t", "k", "ch"], "f": ["", "k", "t", "ch"], "t": ["", "k", "p"], "k": ["", "t", "f"]}
KNOWN = 5  # a remainder counts as a word when running text has it at least this often
SHOWN = 12
OUT = Path(__file__).with_suffix(".out")


def gallows_count(word, sign):
    plain = word if sign.startswith("c") else re.sub("c[ptkf]h", "", word)
    return plain.count(sign)


def rates(words):
    return {g: 1000 * sum(gallows_count(w, g) for w in words) / len(words) for g in GALLOWS}


def remainders(first, running, sign):
    """for each swap: share of first-line words with `sign` whose swapped form is a known running-text word, and examples"""
    with_sign = Counter(w for w in first if gallows_count(w, sign))
    total = with_sign.total()
    rows = []
    for swap in SWAPS[sign]:
        found = Counter()
        for word, n in with_sign.items():
            plain = re.sub(f"(?<!c){sign}(?!h)", swap, word, count=1)
            if running[plain] >= KNOWN:
                found[(word, plain)] += n
        examples = ", ".join(f"{w}→{p or '∅'} {glyphs(p)} ({running[p]}×)" for (w, p), _ in found.most_common(4))
        rows.append(f"  {sign}→{swap or '∅':3} {found.total() / total:5.0%} of {total}  e.g. {examples}")
    return rows


def followers(words, sign):
    after = Counter()
    for w in words:
        for m in re.finditer(f"(?<!c){sign}(?!h)(ch|sh|[a-z]|$)", w):
            after[m.group(1) or "word end"] += 1
    total = after.total()
    return ", ".join(f"{f} {n / total:.0%}" for f, n in after.most_common(6))


def main():
    text = [t for t in tokens() if t.locus.startswith("P") and re.fullmatch("[a-z]+", t.word)]
    first = [t.word for t in text if t.para_start]
    opening = [t.word for t in text if t.para_start and t.line_pos in ("first", "only")]
    rest = [t.word for t in text if not t.para_start]
    running = Counter(rest)
    lines = [__doc__.split("\n")[0], "", f"paragraph text only: {len(first)} words on first lines ({len(opening)} paragraph openers), {len(rest)} elsewhere", "",
             "1. gallows per 1000 words"]
    by = {"first lines": rates(first), "openers": rates(opening), "elsewhere": rates(rest)}
    lines.append(f"  {'':12}" + "".join(f"{g:>7}" for g in GALLOWS) + "   t+k+p+f")
    for name, r in by.items():
        lines.append(f"  {name:12}" + "".join(f"{r[g]:7.1f}" for g in GALLOWS) + f"   {sum(r[g] for g in 'tkpf'):7.1f}")
    lines += ["", f"2. first-line words with the sign: swapped form is a running-text word (≥{KNOWN}×)"]
    for sign in SWAPS:
        lines += remainders(first, running, sign)
    lines += ["", "3. what follows the sign"]
    for sign in "pftk":
        lines.append(f"  {sign} first lines: {followers(first, sign)}")
        lines.append(f"  {sign} elsewhere:   {followers(rest, sign)}")
    OUT.write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
