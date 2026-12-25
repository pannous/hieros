#!/usr/bin/env python3
"""Partner's probes on the signal + filler idea. A word is a copy when a word within the previous WINDOW lines (or earlier in its
own line) is at most one sign away. (a) share of new words by line number inside the paragraph; (b) which words stand just
before and just after runs of 3+ copies, compared with how common they are overall (Milan 1483 had open/close signs for nulls)."""
import sys
from collections import Counter, defaultdict

from seed_words import SIGN, close
from voynich_corpus import tokens

WINDOW, RUN, TOP, MIN_COUNT = 3, 3, 12, 30


def main():
    pages = defaultdict(list)
    for t in tokens():
        if t.locus == "P":
            pages[t.folio].append(t)
    by_line, flags = defaultdict(Counter), []
    for toks in pages.values():
        lines, line_of_paragraph, current = [], 0, None
        for t in toks:
            if (t.folio, t.line) != current:
                current = (t.folio, t.line)
                line_of_paragraph = 1 if t.para_start else line_of_paragraph + 1
                lines.append([])
            window = [s for line in lines[-WINDOW - 1:] for s in line]
            signs = SIGN.findall(t.word)
            copy = any(close(signs, s) for s in window)
            lines[-1].append(signs)
            first_page_lines = len(lines) <= WINDOW
            if not first_page_lines:
                by_line[min(line_of_paragraph, 8)]["copy" if copy else "new"] += 1
            flags.append((t.word, copy, current))
    print(f"(a) share of new words by line of paragraph (window {WINDOW} lines, first {WINDOW} lines of a page left out):")
    print("   " + "  ".join(f"line {k}{'+' if k == 8 else ''}: {c['new'] / (c['new'] + c['copy']):.0%} of {c['new'] + c['copy']}"
                          for k, c in sorted(by_line.items())))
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
