#!/usr/bin/env python3
"""Partner's probe (Lull's columns: a small pool of beginnings and endings freely combined): count 'squares', two beginnings x
two endings with all four words in the same line or two neighbouring lines (e.g. okaiin okedy chaiin chedy). Real order against
words stirred inside the page and inside the paragraph; Voynich and Timm's copy-and-alter sample."""
import itertools
import random
import re
import sys

from copy_runs import timm_pages, voynich_pages

SEED, STIRS, SPAN = 1, 3, 2
END = re.compile(r"(.*?)(aiin|ain|aiir|air|eey|ey|dy|y|l|r|n|s|m|o|d)$")


def split(word):
    m = END.match(word)
    return (m[1], m[2]) if m and m[1] else None


def squares(window):
    parts = {split(w) for w in window} - {None}
    begins = {}
    for b, e in parts:
        begins.setdefault(b, set()).add(e)
    found = 0
    for b1, b2 in itertools.combinations(begins, 2):
        common = len(begins[b1] & begins[b2])
        found += common * (common - 1) // 2
    return found


def count(pages):
    total = 0
    for page in pages:
        lines = [words for _, words in page]
        for i in range(len(lines) - SPAN + 1):
            total += squares([w for line in lines[i:i + SPAN] for w in line])
    return total


def stir(pages, rng, by_paragraph):
    out = []
    for page in pages:
        groups, current = [], []
        for number, words in page:
            if by_paragraph and number == 1 and current:
                groups.append(current)
                current = []
            current.append((number, words))
        groups.append(current)
        new_page = []
        for group in groups:
            pool = [w for _, words in group for w in words]
            rng.shuffle(pool)
            it = iter(pool)
            new_page += [(number, [next(it) for _ in words]) for number, words in group]
        out.append(new_page)
    return out


def main():
    rng = random.Random(SEED)
    print(f"squares (2 beginnings x 2 endings, all four words within {SPAN} neighbouring lines)")
    for name, pages in (("Voynich", voynich_pages()), ("Timm's sample", timm_pages())):
        real = count(pages)
        page = sum(count(stir(pages, rng, False)) for _ in range(STIRS)) / STIRS
        paragraph = sum(count(stir(pages, rng, True)) for _ in range(STIRS)) / STIRS
        words = sum(len(w) for p in pages for _, w in p)
        print(f"  {name:14} {words:6} words: real {real:5}  stirred in paragraph {paragraph:7.0f}  stirred in page {page:7.0f}"
              f"   real/page {real / page:.2f}")


if __name__ == "__main__":
    sys.exit(main())
