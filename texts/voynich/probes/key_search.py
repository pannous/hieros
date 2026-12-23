#!/usr/bin/env python3
"""Free fit of our key against the sequence test (user 2026-12-23: "Free-fit the key", after the Dunhuang letter spellings
showed no sequence signal): which relabelling of our onset, vowel, coda and ending classes makes the Voynich syllable stream
follow the old texts best?
A key = a rewrite of our syllable sounds part by part (onset K → t, vowel e → a, ending ʳ → ˡ …). Under a key each character
of the old texts goes to the Voynich syllable whose rewritten sound fits it best (freq_candidates.character_classes logic), a
bigram model is trained on those texts (half A, sequence_fit.Model logic) and scores Voynich bigrams along lines (gain = bits
saved by the previous syllable). Greedy hill climbing over single part changes on one half of the Voynich lines; the other half
scores the found key.
Controls: the same search on the Voynich stream with syllables shuffled within each line (what the search finds in noise), and
a calibration: half B of the old texts written as Hakka, read through a random wrong key, which the search must repair.
usage: PYTHONPATH=. python3 key_search.py   (writes key_search.out; about half an hour)"""
import random
import sys
from pathlib import Path

import numpy as np

from freq_candidates import VARIETY_NAMES, character_classes, setup, voynich_classes
from read_aloud import O_SOUND
from sequence_fit import MIN_CLASS_COUNT, CONTEXT_PRIOR, encoded, noisy, text_runs, voynich_lines
from sound_similarity import ENDING_MARKS, OUR_ONSETS, VOWEL_CLASSES, ours, similarity

VARIETIES = "DKnT"  # Tang is background only (a reconstruction)
CALIBRATION_VARIETY = "K"
WRONG_KEY_MOVES = 3  # random part changes the calibration's wrong key makes
SHUFFLED_STREAMS = 4
MAX_ROUNDS = 10
MIN_IMPROVEMENT = 1e-4  # bits per syllable
BLOCK_LINES = 40  # Voynich lines alternate between the fit and the test half in blocks of about a page
SEED = 7
OUT = Path(__file__).with_suffix(".out")
CODA_SPELLING = {"ŋ": "ng", "n": "n", "m": "m", "": ""}
MARKS = {v: k for k, v in ENDING_MARKS.items() if k != "ᵗ"} | {None: ""}
VOWEL_TARGETS = [v for v in VOWEL_CLASSES if v not in (O_SOUND, "")]


def pieces(sound):
    """our sound → {onset, pre, vowel, rest, coda, ending} so that a part can be swapped and the sound rebuilt; None if unparsed"""
    parsed = ours(sound)
    if not parsed:
        return None
    onset, medial, vowel, glide, coda, _, rhyme = parsed
    marked = ENDING_MARKS.get(sound.strip("·")[-1:])
    if vowel == "∅":  # syllabic ŋ: only onset and ending can change
        core = sound.strip("·").replace("ː", "")[:len(sound.strip("·").replace("ː", "")) - (1 if marked else 0)]
        return {"onset": onset, "pre": core[len(onset):], "vowel": "", "rest": "", "coda": "", "ending": marked, "frozen": True}
    body = rhyme[:len(rhyme) - len(CODA_SPELLING[coda])]
    pre = body[:1] if medial not in ("free", "none") else ""
    return {"onset": onset, "pre": pre, "vowel": vowel, "rest": body[len(pre) + len(vowel):], "coda": coda,
            "ending": marked, "frozen": False}


def rebuilt(p):
    return p["onset"] + p["pre"] + p["vowel"] + p["rest"] + CODA_SPELLING[p["coda"]] + MARKS[p["ending"]]


def rewrite(sound, key):
    """our sound under a key {(part, original): replacement}"""
    p = pieces(sound)
    if p is None:
        return sound
    for part in ("onset", "vowel", "coda", "ending"):
        if part != "onset" and part != "ending" and p["frozen"]:
            continue
        p[part] = key.get((part, p[part]), p[part])
    new = rebuilt(p)
    return new if ours(new) else sound


def moves(vocabulary):
    """every single part change: (part, original, replacement)"""
    parsed = [p for p in map(pieces, vocabulary) if p]
    targets = {"onset": OUR_ONSETS, "vowel": VOWEL_TARGETS, "coda": list(CODA_SPELLING), "ending": list(MARKS)}
    found = []
    for part, options in targets.items():
        present = {p[part] for p in parsed if not (p["frozen"] and part in ("vowel", "coda"))}
        if part == "vowel":
            present &= set(VOWEL_TARGETS)
        found += [(part, a, b) for a in present for b in options if a != b]
    return found


class Fitter:
    """one variety: the old texts as reading indices, so that a key only costs an argmax and two bincounts"""

    def __init__(self, variety, sounds, characters, ordered, half_a):
        self.variety, self.ordered = variety, ordered
        chars = [c for c in characters if variety in sounds.get(c, {})]
        self.readings = sorted({sounds[c][variety] for c in chars}, key=str)
        index = {r: i for i, r in enumerate(self.readings)}
        self.reading_of = {c: index[sounds[c][variety]] for c in chars}
        runs = encoded(half_a, self.reading_of)
        self.uni = np.array([r for run in runs for r in run])
        self.pa = np.array([a for run in runs for a in run[:-1]])
        self.pb = np.array([b for run in runs for b in run[1:]])
        self.vectors = {}
        self.size = len(ordered)

    def vector(self, sound):
        if sound not in self.vectors:
            self.vectors[sound] = np.array([similarity(sound, self.variety, *r) for r in self.readings])
        return self.vectors[sound]

    def best(self, key):
        """reading index → our syllable index under the key (ties to the more frequent syllable, as in sequence_fit)"""
        return np.argmax(np.stack([self.vector(rewrite(s, key)) for s in self.ordered]), axis=0)

    def model(self, best):
        size = self.size
        unigrams = np.bincount(best[self.uni], minlength=size)
        pairs = np.bincount(best[self.pa] * size + best[self.pb], minlength=size * size).reshape(size, size)
        unigram = (unigrams + 1) / (unigrams.sum() + size)
        bigram = (pairs + CONTEXT_PRIOR * unigram[None, :]) / (pairs.sum(axis=1, keepdims=True) + CONTEXT_PRIOR)
        return np.log2(bigram / unigram[None, :])

    def gain(self, key, streams):
        bits = self.model(self.best(key))
        return [float(bits[a, b].mean()) for a, b in streams]


def pair_arrays(runs, position):
    a = [position[x] for run in runs for x in run[:-1]]
    b = [position[y] for run in runs for y in run[1:]]
    return np.array(a), np.array(b)


def voynich_runs(vocabulary, shuffle_rng=None):
    """syllable runs along each line (a foreign or unreadable word breaks a run), lines split into the fit and test halves;
    with a generator the syllables of each line are shuffled over the line's slots"""
    halves = ([], [])
    for n, words in enumerate(voynich_lines(vocabulary)):
        runs, run = [], []
        for syllables in words:
            if syllables is None:
                runs.append(run)
                run = []
            else:
                run += syllables
        runs.append(run)
        if shuffle_rng:
            pool = [s for r in runs for s in r]
            shuffle_rng.shuffle(pool)
            it = iter(pool)
            runs = [[next(it) for _ in r] for r in runs]
        halves[(n // BLOCK_LINES) % 2].extend(r for r in runs if len(r) > 1)
    return halves


def search(fitter, fit, test, start, candidates, log):
    """greedy: apply the single change that most raises the fit-half gain, until none helps"""
    key = dict(start)
    current = fitter.gain(key, [fit])[0]
    history = [("start", current, fitter.gain(key, [test])[0])]
    for _ in range(MAX_ROUNDS):
        scored = []
        for part, a, b in candidates:
            trial = key | {(part, a): b}
            scored.append((fitter.gain(trial, [fit])[0], (part, a, b)))
        value, (part, a, b) = max(scored)
        if value - current < MIN_IMPROVEMENT:
            break
        key[(part, a)] = b
        current = value
        history.append((f"{part} {a or '∅'} → {b or '∅'}", value, fitter.gain(key, [test])[0]))
        print(f"  {log}: {history[-1][0]} fit {value:+.4f} test {history[-1][2]:+.4f}", file=sys.stderr, flush=True)
    return key, history


def main():
    _, sounds, _, _, _, old_counts = setup()
    counts = voynich_classes()
    vocabulary = {s for s, n in counts.items() if n >= MIN_CLASS_COUNT}
    ordered = sorted(vocabulary, key=lambda s: -counts[s])
    position = {s: i for i, s in enumerate(ordered)}
    candidates = moves(vocabulary)
    half_a, half_b = text_runs()
    rng = random.Random(SEED)
    real = [pair_arrays(h, position) for h in voynich_runs(vocabulary)]
    shuffled = [[pair_arrays(h, position) for h in voynich_runs(vocabulary, rng)] for _ in range(SHUFFLED_STREAMS)]
    lines = [__doc__.split("\n")[0], f"vocabulary {len(vocabulary)} syllables, {len(candidates)} single part changes; Voynich bigrams: "
             f"fit half {len(real[0][0])}, test half {len(real[1][0])}", "",
             "gain = bits per syllable saved by the previous syllable under the variety's bigram model; Δ = after search − before (identity key)", ""]
    table = [f"{'stream':40} | {'fit before':>10} | {'fit after':>9} | {'test before':>11} | {'test after':>10} | {'test Δ':>7}"]
    report = []
    for v in VARIETIES:
        fitter = Fitter(v, sounds, set(old_counts), ordered, half_a)
        key, history = search(fitter, *real, {}, candidates, VARIETY_NAMES[v])
        controls = [search(fitter, *s, {}, candidates, f"{v} shuffled {i}")[1] for i, s in enumerate(shuffled)]
        deltas = [h[-1][2] - h[0][2] for h in controls]
        mean = sum(deltas) / len(deltas)
        spread = (sum((d - mean) ** 2 for d in deltas) / len(deltas)) ** .5 or 1e-9
        delta = history[-1][2] - history[0][2]
        table.append(f"{VARIETY_NAMES[v]:40} | {history[0][1]:+10.4f} | {history[-1][1]:+9.4f} | {history[0][2]:+11.4f} | {history[-1][2]:+10.4f} | {delta:+7.4f}")
        for i, h in enumerate(controls):
            table.append(f"{'  shuffled within lines ' + str(i + 1):40} | {h[0][1]:+10.4f} | {h[-1][1]:+9.4f} | {h[0][2]:+11.4f} | {h[-1][2]:+10.4f} | {h[-1][2] - h[0][2]:+7.4f}")
        table.append(f"{'  z of test Δ against the shuffled':40} | {(delta - mean) / spread:+.1f}")
        report += [f"## {VARIETY_NAMES[v]}: changes found (fit gain, test gain)"] + [f"  {name}: {f:+.4f} {t:+.4f}" for name, f, t in history] + [""]
        OUT.write_text("\n".join(lines + table + [""] + report) + "\n")
    # calibration: Hakka text, wrong key; can the search repair it?
    fitter = Fitter(CALIBRATION_VARIETY, sounds, set(old_counts), ordered, half_a)
    true_map = character_classes(CALIBRATION_VARIETY, sounds, set(old_counts), ordered)
    fake_runs = encoded(half_b, true_map)
    length = len(real[0][0]) + len(real[1][0])
    fake = noisy(fake_runs, 0, ordered, [1] * len(ordered), rng, length)
    fake_halves = [pair_arrays(fake[0::2], position), pair_arrays(fake[1::2], position)]
    wrong = dict(((part, a), b) for part, a, b in rng.sample(candidates, WRONG_KEY_MOVES))
    key, history = search(fitter, *fake_halves, wrong, candidates, "calibration")
    truth = fitter.gain({}, fake_halves)
    table.append(f"{'calibration: Hakka text, wrong key':40} | {history[0][1]:+10.4f} | {history[-1][1]:+9.4f} | {history[0][2]:+11.4f} | {history[-1][2]:+10.4f} | {history[-1][2] - history[0][2]:+7.4f}")
    table.append(f"{'  under the true key':40} | {truth[0]:+10.4f} | {'':9} | {truth[1]:+11.4f} |")
    report += ["## calibration: wrong key " + ", ".join(f"{p} {a or '∅'} → {b or '∅'}" for (p, a), b in wrong.items())]
    report += [f"  {name}: {f:+.4f} {t:+.4f}" for name, f, t in history]
    OUT.write_text("\n".join(lines + table + [""] + report) + "\n")
    print(OUT.read_text())


if __name__ == "__main__":
    main()
