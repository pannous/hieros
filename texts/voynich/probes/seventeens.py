"""Every group of 17 (and 18, the split reading of the ring) in the ZL 3b transcription: per page, how many
lines, labels, radial and circular texts, paragraphs, lines per paragraph and words per line there are."""
import sys
from collections import Counter, defaultdict

from voynich_corpus import tokens

TARGETS = (17, 18)
LOCUS_NAMES = {"P": "paragraph lines", "L": "labels", "R": "radial texts", "C": "circular lines"}


def count_groups():
    lines, words_per_line, paragraphs = defaultdict(Counter), {}, defaultdict(list)
    for t in tokens():
        key = (t.folio, t.line)
        if key not in words_per_line:
            words_per_line[key] = [t.locus_type, 0]
            lines[t.folio][t.locus_type[0]] += 1
            if t.para_start or not paragraphs[t.folio]:
                paragraphs[t.folio].append(0)
            if t.locus_type[0] == "P":
                paragraphs[t.folio][-1] += 1
        words_per_line[key][1] += 1
    return lines, words_per_line, paragraphs


def main(targets=TARGETS):
    lines, words_per_line, paragraphs = count_groups()
    for folio, kinds in lines.items():
        for kind, n in kinds.items():
            if n in targets:
                print(f"{folio}: {n} {LOCUS_NAMES.get(kind, kind)}")
        if sum(kinds.values()) in targets:
            print(f"{folio}: {sum(kinds.values())} lines in all")
        if (n := sum(1 for p in paragraphs[folio] if p)) in targets:
            print(f"{folio}: {n} paragraphs")
        for i, p in enumerate(paragraphs[folio], 1):
            if p in targets:
                print(f"{folio}: paragraph {i} has {p} lines")
    for (folio, line), (kind, n) in words_per_line.items():
        if n in targets and kind[0] != "P":
            print(f"{folio}.{line} ({kind}): {n} words")
    long_lines = Counter(n for kind, n in words_per_line.values() if kind[0] == "P")
    print("paragraph lines with 17 / 18 words:", long_lines[17], long_lines[18], "of", sum(long_lines.values()))


if __name__ == "__main__":
    main(tuple(map(int, sys.argv[1:])) or TARGETS)
