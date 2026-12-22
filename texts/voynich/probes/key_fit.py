#!/usr/bin/env python3
"""Fit a sign key by sequence and judge it on held-out text, for several languages alike (user 2026-12-22).

Each language is a stream of sound letters with '#' between words (Chinese: between syllables). A letter-trigram
model is trained on one text of the language. A many-to-one key (each Voynich unit → one letter of the language,
'#' allowed) is fitted by hill climbing with restarts on one half of the manuscript (odd pages) and scored on the
other half (even pages). The score is the likelihood of the cipher text itself, in bits per unit:
  letter-model bits of the mapped text + bits to recover each unit from its letter (emission, learnt on the train half)
so a key that collapses many units onto a few common letters pays for what it throws away (a first run without the
emission term collapsed everything onto i/a/n). Every column of a row scores the same text, so the columns compare
directly: the lowest is the language that models the text best. Calibration rows: genuine texts of every language,
disguised by random one-to-one substitution, show whether the method picks the true language.

usage: PYTHONPATH=. python3 key_fit.py"""
import random
import re
import unicodedata
from collections import Counter

import numpy as np

from entropy_languages import CHINESE, DATA, LATIN, body, han, unihan
from read_aloud import UNITS, VARIANT_SIGNS
from voynich_corpus import tokens

SEED = 1
RESTARTS = 20
MODEL_UNITS = 150_000  # training text of each language model
CIPHER_UNITS = 60_000  # each half of a disguised calibration text
BOUNDARY = "#"
INTERPOLATION = 0.7  # weight of the longer context in the trigram model, the rest backs off
CHINESE_MODEL_TEXT, CHINESE_CIPHER_TEXT = "西遊記", "紅樓夢"
DIGRAPHS = ["ngh", "ng", "zh", "ch", "sh", "gw", "kw", "kh", "ph", "th", "tr", "nh", "gh", "tsh", "ts", "dz"]
VARIETIES = {"Mandarin": "kMandarin", "Cantonese": "kCantonese", "Sino-Korean": "kKorean",
             "Sino-Vietnamese": "kVietnamese", "Tang": "kTang"}
ALPHABETS = {"Latin": "a-z", "Arabic": "\u0621-\u064a", "Hebrew": "\u05d0-\u05ea"}
HEBREW_FINALS = str.maketrans("ךםןףץ", "כמנפצ")
TEXTS = {"Arabic": "arabic.txt", "Hebrew": "hebrew.txt"}


def bare(reading):
    """a romanized reading without tones, digits or marks"""
    plain = "".join(c for c in unicodedata.normalize("NFD", reading.lower()) if not unicodedata.combining(c))
    return re.sub(r"[^a-z]", "", plain.replace("đ", "d"))


def sound_letters(syllable):
    return re.findall("|".join(DIGRAPHS) + "|.", syllable)


def chinese_stream(text_name, field):
    readings = unihan(field)
    stream = []
    for character in han(CHINESE[text_name]):
        if character in readings and (syllable := bare(readings[character])):
            stream += sound_letters(syllable) + [BOUNDARY]
        if len(stream) > MODEL_UNITS + 2 * CIPHER_UNITS:
            break
    return stream


def alphabetic_stream(language):
    text = DATA.joinpath(TEXTS[language]).read_text() if language in TEXTS else body(LATIN)
    text = text.lower().translate(HEBREW_FINALS)
    words = re.findall(f"[{ALPHABETS[language]}]+", text)
    return [unit for word in words for unit in list(word) + [BOUNDARY]]


def language_streams():
    """language → (model text, calibration text): Chinese from two novels, the others from two halves of one text"""
    streams = {}
    for name, field in VARIETIES.items():
        streams[name] = (chinese_stream(CHINESE_MODEL_TEXT, field)[:MODEL_UNITS],
                         chinese_stream(CHINESE_CIPHER_TEXT, field)[:2 * CIPHER_UNITS])
    for name in ALPHABETS:
        stream = alphabetic_stream(name)
        half = len(stream) // 2
        streams[name] = (stream[:min(half, MODEL_UNITS)], stream[half:half + 2 * CIPHER_UNITS])
    return streams


def voynich_halves():
    """units of the odd pages and of the even pages"""
    halves, pages = ([], []), {}
    for t in tokens():
        word = t.word.translate(VARIANT_SIGNS)
        if re.fullmatch(r"[a-z]+", word):
            half = pages.setdefault(t.folio, len(pages) % 2)
            halves[half].extend(UNITS.findall(word) + [BOUNDARY])
    return halves


class Model:
    """interpolated letter-trigram model over a language's sound letters"""

    def __init__(self, stream):
        self.letters = sorted(set(stream))
        self.index = {u: i for i, u in enumerate(self.letters)}
        size = len(self.letters)
        ids = np.array([self.index[u] for u in stream])
        c1 = np.bincount(ids, minlength=size).astype(float)
        c2 = np.zeros((size, size))
        np.add.at(c2, (ids[:-1], ids[1:]), 1)
        c3 = np.zeros((size, size, size))
        np.add.at(c3, (ids[:-2], ids[1:-1], ids[2:]), 1)
        p1 = (c1 + 0.5) / (c1.sum() + 0.5 * size)
        row2 = c2.sum(axis=1, keepdims=True)
        p2 = INTERPOLATION * np.divide(c2, row2, out=np.zeros_like(c2), where=row2 > 0) + (1 - INTERPOLATION) * p1
        p2 = np.where(row2 > 0, p2, p1)
        row3 = c3.sum(axis=2, keepdims=True)
        p3 = INTERPOLATION * np.divide(c3, row3, out=np.zeros_like(c3), where=row3 > 0) + (1 - INTERPOLATION) * p2[None]
        self.log_p = np.log2(np.where(row3 > 0, p3, np.broadcast_to(p2[None], p3.shape)))

    def bits(self, trigrams, key):
        """bits per unit of a text given as trigram types (a, b, c, counts) through the key"""
        a, b, c, counts = trigrams
        return -(counts * self.log_p[key[a], key[b], key[c]]).sum() / counts.sum()


def trigram_types(stream, units):
    index = {u: i for i, u in enumerate(units)}
    ids = [index[u] for u in stream]
    counts = Counter(zip(ids, ids[1:], ids[2:]))
    keys = np.array(list(counts.keys()))
    return keys[:, 0], keys[:, 1], keys[:, 2], np.array(list(counts.values()), dtype=float)


def emission_bits(key, unit_counts, train_counts=None):
    """bits per unit to recover each unit from its letter; probabilities from train_counts (default: the same counts)"""
    learnt = (unit_counts if train_counts is None else train_counts) + 0.1  # a unit unseen in training keeps a little
    letter_totals = np.bincount(key, weights=learnt, minlength=key.max() + 1)
    return -(unit_counts * np.log2(learnt / letter_totals[key])).sum() / unit_counts.sum()


def fit_key(model, train, units, rng):
    """best many-to-one key on the training trigrams: hill climbing from random starts, boundary fixed"""
    boundary = units.index(BOUNDARY)
    a, b, c, counts = train
    unit_counts = np.bincount(c, weights=counts, minlength=len(units))
    score = lambda key: model.bits(train, key) + emission_bits(key, unit_counts)
    best_key, best_bits = None, float("inf")
    for _ in range(RESTARTS):
        key = np.array([rng.randrange(len(model.letters)) for _ in units])
        key[boundary] = model.index[BOUNDARY]
        bits, improved = score(key), True
        while improved:
            improved = False
            for unit in rng.sample(range(len(units)), len(units)):
                if unit == boundary:
                    continue
                current = key[unit]
                for letter in range(len(model.letters)):
                    key[unit] = letter
                    if (trial := score(key)) < bits - 1e-9:
                        bits, current, improved = trial, letter, True
                key[unit] = current
        if bits < best_bits:
            best_key, best_bits = key.copy(), bits
    return best_key


def solve(model, train_stream, test_stream, rng):
    units = sorted(set(train_stream) | set(test_stream))
    train, test = trigram_types(train_stream, units), trigram_types(test_stream, units)
    key = fit_key(model, train, units, rng)
    train_counts = np.bincount(train[2], weights=train[3], minlength=len(units))
    test_counts = np.bincount(test[2], weights=test[3], minlength=len(units))
    bits = model.bits(test, key) + emission_bits(key, test_counts, train_counts)
    return bits, dict(zip(units, (model.letters[k] for k in key)))


def disguised(stream, rng):
    """the same text with every letter replaced by an opaque symbol"""
    letters = sorted(set(stream) - {BOUNDARY})
    symbols = [f"s{i}" for i in range(len(letters))]
    rng.shuffle(symbols)
    table = dict(zip(letters, symbols), **{BOUNDARY: BOUNDARY})
    return [table[u] for u in stream]


def main():
    rng = random.Random(SEED)
    streams = language_streams()
    models = {name: Model(model_text) for name, (model_text, _) in streams.items()}
    sources = {"VOYNICH": voynich_halves()}
    for name, (_, calibration) in streams.items():
        hidden = disguised(calibration, rng)
        sources[name] = (hidden[:CIPHER_UNITS], hidden[CIPHER_UNITS:])
    names = list(models)
    print("held-out bits per unit (rows: text solved, columns: language model; lower = models the text better; * = best)")
    print(f"{'':16}" + "".join(f"{n[:10]:>11}" for n in names))
    keys = {}
    for source, (train, test) in sources.items():
        row = []
        for name in names:
            bits, key = solve(models[name], train, test, rng)
            row.append(bits)
            keys[(source, name)] = key
        best = min(row)
        print(f"{source:16}" + "".join(f"{v:10.3f}{'*' if v == best else ' '}" for v in row), flush=True)
    for name in names:
        print(f"\nVOYNICH key under {name}: " + " ".join(f"{u}={l}" for u, l in sorted(keys[('VOYNICH', name)].items())))


if __name__ == "__main__":
    main()
