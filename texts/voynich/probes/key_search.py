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
--dialect (v2, user 2026-12-23: "create our own theory of a now lost dialect"): the key stays fixed and the dialect is searched.
A lost dialect = the original letter spellings (Dunhuang Tibetan letters, else Old Uyghur letters, else Late Tang 中唐) plus
sound changes: many-to-one rules on their onsets, medials, nuclei, codas and endings. The score is the gain OVER SHUFFLED
READINGS (the same rules on characters whose readings are shuffled), so merging classes no longer pays. v3: the shuffles are
drawn afresh every round and a rule must also raise the raw gain, so the search cannot win by lowering one fixed baseline.
Controls: the Voynich with syllables shuffled within lines (12 runs, for a z), a text written through a random wrong dialect
(its planted rules must be recovered), and half B of the old texts written as Hakka.
usage: PYTHONPATH=. python3 key_search.py [--dialect]   (writes key_search.out; about half an hour each)"""
import multiprocessing
import random
import sys
from pathlib import Path

import numpy as np

from chinese_varieties import HISTORICAL, readings
from freq_candidates import VARIETY_NAMES, character_classes, plain, setup, voynich_classes
from read_aloud import O_SOUND
from sequence_fit import DEFAULT_GENRE, MIN_CLASS_COUNT, CONTEXT_PRIOR, encoded, noisy, text_runs, voynich_lines
from sound_similarity import ENDING_MARKS, ENDING_NAMES, OUR_ONSETS, VOWEL_CLASSES, ours, similarity, theirs

VARIETIES = "DKnT"  # Tang is background only (a reconstruction)
CALIBRATION_VARIETY = "K"
WRONG_KEY_MOVES = 3  # random part changes the calibration's wrong key makes
SHUFFLED_STREAMS = 4
MAX_ROUNDS = 10
MIN_IMPROVEMENT = 1e-4  # bits per syllable
BLOCK_LINES = 40  # Voynich lines alternate between the fit and the test half in blocks of about a page
SEED = 7
OUT = Path(__file__).with_suffix(".out")
DIALECT_FLAG = "--dialect"
DIALECT_HEADER = "# v3: a lost dialect against fresh shuffled readings each round; the raw gain must rise too"
DIALECT_SHUFFLED_STREAMS = 12  # shuffled-line controls, enough for a z
SOURCES = ("D", "U", "Late Tang")  # first spelling found wins: original letters before the reconstruction
SOURCE_VARIETY = "D"  # the variety label passed to similarity (no southern onset extras)
DIALECT_PARTS = ("onset", "medial", "nucleus", "coda", "stop")
MIN_VALUE_SHARE = .002  # a source value must cover this share of the text's characters to get its own rule
READING_SHUFFLES = 3  # drawn afresh every round, so no rule can be tuned to one permutation
TEST_READING_SHUFFLES = 10  # a separate fixed set, used only to report the test score
DIALECT_ROUNDS = 20
WRONG_DIALECT_MOVES = 6
MEDIAL_SPELLING = {"": "", "i": "j", "u": "w", "y": "jw"}
CODA_LETTERS = {"~": "nn", "i": "j", "u": "w"}  # glide codas as consonants, so "kui" does not read as k-u-i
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


def source_parts(sounds):
    """character → (onset, medial, nucleus, coda, stopped) from the first source that spells it, and the reading string"""
    late_tang = {c: plain(r, "T") for c, r in readings(HISTORICAL["Late Tang"]).items()}
    found = {}
    for c in set(sounds) | set(late_tang):
        reading = next((sounds[c][v] for v in SOURCES[:2] if v in sounds.get(c, {})), late_tang.get(c))
        if reading:
            found[c] = (*theirs(reading[0]), reading[1]), reading[0]
    return found


def spelled(parts):
    onset, medial, nucleus, coda, _ = parts
    return onset + MEDIAL_SPELLING[medial] + nucleus + CODA_LETTERS.get(coda, coda)


class DialectFitter:
    """the old texts' characters as indices of their source spelling; a dialect maps each source part value to another"""

    def __init__(self, source, ordered, half_a, rng):
        self.ordered, self.size = ordered, len(ordered)
        chars = sorted(source)
        self.tuples = sorted({parts for parts, _ in source.values()}, key=str)
        index = {p: i for i, p in enumerate(self.tuples)}
        self.original = {parts: reading for parts, reading in source.values()}
        char_index = {c: i for i, c in enumerate(chars)}
        runs = encoded(half_a, char_index)
        self.uni = np.array([x for run in runs for x in run])
        self.pa = np.array([a for run in runs for a in run[:-1]])
        self.pb = np.array([b for run in runs for b in run[1:]])
        real = np.array([index[source[c][0]] for c in chars])
        self.real = real
        self.test_shuffles = self.shuffles(rng, TEST_READING_SHUFFLES)
        mass = np.bincount(real[self.uni], minlength=len(self.tuples))
        self.values = {}
        for k, part in enumerate(DIALECT_PARTS):
            share = {}
            for t, m in zip(self.tuples, mass):
                share[t[k]] = share.get(t[k], 0) + m
            total = sum(share.values())
            self.values[part] = sorted((v for v, m in share.items() if m / total >= MIN_VALUE_SHARE), key=str)
        self.vectors = {}
        self.best = np.array([self.best_for(t, {}) for t in self.tuples])

    def transformed(self, parts, rules):
        return tuple(rules.get((part, v), v) for part, v in zip(DIALECT_PARTS, parts))

    def best_for(self, parts, rules):
        new = self.transformed(parts, rules)
        if new not in self.vectors:
            reading = self.original.get(new) or spelled(new)
            self.vectors[new] = int(np.argmax([similarity(s, SOURCE_VARIETY, reading, new[4]) for s in self.ordered]))
        return self.vectors[new]

    def best_under(self, rules, changed=None):
        """best syllable per source tuple; only tuples holding the changed (part, value) are recomputed"""
        if changed is None:
            return np.array([self.best_for(t, rules) for t in self.tuples])
        k, value = DIALECT_PARTS.index(changed[0]), changed[1]
        best = self.base.copy()
        for i, t in enumerate(self.tuples):
            if t[k] == value:
                best[i] = self.best_for(t, rules)
        return best

    def gains(self, syllable, streams):
        """the bigram model of the text read as `syllable`, evaluated only at the streams' pairs (bits per syllable)"""
        size = self.size
        unigrams = np.bincount(syllable[self.uni], minlength=size)
        pairs = np.bincount(syllable[self.pa] * size + syllable[self.pb], minlength=size * size)
        rows = np.bincount(syllable[self.pa], minlength=size)
        unigram = (unigrams + 1) / (unigrams.sum() + size)
        return [float(np.log2((pairs[a * size + b] + CONTEXT_PRIOR * unigram[b]) / ((rows[a] + CONTEXT_PRIOR) * unigram[b])).mean())
                for a, b in streams]

    def shuffles(self, rng, count):
        return [rng.permutation(self.real) for _ in range(count)]

    def scores(self, best, streams, shuffles):
        """per stream: (gain under the real readings, mean gain under the shuffled readings)"""
        real = self.gains(best[self.real], streams)
        shuffled = [self.gains(best[p], streams) for p in shuffles]
        return [(real[s], sum(g[s] for g in shuffled) / max(len(shuffles), 1)) for s in range(len(streams))]

    def moves(self, rules):
        return [(part, a, b) for part in DIALECT_PARTS for a in self.values[part] for b in self.values[part]
                if b != rules.get((part, a), a)]


def dialect_search(fitter, fit, test, start, log, rng):
    """greedy over single rules on the fit half: a rule must raise the gain over this round's fresh shuffled readings
    and the raw gain as well"""
    rules = dict(start)
    fitter.base = fitter.best_under(rules)
    (real, _), = fitter.scores(fitter.base, [fit], [])
    (test_real, test_base), = fitter.scores(fitter.base, [test], fitter.test_shuffles)
    history = [("start", float("nan"), test_real - test_base, test_real)]
    for _ in range(DIALECT_ROUNDS):
        shuffles = fitter.shuffles(rng, READING_SHUFFLES)
        (_, base), = fitter.scores(fitter.base, [fit], shuffles)
        current, scored = real - base, []
        for part, a, b in fitter.moves(rules):
            trial = rules | {(part, a): b}
            (r, s), = fitter.scores(fitter.best_under(trial, (part, a)), [fit], shuffles)
            if r - real >= MIN_IMPROVEMENT:
                scored.append((r - s, r, (part, a, b)))
        if not scored:
            break
        value, raw, (part, a, b) = max(scored)
        if value - current < MIN_IMPROVEMENT:
            break
        rules[(part, a)] = b
        fitter.base = fitter.best_under(rules)
        real = raw
        (test_real, test_base), = fitter.scores(fitter.base, [test], fitter.test_shuffles)
        shown = (lambda v: ENDING_NAMES[v]) if part == "stop" else (lambda v: v or "∅")
        history.append((f"{part} {shown(a)} → {shown(b)}", value, test_real - test_base, test_real))
        print(f"  {log}: {history[-1][0]} fit {value:+.4f} test {history[-1][2]:+.4f}", file=sys.stderr, flush=True)
    return rules, history


SHARED = None  # (fitter, streams), set before the worker processes fork


def stream_search(index):
    fitter, streams = SHARED
    name, (fit, test) = streams[index]
    return dialect_search(fitter, fit, test, {}, name, np.random.default_rng(SEED + index))


def dialect_main():
    _, sounds, _, _, _, _ = setup()
    counts = voynich_classes()
    vocabulary = {s for s, n in counts.items() if n >= MIN_CLASS_COUNT}
    ordered = sorted(vocabulary, key=lambda s: -counts[s])
    position = {s: i for i, s in enumerate(ordered)}
    source = source_parts(sounds)
    half_a, half_b = text_runs(DEFAULT_GENRE)
    rng = random.Random(SEED)
    fitter = DialectFitter(source, ordered, half_a, np.random.default_rng(SEED))
    real = [pair_arrays(h, position) for h in voynich_runs(vocabulary)]
    shuffled = [[pair_arrays(h, position) for h in voynich_runs(vocabulary, rng)] for _ in range(DIALECT_SHUFFLED_STREAMS)]
    length = len(real[0][0]) + len(real[1][0])
    chars = sorted(source)

    def fake_halves(mapping):
        runs = noisy(encoded(half_b, mapping), 0, ordered, [1] * len(ordered), rng, length)
        return [pair_arrays(runs[0::2], position), pair_arrays(runs[1::2], position)]

    wrong = {}
    while len(wrong) < WRONG_DIALECT_MOVES:
        part, a, b = rng.choice(fitter.moves(wrong))
        if (part, a) not in wrong and part != "stop":
            wrong[(part, a)] = b
    fitter.base = fitter.best_under(wrong)
    wrong_map = {c: ordered[fitter.base[fitter.tuples.index(source[c][0])]] for c in chars}
    hakka_map = character_classes("K", sounds, set(chars), ordered)
    streams = [("Voynich", real)] + [(f"Voynich shuffled within lines {i + 1}", s) for i, s in enumerate(shuffled)]
    streams += [("calibration: text through a wrong dialect", fake_halves(wrong_map)), ("calibration: text as Hakka", fake_halves(hakka_map))]
    lines = [DIALECT_HEADER, f"source spellings: {len(source)} characters (Dunhuang letters, else Uyghur letters, else Late Tang); "
             f"{len(fitter.tuples)} distinct spellings; rule values per part: " + ", ".join(f"{p} {len(v)}" for p, v in fitter.values.items()),
             f"test score = gain under the real readings − mean gain under {TEST_READING_SHUFFLES} fixed shuffled readings on the test half "
             "(bits per syllable); raw = gain under the real readings alone", "",
             f"{'stream':44} | {'rules':>5} | {'test before':>11} | {'test after':>10} | {'test Δ':>7} | {'raw before':>10} | {'raw after':>9}"]
    global SHARED
    SHARED = fitter, streams
    with multiprocessing.get_context("fork").Pool(min(len(streams), multiprocessing.cpu_count())) as pool:
        results = pool.map(stream_search, range(len(streams)))
    report, deltas = [], []
    for (name, _), (rules, history) in zip(streams, results):
        delta = history[-1][2] - history[0][2]
        deltas.append(delta)
        lines.append(f"{name:44} | {len(rules):5} | {history[0][2]:+11.4f} | {history[-1][2]:+10.4f} | {delta:+7.4f} | "
                     f"{history[0][3]:+10.4f} | {history[-1][3]:+9.4f}")
        report += [f"## {name}: rules found (fit score over this round's shuffles, test score, raw test gain)"]
        if name.startswith("calibration: text through"):
            found = [f"{p} {a or '∅'} → {b or '∅'}" for (p, a), b in wrong.items() if rules.get((p, a)) == b]
            report += ["  wrong dialect used: " + ", ".join(f"{p} {a or '∅'} → {b or '∅'}" for (p, a), b in wrong.items()),
                       f"  recovered: {len(found)} of {len(wrong)}: " + ", ".join(found)]
        report += [f"  {n}: {f:+.4f} {t:+.4f} {r:+.4f}" for n, f, t, r in history] + [""]
    controls = deltas[1:1 + DIALECT_SHUFFLED_STREAMS]
    mean = sum(controls) / len(controls)
    spread = (sum((d - mean) ** 2 for d in controls) / (len(controls) - 1)) ** .5
    lines.append(f"Voynich test Δ {deltas[0]:+.4f} vs shuffled-line controls {mean:+.4f} ± {spread:.4f} (max {max(controls):+.4f}): "
                 f"margin {deltas[0] - mean:+.4f}, z {(deltas[0] - mean) / spread:+.1f}, rank {1 + sum(c >= deltas[0] for c in controls)} of {len(controls) + 1}")
    old = OUT.read_text().split(DIALECT_HEADER)[0].rstrip() if OUT.exists() else ""
    OUT.write_text(old + "\n\n" + "\n".join(lines + [""] + report) + "\n")
    print(OUT.read_text().split(DIALECT_HEADER)[1])


def main():
    if DIALECT_FLAG in sys.argv[1:]:
        return dialect_main()
    _, sounds, _, _, _, old_counts = setup()
    counts = voynich_classes()
    vocabulary = {s for s, n in counts.items() if n >= MIN_CLASS_COUNT}
    ordered = sorted(vocabulary, key=lambda s: -counts[s])
    position = {s: i for i, s in enumerate(ordered)}
    candidates = moves(vocabulary)
    half_a, half_b = text_runs(DEFAULT_GENRE)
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
