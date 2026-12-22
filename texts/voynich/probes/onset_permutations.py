#!/usr/bin/env python3
"""Which assignment of the onset signs to consonant classes makes Voynich syllables most Chinese?

Every word is taken as one syllable (onset after the prefix, coda = word ending; sound_classes.py does the same).
The joint table onset × coda is compared with the same table of each Chinese variety (200k characters of 西遊記,
Unihan readings). All 10! one-to-one assignments of the ten onset sign groups to ten consonant classes are scored:
- joint: half-L1 between the two onset × coda tables (frequencies AND which onsets go with which codas)
- marginal: the same for onsets alone
- pairing gain: how much closer the real Voynich table is than the table built from its own marginals
  (onset and coda independent). Positive = Voynich onsets pair with codas the way Chinese ones do.
Null for the pairing gain: the best map's gain on Voynich tables whose codas are shuffled among words.

usage: PYTHONPATH=. python3 onset_permutations.py"""
import itertools
import random
import re
from collections import Counter

import numpy as np

from entropy_languages import CHINESE, han, unihan
from sound_classes import VARIETIES
from voynich_corpus import tokens

SAMPLE_CHARACTERS = 200_000
SEED = 1
NULL_ROUNDS = 20
TOP_SHOWN = 5
# Voynich onset sign groups (the first sign after the prefix o-/qo-/q-); the zero onset stays zero
SIGN_GROUPS = {"k": ("ckh", "k"), "t": ("cth", "t"), "p": ("cph", "cfh", "p"), "f": ("f",), "ch": ("ch",),
               "sh/s": ("sh", "s"), "d": ("d",), "l": ("l",), "r": ("r",), "y": ("y",)}
PREFIX = re.compile(r"^(qo|q|o)")
# consonant classes; Chinese H joins K (Mandarin h is velar [x]) and M joins N (d = n or m)
CLASSES = ["K", "T", "P", "F", "TS", "S", "N", "L", "R", "NG"]
CHINESE_CLASS = {"H": "K", "M": "N"}
CURRENT_MAP = dict(zip(SIGN_GROUPS, CLASSES))  # k K, t T, p P, f F, ch TS, sh/s S, d N, l L, r R, y NG
ZERO = "0"
ROWS = CLASSES + [ZERO]
# codas: Voynich word ending → class (the current key: dy/g -ng, in -n, m -m, d -n, y/l/r/vowel open)
VOYNICH_CODAS = [("dy", "NG"), ("g", "NG"), ("in", "N"), ("m", "M"), ("d", "N")]
STOP_CODAS = {"P", "T/L/R", "K"}
CODAS = ["NG", "N", "M", "stop", "open"]


def voynich_syllables():
    pairs = []
    for t in tokens():
        rest = PREFIX.sub("", t.word)
        onset = next((group for group, signs in SIGN_GROUPS.items() if rest.startswith(signs)), ZERO)
        coda = next((c for ending, c in VOYNICH_CODAS if t.word.endswith(ending)), "open")
        pairs.append((onset, coda))
    return pairs


def chinese_table(field, parse, text):
    readings = unihan(field)
    counts = Counter()
    for character in text:
        if character in readings and (classes := parse(readings[character])):
            onset, _, coda = classes
            onset = CHINESE_CLASS.get(onset, onset)
            coda = "stop" if coda in STOP_CODAS else coda if coda in CODAS else "open"
            counts[(onset if onset in ROWS else ZERO, coda)] += 1
    return normalized(counts, ROWS)


def normalized(counts, rows):
    table = np.array([[counts[(r, c)] for c in CODAS] for r in rows], dtype=float)
    return table / table.sum()


def voynich_table(pairs):
    """rows: the ten sign groups, then zero"""
    return normalized(Counter(pairs), list(SIGN_GROUPS) + [ZERO])


def independent(table):
    return np.outer(table.sum(axis=1), table.sum(axis=0))


def all_maps():
    """every one-to-one map as an index array: perms[m, class_index] = sign group index"""
    return np.array(list(itertools.permutations(range(len(CLASSES)))), dtype=np.int8)


def joint_distances(voynich, chinese, perms):
    """half-L1 of the joint tables for every map; voynich rows are sign groups, perms put them in class order"""
    signs, zero = voynich[:-1], voynich[-1]
    zero_part = np.abs(zero - chinese[-1]).sum()
    out = np.empty(len(perms))
    for start in range(0, len(perms), 200_000):
        chunk = perms[start:start + 200_000]
        out[start:start + len(chunk)] = (np.abs(signs[chunk] - chinese[:-1]).sum(axis=(1, 2)) + zero_part) / 2
    return out


def marginal_distances(voynich, chinese, perms):
    signs, target = voynich[:-1].sum(axis=1), chinese[:-1].sum(axis=1)
    return (np.abs(signs[perms] - target).sum(axis=1) + abs(voynich[-1].sum() - chinese[-1].sum())) / 2


def described(perm):
    groups = list(SIGN_GROUPS)
    return " ".join(f"{groups[perm[i]]}={c}" for i, c in enumerate(CLASSES))


def current_index(perms):
    groups = list(SIGN_GROUPS)
    target = [groups.index(next(g for g, c in CURRENT_MAP.items() if c == cls)) for cls in CLASSES]
    return int(np.where((perms == target).all(axis=1))[0][0])


def main():
    text = han(CHINESE["西遊記"])[:SAMPLE_CHARACTERS]
    pairs = voynich_syllables()
    voynich = voynich_table(pairs)
    perms = all_maps()
    now = current_index(perms)
    rng = random.Random(SEED)
    onsets, codas = [p[0] for p in pairs], [p[1] for p in pairs]
    print(f"{len(perms):,} maps · current map: {described(perms[now])}")
    for name, field, parse in VARIETIES:
        chinese = chinese_table(field, parse, text)
        joint = joint_distances(voynich, chinese, perms)
        alone = joint_distances(independent(voynich), chinese, perms)
        marginal = marginal_distances(voynich, chinese, perms)
        order = np.argsort(joint)
        best = order[0]
        null_gains = []
        for _ in range(NULL_ROUNDS):
            rng.shuffle(codas)
            shuffled = voynich_table(list(zip(onsets, codas)))
            null_gains.append(alone[best] - joint_distances(shuffled, chinese, perms[best:best + 1])[0])
        print(f"\n## {name}")
        print(f"  current map: joint {joint[now]:.3f} (rank {int((joint < joint[now]).sum()) + 1:,}), "
              f"marginal {marginal[now]:.3f} (rank {int((marginal < marginal[now]).sum()) + 1:,}), "
              f"pairing gain {alone[now] - joint[now]:+.3f}")
        print(f"  best map: joint {joint[best]:.3f}, marginal {marginal[best]:.3f}, pairing gain "
              f"{alone[best] - joint[best]:+.3f} (codas shuffled: {np.mean(null_gains):+.3f} ± {np.std(null_gains):.3f})")
        for index in order[:TOP_SHOWN]:
            print(f"    {joint[index]:.3f}  {described(perms[index])}")


if __name__ == "__main__":
    main()
