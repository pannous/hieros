#!/usr/bin/env python3
"""The final 󿐁 n spills into the next word (user's question 2026-12-25): n is ring place 14, P shifted / R unshifted,
but it stands almost only at word ends, where Latin has no P. Here the word-final n (variant: the whole i-run + n)
is cut off and put before the next word, then the line is read left to right with the 17.md table, shifted and
unshifted, vowels o/a/e/i plain or as their ring letter. Lines by eye, then the share of readings that are whole Latin
words (3+ letters) with and without the spill. A run-together longest-word check is blind to the spill: it only
moves letters across a space."""
import re
from collections import defaultdict

from eyeball_lists import SCHEMA_SHIFTED, SCHEMA_UNSHIFTED, WORD_SPLIT, schema_spell
from mirror_page import as_v
from ring_mapping import latin_words
from voynich_corpus import CORPUS, LINE, clean

SAMPLE = ("f1r.1", "f1r.2", "f1r.3", "f38v.3", "f38v.4", "f103r.2", "f103r.4", "f103r.7")
SPILLS = {"n only": re.compile(r"n$"), "i-run + n": re.compile(r"i*n$")}
PLAIN_VOWELS = {"o": "o", "a": "a", "e": "e", "i": "i", "h": ""}
TABLES = {"shifted (n = P)": SCHEMA_SHIFTED, "unshifted (n = R)": SCHEMA_UNSHIFTED}
SHOWN, WORD_MIN, WORD_COUNT_MIN = 12, 3, 3


def spill(words, pattern):
    out, carry = [], ""
    for w in words:
        w = carry + w
        m = pattern.search(w)
        carry = m.group(0) if m and m.start() > 0 else ""
        out.append(w[:m.start()] if carry else w)
    if carry:
        out[-1] += carry
    return out


def read_line(words, table, vowels):
    return [schema_spell(w, table | (PLAIN_VOWELS if vowels else {"h": ""})).lower() for w in words]


def corpus_lines():
    for raw in CORPUS.read_text().splitlines():
        if m := LINE.match(raw):
            words = [w for w in WORD_SPLIT.split(clean(m.group(6))) if w and w.isalpha()]
            if words:
                yield f"{m.group(1)}.{m.group(2)}", words


def word_hits(lines, latin):
    """Readings that are whole Latin words, as units (the spill changes the word borders, so it shows here)."""
    hits, total = defaultdict(int), 0
    for words in lines:
        for w in words:
            total += 1
            if w in latin:
                hits[w] += 1
    return hits, total


def describe(hits, total):
    p_words = {w: n for w, n in hits.items() if w.startswith("p")}
    top = sorted(hits, key=lambda w: -hits[w])[:SHOWN]
    top_p = sorted(p_words, key=lambda w: -p_words[w])[:SHOWN]
    return (f"{sum(hits.values())}/{total} = {100 * sum(hits.values()) / total:.1f} % of words are Latin; "
            f"top: {', '.join(f'{w} {hits[w]}' for w in top)}; p-words {sum(p_words.values())}: "
            f"{', '.join(f'{w} {p_words[w]}' for w in top_p) or '-'}")



def main():
    vocabulary = {w.lower() for w, n in latin_words().items() if len(w) >= WORD_MIN and n >= WORD_COUNT_MIN}
    all_lines = list(corpus_lines())
    for spill_name, pattern in SPILLS.items():
        for table_name, table in TABLES.items():
            for vowels in (True, False):
                name = f"spill {spill_name}, {table_name}, {'vowels plain' if vowels else 'vowels from the ring'}"
                print(f"\n# {name}")
                for locus, words in all_lines:
                    if locus in SAMPLE:
                        moved = spill(words, pattern)
                        print(f"  {locus:9} {' '.join(moved)}\n  {'':9} {as_v(' '.join(read_line(moved, table, vowels)))}")
                spilled = [read_line(spill(w, pattern), table, vowels) for _, w in all_lines]
                plain = [read_line(w, table, vowels) for _, w in all_lines]
                print("  words with spill:   ", as_v(describe(*word_hits(spilled, vocabulary))))
                print("  words without spill:", as_v(describe(*word_hits(plain, vocabulary))))


if __name__ == "__main__":
    main()
