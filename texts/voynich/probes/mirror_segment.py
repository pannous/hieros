#!/usr/bin/env python3
"""Join the in-between pieces into Latin (user's request 2026-12-25): each line read with the mirror key, right to
left, run together, then cut into Vulgate words so that as few letters as possible are left over (dynamic
programming; words of MIN_WORD+ letters seen MIN_COUNT+ times). Prints the share of letters covered beside the same
runs with the word order shuffled (control), sample lines cut into words, and the commonest leftover chunks, which
show where the key fails. Read by eye; the control only tells whether word order matters."""
import random
import sys
from collections import Counter

from mirror_longest import KEY, runs
from mirror_page import as_v
from ring_mapping import latin_words

MIN_WORD, MIN_COUNT, MAX_WORD, SEED, CONTROL_RUNS, SAMPLE_PAGES = 3, 3, 14, 1, 5, ("f1r", "f38v", "f103r")


def cut(run, latin):
    """fewest uncovered letters; returns pieces, Latin words upper case, leftovers lower case"""
    best = [(0, [])] + [None] * len(run)
    for end in range(1, len(run) + 1):
        options = [(best[end - 1][0] + 1, best[end - 1][1] + [run[end - 1]])]
        for start in range(max(0, end - MAX_WORD), end - MIN_WORD + 1):
            if run[start:end] in latin:
                options.append((best[start][0], best[start][1] + [run[start:end].upper()]))
        best[end] = min(options, key=lambda o: (o[0], len(o[1])))
    pieces, merged = best[-1][1], []
    for piece in pieces:
        if merged and piece.islower() and merged[-1].islower():
            merged[-1] += piece
        else:
            merged.append(piece)
    return best[-1][0], merged


def coverage(lines_read, latin):
    total = sum(len("".join(r)) for r in lines_read)
    left = sum(cut("".join(r), latin)[0] for r in lines_read)
    return 100 * (total - left) / total


def main():
    latin = {w.lower() for w, n in latin_words().items() if MIN_WORD <= len(w) <= MAX_WORD and n >= MIN_COUNT}
    all_runs = list(runs())
    lines_read = [r for _, _, r in all_runs]
    print(f"# key: {KEY}; Latin words of {MIN_WORD}+ letters; letters covered by Latin words")
    print(f"real word order: {coverage(lines_read, latin):.1f} %")
    shuffle = random.Random(SEED)
    for i in range(CONTROL_RUNS):
        mixed = [shuffle.sample(r, len(r)) for r in lines_read]
        print(f"word order shuffled, run {i + 1}: {coverage(mixed, latin):.1f} %")
    leftovers = Counter()
    for locus, eva, readings in all_runs:
        left, pieces = cut("".join(readings), latin)
        leftovers.update(p for p in pieces if p.islower())
    print("\n# commonest leftover chunks (where the key gives no Latin)")
    print(as_v(", ".join(f"{p} {n}" for p, n in leftovers.most_common(60))))
    for locus, eva, readings in all_runs:
        if locus.split(".")[0] in SAMPLE_PAGES:
            print(f"\n{locus:9} {eva}\n{'':9} {as_v(' '.join(cut(''.join(readings), latin)[1]))}")


if __name__ == "__main__":
    main()
