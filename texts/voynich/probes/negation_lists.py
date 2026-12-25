#!/usr/bin/env python3
"""Lists of prohibitions have one shape in every language: one short word comes back in front of each item
("non occides, non moechaberis, non furtum facies"; "nit … nit"; "lā … lā"). Where does the Voynich text do that?
1. runs of consecutive lines on one page that open with the same word (anaphora);
2. lines in which one short word comes back three or more times, each time before a different word;
3. the words that most often stand in such places, with what follows them.
For reading by eye: the runs and lines are printed whole, with glyphs."""
import random
from collections import Counter, defaultdict

from eyeball_lists import glyphs
from voynich_corpus import tokens

MIN_RUN = 3  # consecutive lines opening with the same word
MIN_REPEATS = 3  # one word back this often in one line, each time before a different word
MAX_MARKER_LENGTH = 4  # a negation is short
SHOW = 40
SHUFFLES = 200


def page_lines():
    lines = defaultdict(list)
    for t in tokens():
        lines[(t.folio, t.line, t.locus)].append(t.word)
    return lines


def show(words):
    return f"{' '.join(words)}\n        {' '.join(glyphs(w) for w in words)}"


def anaphora(lines):
    by_page = defaultdict(list)
    for (folio, line, _), words in lines.items():
        by_page[folio].append((line, words))
    openers = Counter()
    for folio, rows in by_page.items():
        run = []
        for line, words in rows + [(None, [None])]:
            if run and words[0] == run[-1][1][0]:
                run.append((line, words))
                continue
            if len(run) >= MIN_RUN:
                openers[run[0][1][0]] += 1
                print(f"\n{folio} lines {run[0][0]}-{run[-1][0]}: {len(run)} lines open with {run[0][1][0]} {glyphs(run[0][1][0])}")
                for number, row in run:
                    print(f"  {number:>4}  {show(row)}")
            run = [(line, words)]
    return openers


def repeated_markers(lines):
    markers = Counter()
    shown = 0
    for (folio, line, locus), words in lines.items():
        for marker, count in Counter(words).items():
            if len(marker) > MAX_MARKER_LENGTH or count < MIN_REPEATS:
                continue
            followers = {words[i + 1] for i, w in enumerate(words[:-1]) if w == marker}
            if len(followers) >= MIN_REPEATS:
                markers[marker] += 1
                if shown < SHOW:
                    shown += 1
                    print(f"\n{folio}.{line} ({locus}): {marker} {glyphs(marker)} ×{count}, before {' '.join(sorted(followers))}")
                    print(f"        {show(words)}")
    return markers


def same_opener_pairs(openers_by_page):
    return sum(a == b for row in openers_by_page.values() for a, b in zip(row, row[1:]))


def opener_repeats(lines):
    """neighbouring lines with the same first word, against the same lines shuffled within their page"""
    by_page = defaultdict(list)
    for (folio, _, _), words in lines.items():
        by_page[folio].append(words[0])
    rng = random.Random(1)
    shuffled = [same_opener_pairs({f: rng.sample(r, len(r)) for f, r in by_page.items()}) for _ in range(SHUFFLES)]
    print(f"  neighbouring lines with the same first word: {same_opener_pairs(by_page)}, "
          f"lines shuffled within the page: {sum(shuffled) / SHUFFLES:.1f}")


def main():
    lines = page_lines()
    print("## 1. Runs of lines opening with the same word")
    openers = anaphora(lines)
    print(f"\n## 2. One short word back {MIN_REPEATS}+ times in a line, each time before a different word (first {SHOW})")
    markers = repeated_markers(lines)
    print("\n## 3. Words in these places")
    opener_repeats(lines)
    print("  run openers:", " ".join(f"{w} {glyphs(w)} {n}" for w, n in openers.most_common(15)))
    print("  repeated markers:", " ".join(f"{w} {glyphs(w)} {n}" for w, n in markers.most_common(15)))


if __name__ == "__main__":
    main()
