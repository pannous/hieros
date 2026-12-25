#!/usr/bin/env python3
"""Ring autokey (night shift 2026-12-25): a scribe steps around the ring from the sign he just wrote, so each ring sign
encodes the distance from the previous ring sign, across word boundaries (the ending of one word sets the start of
the next). Decoded letter = Isidore's letter at (place - previous place + offset) mod 17; offset 0 or Isidore's +-1.
Lines are read forwards or backwards, joined, and cut into Vulgate words; control: the line with its words shuffled
(the autokey chain is broken, the signs stay). e and i pass through as E and I, h is dropped."""
import random

from eyeball_lists import ISIDORE, SCHEMA_UNSHIFTED, schema_spell
from gap_vowels import corpus_lines
from mirror_page import as_v
from mirror_segment import MAX_WORD, MIN_COUNT, MIN_WORD, coverage, cut
from ring_mapping import latin_words

OFFSETS = (0, 1, -1)
PASS = {"e": "E", "i": "I", "h": ""}
DIRECTIONS = {"forwards": lambda signs: signs, "line backwards": lambda signs: signs[::-1]}
SEED, CONTROL_RUNS, SAMPLE = 6, 3, ("f1r.1", "f1r.2", "f38v.3", "f103r.4", "f75r.10")


def place(sign):
    letter = SCHEMA_UNSHIFTED.get(sign, "")
    return ISIDORE.index(letter) if len(letter) == 1 and letter in ISIDORE else None


def decode(words, offset, direction):
    signs = direction(list(schema_spell("".join(words), {})))
    previous, out = 0, []
    for sign in signs:
        here = place(sign)
        if here is None:
            out.append(PASS.get(sign, ""))
            continue
        out.append(ISIDORE[(here - previous + offset) % len(ISIDORE)])
        previous = here
    return ["".join(out).lower()]


def main():
    vocabulary = {w.lower() for w, n in latin_words().items() if MIN_WORD <= len(w) <= MAX_WORD and n >= MIN_COUNT}
    lines = list(corpus_lines())
    rng = random.Random(SEED)
    for offset in OFFSETS:
        for direction_name, direction in DIRECTIONS.items():
            real = coverage([decode(w, offset, direction) for _, w in lines], vocabulary)
            controls = [coverage([decode(rng.sample(w, len(w)), offset, direction) for _, w in lines], vocabulary)
                        for _ in range(CONTROL_RUNS)]
            print(f"\n# offset {offset:+d}, {direction_name}: real {real:.1f} %, words shuffled "
                  f"{min(controls):.1f}-{max(controls):.1f} %")
            for locus, words in lines:
                if locus in SAMPLE:
                    print(f"  {locus:9} {' '.join(words)}\n  {'':9} "
                          f"{as_v(' '.join(cut(decode(words, offset, direction)[0], vocabulary)[1]))}")


if __name__ == "__main__":
    main()
