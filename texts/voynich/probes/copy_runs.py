#!/usr/bin/env python3
"""Partner's probes on the signal + filler idea. A word is a copy when a word within the previous WINDOW lines (or earlier in its
own line) is at most one sign away. (a) share of new words by line number inside the paragraph; (b) which words stand just
before and just after runs of 3+ copies, compared with how common they are overall (Milan 1483 had open/close signs for nulls)."""
import random
import sys
from collections import Counter, defaultdict
from itertools import groupby, islice

from repeat_pool import SEED, TIMM_LINES_PER_PAGE, pieces, timm_sample
from ring_syllables import LATIN_WORDS
from seed_words import SIGN, close
from voynich_corpus import tokens

WINDOW, RUN, TOP, MIN_COUNT = 3, 3, 12, 30
TIMM_LINE_LENGTH = 55  # text.max_line_length in the header of the sample


def voynich_pages():
    """Per page a list of lines, each (line number inside the paragraph, words)."""
    pages = []
    for _, page in groupby((t for t in tokens() if t.locus == "P"), lambda t: t.folio):
        lines = []
        for _, line in groupby(page, lambda t: t.line):
            line = list(line)
            lines.append((1 if line[0].para_start or not lines else lines[-1][0] + 1, [t.word for t in line]))
        pages.append(lines)
    return pages


def timm_pages():
    """Timm's lines are filled up to TIMM_LINE_LENGTH: a line with room for the next word closes its paragraph."""
    lines, number = [], 1
    for words in timm_sample()[1]:
        if lines and len(" ".join(lines[-1][1] + words[:1])) <= TIMM_LINE_LENGTH:
            number = 1
        lines.append((number, words))
        number += 1
    return pieces(lines, TIMM_LINES_PER_PAGE)


def poured(words, pages):
    """The same pages, lines and paragraphs filled with other words."""
    supply = iter(words)
    return [[(number, list(islice(supply, len(line)))) for number, line in page] for page in pages]


def copy_flags(pages):
    by_line, flags = defaultdict(Counter), []
    for page_number, page in enumerate(pages):
        lines = []
        for line_number, (line_of_paragraph, words) in enumerate(page):
            lines.append([])
            for word in words:
                signs = SIGN.findall(word)
                copy = any(close(signs, s) for line in lines[-WINDOW - 1:] for s in line)
                lines[-1].append(signs)
                if line_number >= WINDOW:
                    by_line[min(line_of_paragraph, 8)]["copy" if copy else "new"] += 1
                flags.append((word, copy, (page_number, line_number)))
    return by_line, flags


def show_shares(name, by_line):
    print(f"   {name}\n   " + "  ".join(f"line {k}{'+' if k == 8 else ''}: {c['new'] / c.total():.0%} of {c.total()}"
                                        for k, c in sorted(by_line.items())))


def main():
    pages = voynich_pages()
    by_line, flags = copy_flags(pages)
    words = [w for w, _, _ in flags]
    print(f"(a) share of new words by line of paragraph (window {WINDOW} lines, first {WINDOW} lines of a page left out):")
    show_shares("Voynich", by_line)
    for name, other in (("Timm's sample", timm_pages()),
                        ("Voynich words stirred everywhere, same layout", poured(random.Random(SEED).sample(words, len(words)), pages)),
                        ("Latin in the Voynich layout", poured([w.lower() for w in LATIN_WORDS], pages))):
        show_shares(name, copy_flags(other)[0])
    overall = Counter(w for w, _, _ in flags)
    before, after, i = Counter(), Counter(), 0
    while i < len(flags):
        j = i
        while j < len(flags) and flags[j][1] and flags[j][2] == flags[i][2]:
            j += 1
        if j - i >= RUN:
            if i > 0 and flags[i - 1][2] == flags[i][2]:
                before[flags[i - 1][0]] += 1
            if j < len(flags) and flags[j][2] == flags[i][2]:
                after[flags[j][0]] += 1
        i = max(j, i + 1)
    total = len(flags)
    for name, counts in (("before", before), ("after", after)):
        n = sum(counts.values())
        lifts = sorted(((c / n) / (overall[w] / total), w, c) for w, c in counts.items() if overall[w] >= MIN_COUNT)
        print(f"\n(b) {n} runs of {RUN}+ copies; words most over-represented just {name} a run (lift, count):")
        print("   " + "  ".join(f"{w} {lift:.1f} ({c})" for lift, w, c in reversed(lifts[-TOP:])))


if __name__ == "__main__":
    sys.exit(main())
