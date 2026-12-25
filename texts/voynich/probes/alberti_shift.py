#!/usr/bin/env python3
"""Alberti's disk (De componendis cifris, 1467) is turned to a new position during the text. Here every line may
use its own shift of the f57v ring (17 positions) and may be read forwards or backwards (each word mirrored).
Every ring sign, o/a included, moves with the shift; e/h are silent, i stays i. A line scores by the Latin letters
it covers with whole words (word = Voynich word as unit). The best shift per line is chosen freely, so the score is
inflated by choice: the controls do the same on lines whose signs are shuffled within the line, and on lines
dealt out again from the shuffled words of the corpus (the fair control: same words, line grouping broken)."""
import random
import sys
from collections import Counter

from eyeball_lists import ISIDORE, SCHEMA_UNSHIFTED, WORD_SPLIT, schema_spell
from mirror_page import as_v
from ring_mapping import latin_words
from voynich_corpus import CORPUS, LINE, clean

WORD_MIN, WORD_COUNT_MIN, SHORT_WORDS = 3, 5, {"et", "in", "ad", "de", "ut", "ab", "ex", "si", "te", "me", "se"}
CONTROL_RUNS, SHOWN_LINES, SEED = 5, 40, 1467
SILENT, KEPT = {"e": "", "h": ""}, {"i": "i"}
DIRECTIONS = {"forwards": 1, "backwards": -1}


def place(sign):
    letter = SCHEMA_UNSHIFTED.get(sign, "")
    return ISIDORE.index(letter) if len(letter) == 1 and letter in ISIDORE else None


def read(signs, shift, direction):
    out = []
    for s in signs[::direction]:
        p = place(s)
        out.append(SILENT.get(s, KEPT.get(s, ISIDORE[(p - shift) % len(ISIDORE)].lower() if p is not None else "")))
    return "".join(out)


def best(line_signs, vocabulary):
    choices = []
    for name, direction in DIRECTIONS.items():
        for shift in range(len(ISIDORE)):
            words = [read(signs, shift, direction) for signs in line_signs]
            score = sum(len(w) for w in words if w in vocabulary)
            choices.append((score, shift, name, words))
    return max(choices, key=lambda c: c[0])


def corpus_lines():
    for raw in CORPUS.read_text().splitlines():
        if m := LINE.match(raw):
            words = [schema_spell(w, {}) for w in WORD_SPLIT.split(clean(m.group(6))) if w and w.isalpha()]
            if len(words) >= 4:
                yield f"{m.group(1)}.{m.group(2)}", [list(w) for w in words]


def shuffled(line_signs, rng):
    flat = [s for w in line_signs for s in w]
    rng.shuffle(flat)
    out, i = [], 0
    for w in line_signs:
        out.append(flat[i:i + len(w)])
        i += len(w)
    return out


def words_across_lines(lines, rng):
    """whole words dealt out to the lines again: the vocabulary stays, only the line grouping is broken"""
    pool = [w for _, signs in lines for w in signs]
    rng.shuffle(pool)
    out, i = [], 0
    for locus, signs in lines:
        out.append((locus, pool[i:i + len(signs)]))
        i += len(signs)
    return out


def total(lines, vocabulary):
    results = [best(signs, vocabulary) for _, signs in lines]
    letters = sum(len(w) for r in results for w in r[3])
    return results, sum(r[0] for r in results), letters


def main():
    vocabulary = {w.lower() for w, n in latin_words().items() if len(w) >= WORD_MIN and n >= WORD_COUNT_MIN} | SHORT_WORDS
    lines = list(corpus_lines())
    results, score, letters = total(lines, vocabulary)
    print(f"real: {score}/{letters} letters in Latin words = {100 * score / letters:.1f} %")
    rng = random.Random(SEED)
    for run in range(CONTROL_RUNS):
        _, s, n = total([(locus, shuffled(signs, rng)) for locus, signs in lines], vocabulary)
        _, s2, n2 = total(words_across_lines(lines, rng), vocabulary)
        print(f"control {run + 1}: signs shuffled within the line {100 * s / n:.1f} %, "
              f"words shuffled across lines {100 * s2 / n2:.1f} %")
    print("shifts chosen:", Counter((r[1], r[2]) for r in results).most_common(8))
    print(f"\n# the {SHOWN_LINES} best-scoring lines (score / letters, shift, direction)")
    ranked = sorted(zip(lines, results), key=lambda x: -x[1][0] / max(1, sum(map(len, x[1][3]))))
    for (locus, signs), (s, shift, name, words) in ranked[:SHOWN_LINES]:
        marked = [w.upper() if w in vocabulary else w for w in words]
        print(f"{locus:10} {s:2}/{sum(map(len, words)):<3} +{shift:<2} {name:9} {as_v(' '.join(marked))}")
        print(f"{'':10} {' '.join(''.join(w) for w in signs)}")


if __name__ == "__main__":
    sys.exit(main())
