#!/usr/bin/env python3
"""Does the joint rule change from page to page? (night shift, 2026-12-28; left open in weakened_ideas.md, "The first sign of a word is only
a joint": a joint chosen by a habit or key that changes from page to page inside one hand.)
If each page has its own setting (a ring turned anew, a page key), the table "ending -> first sign of the next word" differs between pages.
In a language it stays the same and only its use changes.
Measure: bits that the ending tells about the next first sign inside each page, weighted by the page's joints, against the same joints
(each joint kept whole) dealt among the pages of the hand, page sizes kept. Dealing keeps the rule and spreads the page habits, so a page
habit alone cannot make an excess (it lowers the real value, if anything).
Checks: Latin cut into pages of PAGE_WORDS words in lines of LINE words, first letter shifted by the last plain letter before (word_edges.py,
"only over the space"); once with one key for the book, once with a key added that is new on every page.
usage: PYTHONPATH=. python3 page_joint.py > page_joint.out"""
import random
from collections import defaultdict

from far_phrases import hands
from free_spellings import one_sign
from own_or_next import LANGUAGES
from place_tables import bits
from word_edges import cut, enciphered

SEED, DEALS, PAGE_WORDS, LINE = 1, 50, 300, 10


def joints(pages):
    """page -> list of (ending, next first sign)"""
    return {page: [(a[-1], b[0]) for line in lines for a, b in zip(line, line[1:])] for page, lines in pages.items()}


def within(by_page):
    total = sum(len(j) for j in by_page.values())
    return sum(len(j) / total * bits(j) for j in by_page.values() if j)


def report(name, pages, rng):
    by_page = joints(pages)
    real = within(by_page)
    sizes = {p: len(j) for p, j in by_page.items()}
    pool = [j for js in by_page.values() for j in js]
    dealt = []
    for _ in range(DEALS):
        rng.shuffle(pool)
        out, i = {}, 0
        for page, size in sizes.items():
            out[page], i = pool[i:i + size], i + size
        dealt.append(within(out))
    mean = sum(dealt) / DEALS
    spread = (sum((d - mean) ** 2 for d in dealt) / (DEALS - 1)) ** 0.5
    higher = sum(d >= real for d in dealt)
    print(f"{name:52} {len(pages):4} pages {len(pool):6} joints  inside the page {1000 * real:6.1f} millibits, dealt {1000 * mean:6.1f} ± {1000 * spread:4.1f}"
          f"  ({higher}/{DEALS} dealt as high)")


def keyed_pages(lines, rng, per_page):
    letters = sorted({x for line in lines for w in line for x in w})
    pages = {}
    for start in range(0, len(lines), PAGE_WORDS // LINE):
        page = lines[start:start + PAGE_WORDS // LINE]
        if per_page:
            turn = rng.randrange(1, len(letters))
            page = [[letters[(letters.index(w[0]) + turn) % len(letters)] + w[1:] for w in line] for line in page]
        pages[start] = enciphered(page, "only over the space")
    return pages


def main():
    rng = random.Random(SEED)
    for hand, lines in hands().items():
        pages = defaultdict(list)
        for (folio, _), line in lines.items():
            pages[folio].append([one_sign(w) for w in line if one_sign(w)])
        report(f"Currier {hand}", pages, rng)
    latin = cut(LANGUAGES["Latin"])
    report("Latin, joint shift, one key", keyed_pages(latin, rng, False), rng)
    report("Latin, joint shift, a new key on every page", keyed_pages(latin, rng, True), rng)
    report("Latin as written", {s: latin[s:s + PAGE_WORDS // LINE] for s in range(0, len(latin), PAGE_WORDS // LINE)}, rng)


if __name__ == "__main__":
    main()
