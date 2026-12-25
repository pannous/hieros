#!/usr/bin/env python3
"""Night shift: a progressive key inside each word (Trithemius-style, but restarting with every word): the n-th ring
letter of a word moves n places on Isidore's ring (or back), with the word read forwards or written backwards. The
restart at each word would let a scribe write fluently and explain why words have fixed endings (the last letters
always get the largest shifts). Lines joined and cut into Vulgate words as in carry_joined.py; control: the letters of
each word shuffled before decoding (same letters, no order)."""
import random

from carry_joined import KEY, SAMPLE
from eyeball_lists import ISIDORE, schema_spell
from gap_vowels import corpus_lines
from mirror_page import as_v
from mirror_segment import MAX_WORD, MIN_COUNT, MIN_WORD, coverage, cut
from ring_mapping import latin_words

SEED, CONTROL_RUNS = 4, 3
TABLE = {k: v for k, v in KEY.items() if isinstance(v, str)}
STEPS = {"+n (Trithemius)": 1, "-n": -1, "+2n": 2, "-2n": -2}


def decode(word, step, backwards):
    letters, out, n = schema_spell(word, TABLE), [], 0
    for letter in (reversed(letters) if backwards else letters):
        if letter in ISIDORE:
            letter = ISIDORE[(ISIDORE.index(letter) + step * n) % len(ISIDORE)]
            n += 1
        out.append(letter)
    return "".join(out).lower()


def main():
    vocabulary = {w.lower() for w, n in latin_words().items() if MIN_WORD <= len(w) <= MAX_WORD and n >= MIN_COUNT}
    lines = list(corpus_lines())
    rng = random.Random(SEED)
    for backwards in (False, True):
        for name, step in STEPS.items():
            real = coverage([[decode(w, step, backwards) for w in words] for _, words in lines], vocabulary)
            controls = [coverage([[decode("".join(rng.sample(w, len(w))), step, backwards) for w in words]
                                  for _, words in lines], vocabulary) for _ in range(CONTROL_RUNS)]
            print(f"\n# {name}, {'written backwards' if backwards else 'forwards'}: real {real:.1f} %, "
                  f"letters shuffled {min(controls):.1f}-{max(controls):.1f} %, "
                  f"lift {real - sum(controls) / len(controls):+.1f}")
            for locus, words in lines:
                if locus in SAMPLE:
                    text = "".join(decode(w, step, backwards) for w in words)
                    print(f"  {locus:9} {' '.join(words)}\n  {'':9} {as_v(' '.join(cut(text, vocabulary)[1]))}")


if __name__ == "__main__":
    main()
