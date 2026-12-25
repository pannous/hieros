#!/usr/bin/env python3
"""Where do the Voynich's repeated neighbours come from: a word calling for its twin right after it, or lines drawn from a small pool?
Equal neighbours and near twins in the real order, and with the words stirred only inside each line, inside each page, and everywhere.
Latin, Bavarian and recipes have no original lines here: they are cut into lines and pages of the Voynich's average length.
Timm's sample is the output of a copy-and-alter generator (https://github.com/TorstenTimm/SelfCitationTextgenerator, MIT) with its own lines.
Last part: Latin with a shifted alphabet whose shift changes slowly, to see whether a changing key can create repeats."""
import random
import sys
from itertools import groupby
from pathlib import Path

from recipe_repetition import RECIPES, near_twins, recipe_book
from ring_dot_vowels import german_words
from ring_syllables import LATIN_WORDS
from voynich_corpus import tokens

SIZE, STIRRINGS, SEED, KEYS = 30000, 20, 1, 17
KEY_SPANS = {"every 4 words": 4, "every 8 words": 8, "every 200 words": 200}
TIMM_SAMPLE = Path(__file__).parent / "data/timm/generated_text.txt"
TIMM_LINES_PER_PAGE = 29  # text.lines_per_page in the header of the sample
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def rates(words):
    pairs = list(zip(words, words[1:]))
    return tuple(100 * sum(test(a, b) for a, b in pairs) / len(pairs) for test in (str.__eq__, near_twins))


def stirred_rates(groups, rng):
    runs = [rates([w for group in groups for w in rng.sample(group, len(group))]) for _ in range(STIRRINGS)]
    return tuple(sum(column) / STIRRINGS for column in zip(*runs))


def pieces(words, length):
    return [words[i:i + length] for i in range(0, len(words), length)]


def timm_sample():
    lines = [line.split() for line in TIMM_SAMPLE.read_text().splitlines() if line.strip() and not line.startswith("#")]
    return [w for line in lines for w in line], lines, [sum(page, []) for page in pieces(lines, TIMM_LINES_PER_PAGE)]


def shifted(words, span, rng):
    result = []
    for piece in pieces(words, span):
        key = rng.randrange(KEYS)
        result += [w.translate(str.maketrans(ALPHABET, ALPHABET[key:] + ALPHABET[:key])) for w in piece]
    return result


def main():
    rng = random.Random(SEED)
    paragraphs = [t for t in tokens() if t.locus == "P"]
    lines = [[t.word for t in g] for _, g in groupby(paragraphs, lambda t: (t.folio, t.line))]
    pages = [[t.word for t in g] for _, g in groupby(paragraphs, lambda t: t.folio)]
    words = [t.word for t in paragraphs]
    line, page = round(len(words) / len(lines)), round(len(words) / len(pages))
    texts = {"Voynich": (words, lines, pages), "Timm's sample": timm_sample()}
    for name, prose in (("Latin", LATIN_WORDS[:SIZE]), ("Bavarian", german_words()[:SIZE]), ("recipes gr1", recipe_book(RECIPES / "gr1.xml")[1])):
        texts[name] = (prose, pieces(prose, line), pieces(prose, page))
    print(f"average line {line} words, page {page} words; each cell: equal neighbours % / near twins %")
    print(f"{'text':14}" + "".join(f"{h:>18}" for h in ("real order", "stirred in line", "in page", "everywhere")))
    for name, (prose, by_line, by_page) in texts.items():
        cells = [rates(prose)] + [stirred_rates(groups, rng) for groups in (by_line, by_page, [prose])]
        print(f"{name:14}" + "".join(f"{equal:11.2f} / {twins:4.2f}" for equal, twins in cells))
    print(f"\nLatin, alphabet shifted by one of {KEYS} keys")
    for label, span in KEY_SPANS.items():
        cipher = shifted(LATIN_WORDS[:SIZE], span, rng)
        (equal, twins), (chance, chance_twins) = rates(cipher), stirred_rates([cipher], rng)
        print(f"{'key changes ' + label:28} {equal:5.2f} / {twins:4.2f}   stirred {chance:5.2f} / {chance_twins:4.2f}")


if __name__ == "__main__":
    sys.exit(main())
