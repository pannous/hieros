#!/usr/bin/env python3
"""The gaps of the 17.md key carry the vowels (user's choice 2026-12-25): through the key E, D, L, O stay empty and
U swells to 24 %. Only the empty letters are filled (e = E, o/a split into O/A or U/O), everything else stays on the
ring. Whole words, marks kept, read forwards and the whole line backwards, words joined per line, cut into Vulgate
words (mirror_segment.cut); coverage beside shuffled word order, letter-share distance to the Vulgate, sample lines."""
import random
import re
from collections import Counter

from eyeball_lists import SCHEMA_SHIFTED, SCHEMA_UNSHIFTED, WORD_SPLIT, schema_spell
from letter_distribution import distance, latin, shares
from mirror_page import as_v
from mirror_segment import MAX_WORD, MIN_COUNT, MIN_WORD, coverage, cut
from ring_mapping import latin_words
from voynich_corpus import CORPUS, LINE, clean

KEYS = {"shifted, as is (e silent)": SCHEMA_SHIFTED | {"e": "", "h": "", "i": "I"},
        "shifted, e = E": SCHEMA_SHIFTED | {"e": "E", "h": "", "i": "I"},
        "shifted, e = E, a = O": SCHEMA_SHIFTED | {"e": "E", "h": "", "i": "I", "a": "O"},
        "shifted, e = E, o = O, a = A": SCHEMA_SHIFTED | {"e": "E", "h": "", "i": "I", "o": "O", "a": "A"},
        "shifted, e-run = E, o = O, a = A": SCHEMA_SHIFTED | {"e": "E", "h": "", "i": "I", "o": "O", "a": "A",
                                                             "e-run": True},
        "unshifted, e = E, o = O": SCHEMA_UNSHIFTED | {"e": "E", "h": "", "i": "I", "o": "O"},
        "unshifted, e-run = E, o = O, a = A": SCHEMA_UNSHIFTED | {"e": "E", "h": "", "i": "I", "o": "O", "a": "A",
                                                                "e-run": True}}
DIRECTIONS = ("forwards", "line backwards")
SPAN_KEY, SHOWN_SPANNING = "unshifted, e-run = E, o = O, a = A", 25
SEED, CONTROL_RUNS, SAMPLE = 1, 3, ("f1r.1", "f1r.2", "f38v.3", "f103r.4", "f103r.7", "f75r.10", "f68r3.2")


def read(word, table):
    if table.get("e-run"):
        word = re.sub(r"e+", "e", word)
    return schema_spell(word, {k: v for k, v in table.items() if isinstance(v, str)}).lower()


def corpus_lines():
    for raw in CORPUS.read_text().splitlines():
        if (m := LINE.match(raw)) and m.group(4).startswith("P"):
            words = [w for w in WORD_SPLIT.split(clean(m.group(6))) if w and w.isalpha()]
            if words:
                yield f"{m.group(1)}.{m.group(2)}", words


def main():
    vocabulary = {w.lower() for w, n in latin_words().items() if MIN_WORD <= len(w) <= MAX_WORD and n >= MIN_COUNT}
    vulgate = shares(latin())
    lines = list(corpus_lines())
    rng = random.Random(SEED)
    for key_name, key in KEYS.items():
        for direction in DIRECTIONS:
            read_lines = [[read(w, key) for w in words] for _, words in lines]
            if direction != "forwards":
                read_lines = [[w[::-1] for w in r[::-1]] for r in read_lines]
            text = "".join("".join(r) for r in read_lines)
            letters = shares(Counter(text.upper()))
            controls = [coverage([rng.sample(r, len(r)) for r in read_lines], vocabulary) for _ in range(CONTROL_RUNS)]
            print(f"\n# {key_name}, {direction}: covered {coverage(read_lines, vocabulary):.1f} % "
                  f"(shuffled word order {min(controls):.1f}-{max(controls):.1f} %), letter distance to the "
                  f"Vulgate {distance(letters, vulgate):.3f}")
            for (locus, words), r in zip(lines, read_lines):
                if locus in SAMPLE:
                    print(f"  {locus:9} {' '.join(words)}\n  {'':9} {as_v(' '.join(cut(''.join(r), vocabulary)[1]))}")



def spanning(read_lines, vocabulary):
    """Latin words of the cut that cross a word space, counted"""
    found = Counter()
    for r in read_lines:
        borders, at = set(), 0
        for w in r[:-1]:
            at += len(w)
            borders.add(at)
        start = 0
        for piece in cut("".join(r), vocabulary)[1]:
            end = start + len(piece)
            if piece.isupper() and any(start < b < end for b in borders):
                found[piece] += 1
            start = end
    return found


def junction_report(key_name=SPAN_KEY):
    vocabulary = {w.lower() for w, n in latin_words().items() if MIN_WORD <= len(w) <= MAX_WORD and n >= MIN_COUNT}
    lines = list(corpus_lines())
    real = [[read(w, KEYS[key_name]) for w in words] for _, words in lines]
    rng = random.Random(SEED)
    mixed = [rng.sample(r, len(r)) for r in real]
    a, b = spanning(real, vocabulary), spanning(mixed, vocabulary)
    print(f"\n# words across a space, {key_name}, forwards: real {sum(a.values())}, shuffled {sum(b.values())}")
    print("  most over-represented in real order:", as_v(", ".join(
        f"{w} {a[w]}/{b[w]}" for w in sorted(a, key=lambda w: b[w] - a[w])[:SHOWN_SPANNING])))


if __name__ == "__main__":
    main()
    junction_report()
    junction_report("shifted, e = E")
