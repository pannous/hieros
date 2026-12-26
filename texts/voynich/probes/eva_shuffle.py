#!/usr/bin/env python3
"""Do the glyph shapes carry the sounds? EVA letters were chosen by look (Zandbergen/Landini), never fitted to
Chinese. If the naive EVA map (each EVA letter = its Latin sound) fits Chinese onsets and codas better than
nearly all random reassignments of the same sound classes to the same signs, the shapes predict the sounds.
Our own map is ranked the same way for comparison; it was fitted to these frequencies, so its rank is no evidence.
The same ranking against languages of the Latin alphabet, by word and by syllable, shows whether the fit means Chinese
or only 'Latin letters with Latin values'. Usage: eva_shuffle.py"""
import random
import re
from collections import Counter

import sound_classes as sc
from entropy_languages import CHINESE, body, han
from recipe_repetition import RECIPES, plain_words, recipe_book
from ring_syllables import LATIN_WORDS
from voynich_corpus import tokens

SAMPLE_CHARACTERS = 200_000
ROUNDS = 20_000
SEED = 1
ONSET_SIGNS = ["y", "ckh", "cth", "cph|cfh", "ch", "sh", "s", "k", "t", "p", "f", "d", "l", "r", "q"]  # longest first
CODA_SIGNS = ["dy", "g", "in", "m", "l", "r", "s"]  # every other ending is open
CODA_CLASSES = sc.CODA_CLASSES + ["S"]  # Chinese has no final -s, European languages have
MAPS = {  # sign → sound class, onsets then codas
    "naive EVA (Latin sounds)": ({"y": "0", "ckh": "K", "cth": "T", "cph|cfh": "P", "ch": "TS", "sh": "S", "s": "S", "k": "K",
                                  "t": "T", "p": "P", "f": "F", "d": "T", "l": "L", "r": "R"},
                                 {"dy": "open", "g": "K", "in": "N", "m": "M", "l": "T/L/R", "r": "T/L/R", "s": "S"}),
    "our map, ch = TS": (dict(sc.EVA_ONSETS[:-1]), dict(sc.EVA_CODAS[:-1]) | {"s": "S"}),
    "our map, ch = K (breathy)": (dict(sc.EVA_ONSETS[:-1]) | {"ch": "K"}, dict(sc.EVA_CODAS[:-1]) | {"s": "S"}),  # classes cannot split k
}

VOWELS = "aeiouyäöüæœıîâ"
# spelling -> class for the first and the last consonant of a word or syllable, longest first
LATIN_ONSETS = [("sch", "S"), ("sh", "S"), ("ph", "F"), ("th", "T"), ("ch", "K"), ("ce", "TS"), ("ci", "TS"), ("cz", "TS"), ("tz", "TS"),
                *zip("pbtdckgqxfvwmnlrzsşçh", "P P T T K K K K K F F F N N L R TS S S TS K".split())]
LATIN_CODAS = dict(zip("pbtdlrckghqxfvwmnszşç", "P P T/L/R T/L/R T/L/R T/L/R K K K K K S P P open M N S S S S".split()))
SYLLABLE_BREAK = re.compile(rf"(?<=[{VOWELS}])(?=[^{VOWELS}]?[{VOWELS}])|(?<=[{VOWELS}][^{VOWELS}])(?=[^{VOWELS}]{{1,2}}[{VOWELS}])")


def syllables(words):
    return [part for w in words for part in SYLLABLE_BREAK.split(w) if part]


def alphabetic(units):
    """onset and coda shares of words or syllables written in Latin letters"""
    onsets = Counter(next((c for spelling, c in LATIN_ONSETS if u.startswith(spelling)), "0") for u in units)
    codas = Counter(LATIN_CODAS.get(u[-1], "open") for u in units)
    return [sc.shares(onsets, sc.ONSET_CLASSES)], [sc.shares(codas, CODA_CLASSES)]


def european():
    texts = {"Latin": [w.lower().replace("u", "v", 1) if re.match("U[AEIOU]", w) else w.lower() for w in LATIN_WORDS],
             "German recipes, 15th c.": [w for path in sorted(RECIPES.glob("b*.xml")) for w in recipe_book(path)[1]],
             **{name.capitalize(): plain_words(body(f"{name}.txt")) for name in ("basque", "finnish", "turkish")}}
    for name, words in texts.items():
        words = words[:SAMPLE_CHARACTERS]
        yield f"{name}, words", alphabetic(words)
        yield f"{name}, syllables", alphabetic(syllables(words))


def sign_counts(strip_prefix=True):
    onsets, codas = Counter(), Counter()
    for t in tokens():
        rest = sc.EVA_PREFIX.sub("", t.word) if strip_prefix else t.word
        onsets[next((s for s in ONSET_SIGNS if re.match(s, rest)), "")] += 1
        codas[next((s for s in CODA_SIGNS if t.word.endswith(s)), "")] += 1
    return onsets, codas


def distance(counts, mapping, fixed, classes, targets):
    pooled = Counter({fixed: counts[""]})
    for sign, cls in mapping.items():
        pooled[cls] += counts[sign]
    eva = sc.shares(pooled, classes)
    return sum(sum(abs(a - b) for a, b in zip(eva, t)) / 2 for t in targets) / len(targets)


def fit(signs, onset_map, coda_map, targets):
    return (distance(signs[0], onset_map, "0", sc.ONSET_CLASSES, targets[0])
            + distance(signs[1], coda_map, "open", CODA_CLASSES, targets[1]))


def shuffled(mapping, rng):
    values = list(mapping.values())
    rng.shuffle(values)
    return dict(zip(mapping, values))


def main():
    text = han(CHINESE["西遊記"])[:SAMPLE_CHARACTERS]
    each = {}
    for name, field, parse in sc.VARIETIES:
        onsets, codas, _ = sc.variety(text, field, parse)
        each[name] = [sc.shares(onsets, sc.ONSET_CLASSES)], [sc.shares(codas, CODA_CLASSES)]
    mean = tuple([t[side][0] for t in each.values()] for side in (0, 1))
    signs, rng = sign_counts(), random.Random(SEED)
    print(f"onset + coda distance (half-L1); {ROUNDS} shuffles of each map's own classes")

    def rank(label, maps, targets, signs=signs):
        onset_map, coda_map = maps
        real = fit(signs, onset_map, coda_map, targets)
        null = [fit(signs, shuffled(onset_map, rng), shuffled(coda_map, rng), targets) for _ in range(ROUNDS)]
        better = sum(n <= real for n in null)
        print(f"  {label:36} {real:.3f}   shuffles: median {sorted(null)[ROUNDS // 2]:.3f}, "
              f"as good or better {better}/{ROUNDS} (p ≈ {(better + 1) / (ROUNDS + 1):.4f})")

    print(f"\n## Chinese, mean of {len(each)} varieties")
    for name, maps in MAPS.items():
        rank(name, maps, mean)
    naive = MAPS["naive EVA (Latin sounds)"]
    print("\n## naive EVA against one language at a time")
    for name, targets in [*each.items(), *european()]:
        rank(name, naive, targets)
    ch_as_k = (naive[0] | {"ch": "K"}, naive[1])
    for what, maps, counts in (("front o-/qo- kept as a vowel / K", naive, sign_counts(False)), ("ch = K as in Latin", ch_as_k, signs),
                               ("both", ch_as_k, sign_counts(False))):
        print(f"\n## the same, {what}")
        for name, targets in [("Chinese, mean", mean), *european()]:
            rank(name, maps if counts is signs else (maps[0] | {"q": "K"}, maps[1]), targets, counts)


if __name__ == "__main__":
    main()
