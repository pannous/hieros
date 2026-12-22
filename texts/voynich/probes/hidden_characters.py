#!/usr/bin/env python3
"""Chinese characters as hidden states, their spelling learnt (user 2026-12-22: "we don't know the correct phonetics
yet to use phonetic matching").

No reading (Mandarin, Tang …) is assumed. A hidden Markov model walks through Chinese characters with the character
bigram statistics of 黃帝內經; each character emits one observed syllable with probabilities learnt by EM (Baum-Welch)
on half of the pages: which characters are spelled alike is decided by the data, i.e. the phonetics are learnt.
Held-out score on the other half, in bits per syllable, against two baselines from the same training half:
  unigram   syllable frequencies alone (what an HMM without sequence knowledge reaches)
  own       the observed text's own syllable bigram model
Chinese gain = unigram − HMM: what knowing the order of Chinese characters adds.
Texts: Voynich syllables by our reading (key_fit.voynich_word); calibration: 傷寒論 + 神農本草經 spelled through
Mandarin readings (whole syllables, disguised), and disguised Latin syllables (negative control).

usage: PYTHONPATH=. python3 hidden_characters.py"""
import random
from collections import Counter

import numpy as np

from entropy_languages import han, unihan
from key_fit import (CHINESE_GENRES, RARE, alphabetic_stream, bare, chinese_syllable, disguised, pooled,
                     voynich_halves, whole_syllables)

SEED = 1
CHARACTERS = 1000  # hidden states: most frequent characters of the model text, the rest pooled into one
SYLLABLES = 300  # observed symbols kept per text, the rest pooled
ITERATIONS = 40
TRANSITION_SMOOTHING = 0.1
EMISSION_FLOOR = 1e-6
CONTROL_SYLLABLES = 40_000  # each half of a calibration text
MANDARIN = "kMandarin"


def character_model():
    model_files, _ = CHINESE_GENRES["technical"]
    text = "".join(han(name) for name in model_files)
    keep = {c for c, _ in Counter(text).most_common(CHARACTERS - 1)}
    states = sorted(keep) + [RARE]
    index = {c: i for i, c in enumerate(states)}
    ids = np.array([index.get(c, len(states) - 1) for c in text])
    counts = np.zeros((len(states), len(states)))
    np.add.at(counts, (ids[:-1], ids[1:]), 1)
    unigram = np.bincount(ids, minlength=len(states)) / len(ids)
    transition = (counts + TRANSITION_SMOOTHING * unigram) / (counts.sum(1, keepdims=True) + TRANSITION_SMOOTHING)
    return transition, unigram


def mandarin_control(rng):
    _, cipher_files = CHINESE_GENRES["technical"]
    readings = unihan(MANDARIN)
    syllables = ["".join(chinese_syllable(bare(readings[c]), "letters")[:-1])
                 for c in "".join(han(name) for name in cipher_files) if c in readings and bare(readings[c])]
    hidden = disguised(syllables, rng)[:2 * CONTROL_SYLLABLES]
    return hidden[:len(hidden) // 2], hidden[len(hidden) // 2:]


def latin_control(rng):
    syllables = whole_syllables(alphabetic_stream("Latin", "syllables"))
    hidden = disguised(syllables, rng)[:2 * CONTROL_SYLLABLES]
    return hidden[:len(hidden) // 2], hidden[len(hidden) // 2:]


def voynich():
    return tuple(map(whole_syllables, voynich_halves("syllables")))


def encoded(train, test):
    train, test = pooled(train, test, max_units=SYLLABLES)
    symbols = sorted(set(train) | set(test))
    index = {s: i for i, s in enumerate(symbols)}
    return np.array([index[s] for s in train]), np.array([index[s] for s in test]), len(symbols)


def forward(observed, transition, start, emission):
    """scaled forward pass: alphas and the log2 likelihood"""
    alphas, scales = np.empty((len(observed), len(start))), np.empty(len(observed))
    alpha = start * emission[:, observed[0]]
    for t, symbol in enumerate(observed):
        if t:
            alpha = (alpha @ transition) * emission[:, symbol]
        scales[t] = alpha.sum()
        alpha = alpha / scales[t]
        alphas[t] = alpha
    return alphas, scales, np.log2(scales).sum()


def baum_welch(observed, symbols, transition, start, rng):
    emission = np.array([[rng.random() for _ in range(symbols)] for _ in range(len(start))]) + 1
    emission /= emission.sum(1, keepdims=True)
    for _ in range(ITERATIONS):
        alphas, scales, _ = forward(observed, transition, start, emission)
        expected = np.zeros_like(emission)
        beta = np.ones(len(start))
        for t in range(len(observed) - 1, -1, -1):
            gamma = alphas[t] * beta
            expected[:, observed[t]] += gamma / gamma.sum()
            beta = transition @ (emission[:, observed[t]] * beta) / scales[t]
        emission = np.maximum(expected, EMISSION_FLOOR)
        emission /= emission.sum(1, keepdims=True)
    return emission


def bigram_bits(train, test, symbols):
    counts = np.ones((symbols, symbols)) * 0.1
    np.add.at(counts, (train[:-1], train[1:]), 1)
    probability = counts / counts.sum(1, keepdims=True)
    return -np.log2(probability[test[:-1], test[1:]]).mean()


def unigram_bits(train, test, symbols):
    probability = (np.bincount(train, minlength=symbols) + 0.1) / (len(train) + 0.1 * symbols)
    return -np.log2(probability[test]).mean()


def main():
    rng = random.Random(SEED)
    transition, start = character_model()
    texts = {"Chinese, Mandarin-spelled": mandarin_control(rng), "Latin": latin_control(rng), "VOYNICH": voynich()}
    print(f"hidden: {len(start)} characters of 黃帝內經; observed: {SYLLABLES} syllables; held-out bits per syllable")
    print(f"{'text':28} {'unigram':>8} {'HMM':>8} {'own bigram':>11} {'Chinese gain':>13}")
    for name, (train, test) in texts.items():
        train_ids, test_ids, symbols = encoded(train, test)
        emission = baum_welch(train_ids, symbols, transition, start, rng)
        hmm = -forward(test_ids, transition, start, emission)[2] / len(test_ids)
        uni = unigram_bits(train_ids, test_ids, symbols)
        print(f"{name:28} {uni:8.3f} {hmm:8.3f} {bigram_bits(train_ids, test_ids, symbols):11.3f} {uni - hmm:13.3f}",
              flush=True)


if __name__ == "__main__":
    main()
