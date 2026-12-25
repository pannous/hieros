"""Are f and p two forms of one letter, as the f57v ring (place 9: f in two copies, p in two) suggests?
Swap one gallows for another in every word type and count how often the swapped form is also a word.
k and t serve as controls; the rate is shown raw and divided by how many word types hold the target sign."""
import sys
from collections import Counter

from voynich_corpus import tokens

GALLOWS = "kftp"
SHOWN = 25
MIN_COUNT = 1


def word_counts(paragraph_first=None):
    counts = Counter()
    for t in tokens():
        if t.locus == "P" and (paragraph_first is None or t.para_start == paragraph_first):
            counts[t.word] += 1
    return counts


def swaps(source, target, words, everywhere):
    found = []
    for word, n in words.items():
        if source in word and n >= MIN_COUNT:
            swapped = word.replace(source, target)
            if swapped in everywhere:
                found.append((word, n, swapped, everywhere[swapped]))
    return found


def main():
    everywhere = word_counts()
    firsts = word_counts(paragraph_first=True)
    holders = {g: sum(g in w for w in everywhere) for g in GALLOWS}
    print("word types holding each gallows:", holders)
    for name, words in (("all paragraph words", everywhere), ("paragraph-first lines", firsts)):
        print(f"\n## {name}")
        for source in GALLOWS:
            total = sum(source in w for w in words)
            row = []
            for target in GALLOWS:
                if target != source:
                    hits = len(swaps(source, target, words, everywhere))
                    row.append(f"{source}→{target} {hits}/{total} = {hits / total:.0%} (per 1000 target types {1000 * hits / total / holders[target]:.1f})")
            print("  " + "   ".join(row))
    for source, target in (("p", "f"), ("f", "p"), ("p", "k"), ("p", "t")):
        found = sorted(swaps(source, target, firsts, everywhere), key=lambda f: -f[1] * f[3])
        print(f"\n## paragraph-first {source}→{target}, commonest pairs: " +
              ", ".join(f"{w} {n} ~ {s} {m}" for w, n, s, m in found[:SHOWN]))


if __name__ == "__main__":
    sys.exit(main())
