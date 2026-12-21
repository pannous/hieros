#!/usr/bin/env python3
"""Do the glyph shapes carry the sounds? EVA letters were chosen by look (Zandbergen/Landini), never fitted to
Chinese. If the naive EVA map (each EVA letter = its Latin sound) fits Chinese onsets and codas better than
nearly all random reassignments of the same sound classes to the same signs, the shapes predict the sounds.
Our own map is ranked the same way for comparison; it was fitted to these frequencies, so its rank is no evidence.
Usage: eva_shuffle.py"""
import random
import re
from collections import Counter

import sound_classes as sc
from entropy_languages import CHINESE, han
from voynich_corpus import tokens

SAMPLE_CHARACTERS = 200_000
ROUNDS = 20_000
SEED = 1
ONSET_SIGNS = ["y", "ckh", "cth", "cph|cfh", "ch", "sh", "s", "k", "t", "p", "f", "d", "l", "r"]  # longest first
CODA_SIGNS = ["dy", "g", "in", "m", "l", "r"]  # every other ending is open
MAPS = {  # sign → sound class, onsets then codas
    "naive EVA (Latin sounds)": ({"y": "0", "ckh": "K", "cth": "T", "cph|cfh": "P", "ch": "TS", "sh": "S", "s": "S", "k": "K",
                                  "t": "T", "p": "P", "f": "F", "d": "T", "l": "L", "r": "R"},
                                 {"dy": "open", "g": "K", "in": "N", "m": "M", "l": "T/L/R", "r": "T/L/R"}),
    "our map, ch = TS": (dict(sc.EVA_ONSETS[:-1]), dict(sc.EVA_CODAS[:-1])),
    "our map, ch = K (breathy)": (dict(sc.EVA_ONSETS[:-1]) | {"ch": "K"}, dict(sc.EVA_CODAS[:-1])),  # classes cannot split k
}


def sign_counts():
    onsets, codas = Counter(), Counter()
    for t in tokens():
        rest = sc.EVA_PREFIX.sub("", t.word)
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
            + distance(signs[1], coda_map, "open", sc.CODA_CLASSES, targets[1]))


def shuffled(mapping, rng):
    values = list(mapping.values())
    rng.shuffle(values)
    return dict(zip(mapping, values))


def main():
    text = han(CHINESE["西遊記"])[:SAMPLE_CHARACTERS]
    onset_targets, coda_targets = [], []
    for _, field, parse in sc.VARIETIES:
        onsets, codas, _ = sc.variety(text, field, parse)
        onset_targets.append(sc.shares(onsets, sc.ONSET_CLASSES))
        coda_targets.append(sc.shares(codas, sc.CODA_CLASSES))
    targets, signs, rng = (onset_targets, coda_targets), sign_counts(), random.Random(SEED)
    print(f"onset + coda distance (half-L1, mean of {len(sc.VARIETIES)} varieties); {ROUNDS} shuffles of each map's own classes")
    for name, (onset_map, coda_map) in MAPS.items():
        real = fit(signs, onset_map, coda_map, targets)
        null = [fit(signs, shuffled(onset_map, rng), shuffled(coda_map, rng), targets) for _ in range(ROUNDS)]
        better = sum(n <= real for n in null)
        print(f"  {name:26} {real:.3f}   shuffles: median {sorted(null)[ROUNDS // 2]:.3f}, "
              f"as good or better {better}/{ROUNDS} (p ≈ {(better + 1) / (ROUNDS + 1):.4f})")


if __name__ == "__main__":
    main()
