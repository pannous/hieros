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

Segmentations (--segment): letters = one unit per sign or sound letter, '#' between words; syllables (user
2026-12-22: use what we already know) = every language cut into syllables of onset + rime with '#' after each:
Voynich words by our reading (o-/qo-/q- before an onset is the article, a word of its own; edy/eedy/ody/aiin/ain/g
and dy after a consonant are one rhyme; ch after a consonant aspirates it; final y/l/r/m/iin/d are codas), Chinese
as initial + final, function characters (之 其 而 以 於 也 者 的 了 是) as one unit each, the slot the article o-
can take; alphabetic texts as consonants + vowels-with-following-consonants. Every model and solved text keeps the
same number of units, the smallest model inventory (Mandarin syllables: 56), the rest pooled: a run with Arabic al-
split off and 200 units each favoured Arabic by its article twin and its large inventory (user 2026-12-22).

whole (user 2026-12-22: "o keedy two syllables as yesterday") = the syllables above, each one unit (o-, keedy → k=uaŋ),
mapped onto whole syllables of the language, word breaks dropped (Chinese has none): a verbose spelling, several
signs to one sound, becomes visible to the key.
  Does not work: even with the rank start and the abjads left out, every disguised Chinese text picks Tang
  (key_fit_whole.out); 300 units are too many for this key search. hidden_characters.py takes this question instead.

usage: PYTHONPATH=. python3 key_fit.py [--segment letters|syllables|whole] [--seed N] [--chinese novels|technical] [--sloppy 0.15]"""
import argparse
import random
import re
import unicodedata
from collections import Counter
from multiprocessing import Pool

import numpy as np

from chinese_varieties import CORE, european_ear, readings as dialect_readings, respelled
from entropy_languages import CHINESE, DATA, LATIN, body, han, unihan
from read_aloud import ASPIRATION, CODAS, ONSETS, PREFIXES, UNITS, VARIANT_SIGNS, WORD_INITIAL_ONLY, with_rhyme
from voynich_corpus import tokens

SEED = 1
RESTARTS = {"letters": 20, "syllables": 20, "whole": 8}  # whole syllables: ~3 s a restart
MODEL_UNITS = 150_000  # training text of each language model
CIPHER_UNITS = 60_000  # each half of a disguised calibration text
BOUNDARY = "#"
INTERPOLATION = 0.7  # weight of the longer context in the trigram model, the rest backs off
# Chinese (model texts, calibration texts) by genre; technical: zh.wikisource 黃帝內經 / 傷寒論 + 神農本草經 (user 2026-12-22:
# a herbal or medical text may not score well against novels)
CHINESE_GENRES = {"novels": ([CHINESE["西遊記"]], [CHINESE["紅樓夢"]]),
                  "technical": (["neijing.txt"], ["shanghan.txt", "bencao.txt"])}
DIGRAPHS = ["ngh", "ng", "zh", "ch", "sh", "gw", "kw", "kh", "ph", "th", "tr", "nh", "gh", "tsh", "ts", "dz"]
VARIETIES = {"Mandarin": "kMandarin", "Cantonese": "kCantonese", "Sino-Korean": "kKorean",
             "Sino-Vietnamese": "kVietnamese", "Tang": "kTang", "Old Mandarin": "old",
             **CORE}  # Min, Wu and Hakka always (user 2026-12-22)
OLD_MANDARIN = "old"  # 14th-c. approximation (user 2026-12-22): Mandarin, with -n back to -m where Tang has -m
# (Zhongyuan Yinyun keeps -m, has lost -p -t -k)
ALPHABETS = {"Latin": "a-z", "Arabic": "\u0621-\u064a", "Hebrew": "\u05d0-\u05ea"}
HEBREW_FINALS = str.maketrans("ךםןףץ", "כמנפצ")
TEXTS = {"Arabic": "arabic.txt", "Hebrew": "hebrew.txt"}
RIME_MARK = "="  # rime units are told apart from onset units (coda d ≠ onset d)
ARTICLE_MARK = "-"
VOWEL_LETTERS = {"Latin": "aeiouy", "Arabic": "اويىأإآة", "Hebrew": "אוי"}
PARTICLES = set("之其而以於也者的了是")  # Chinese function characters: one unit each, the slot for o-
CHINESE_INITIAL = re.compile(r"(?:y(?=[aeiou]))?[^aeiouy]*")  # y is an initial only before a vowel at the start
MIN_UNIT_COUNT = 5  # rarer units of a solved text are pooled into one, so the key is not fitted to noise
MAX_UNITS = 200  # first cap on each model inventory (Arabic syllables: 2,838 kinds); then all are cut to the smallest
WHOLE_UNITS = 300  # cap for whole syllables: 92 % of Voynich syllables, 98 % Mandarin, 52–64 % of the abjads
MIN_COVERAGE = 0.8  # a language whose capped units cover less of its text is left out (its pooled unit swallowed the
                    # keys: a first whole-syllable run matched every Chinese text to Hebrew)
RARE = "?"
SHOWN_KEY_UNITS = 60  # most frequent Voynich units printed with their key


def bare(reading):
    """a romanized reading without tones, digits or marks"""
    plain = "".join(c for c in unicodedata.normalize("NFD", reading.lower()) if not unicodedata.combining(c))
    return re.sub(r"[^a-z]", "", plain.replace("đ", "d").replace("ŋ", "ng"))


def sound_letters(syllable):
    return re.findall("|".join(DIGRAPHS) + "|.", syllable)


def onset_rime(onset, rime):
    """one syllable as units: onset, rime (either may be empty), break"""
    return ([onset] if onset else []) + ([RIME_MARK + rime] if rime else []) + [BOUNDARY]


def chinese_syllable(syllable, segment):
    if segment == "letters":
        return sound_letters(syllable) + [BOUNDARY]
    initial = CHINESE_INITIAL.match(syllable).group()
    return onset_rime(initial, syllable[len(initial):]) if len(initial) < len(syllable) else onset_rime("", syllable)


def alphabetic_word(word, language, segment):
    if segment == "letters":
        return list(word) + [BOUNDARY]
    units = []
    vowels = VOWEL_LETTERS[language]
    for onset, rime in re.findall(f"([^{vowels}]*)([{vowels}]+[^{vowels}]*$|[{vowels}]+|$)", word):
        if onset or rime:
            units += onset_rime(onset, rime)
    return units


def voynich_word(word, segment):
    """units of a Voynich word: signs, or syllables cut by our reading (read_aloud.read)"""
    units = UNITS.findall(word)
    if segment == "letters":
        return units + [BOUNDARY]
    units = with_rhyme(units)
    out = []
    if len(units) > 2 and units[0] in PREFIXES and units[1] in ONSETS:
        out, units = [units[0] + ARTICLE_MARK, BOUNDARY], units[1:]
    syllables = []
    for i, unit in enumerate(units):
        last = i == len(units) - 1
        if unit == ASPIRATION and syllables and syllables[-1][0] and not syllables[-1][1]:
            syllables[-1][0] += ASPIRATION
        elif unit in ONSETS and not (last and unit in CODAS and syllables) and (i == 0 or unit not in WORD_INITIAL_ONLY):
            syllables.append([unit, ""])
        else:
            if not syllables:
                syllables.append(["", ""])
            syllables[-1][1] += unit.removeprefix(RIME_MARK)
    return out + [u for onset, rime in syllables for u in onset_rime(onset, rime)]


def variety_readings(field):
    if field in CORE.values():
        return {c: european_ear(s) for c, s in dialect_readings(field).items()}
    if field != OLD_MANDARIN:
        return unihan(field)
    tang = unihan("kTang")
    readings = {c: bare(r) for c, r in unihan("kMandarin").items()}
    return {c: r[:-1] + "m" if r.endswith("n") and bare(tang.get(c, "")).endswith("m") else r
            for c, r in readings.items()}


def chinese_stream(files, field, segment):
    readings = variety_readings(field)
    stream = []
    for character in "".join(han(name) for name in files):
        if segment == "syllables" and character in PARTICLES:
            stream += [character + ARTICLE_MARK, BOUNDARY]
        elif character in readings and (syllable := bare(readings[character])):
            stream += chinese_syllable(syllable, segment)
        if len(stream) > MODEL_UNITS + 2 * CIPHER_UNITS:
            break
    return stream


def alphabetic_stream(language, segment):
    text = DATA.joinpath(TEXTS[language]).read_text() if language in TEXTS else body(LATIN)
    text = text.lower().translate(HEBREW_FINALS)
    words = re.findall(f"[{ALPHABETS[language]}]+", text)
    return [unit for word in words for unit in alphabetic_word(word, language, segment)]


def language_streams(segment, genre="novels"):
    """language → (model text, calibration text): Chinese from two novels, the others from two halves of one text"""
    streams = {}
    for name, field in VARIETIES.items():
        model_files, cipher_files = CHINESE_GENRES[genre]
        streams[name] = (chinese_stream(model_files, field, segment)[:MODEL_UNITS],
                         chinese_stream(cipher_files, field, segment)[:2 * CIPHER_UNITS])
    for name in ALPHABETS:
        stream = alphabetic_stream(name, segment)
        half = len(stream) // 2
        streams[name] = (stream[:min(half, MODEL_UNITS)], stream[half:half + 2 * CIPHER_UNITS])
    return streams


def sloppy_stream(stream, rate, rng):
    """the units between two breaks are one word; every word misspelled at the given rate"""
    words = [[]]
    for unit in stream:
        if unit == BOUNDARY:
            words.append([])
        else:
            words[-1].append(unit)
    return [unit for word in respelled([w for w in words if w], rate, rng) for unit in (*word, BOUNDARY)]


def voynich_halves(segment):
    """units of the odd pages and of the even pages"""
    halves, pages = ([], []), {}
    for t in tokens():
        word = t.word.translate(VARIANT_SIGNS)
        if re.fullmatch(r"[a-z]+", word):
            half = pages.setdefault(t.folio, len(pages) % 2)
            halves[half].extend(voynich_word(word, segment))
    return halves


class Model:
    """interpolated letter-trigram model over a language's sound letters"""

    def __init__(self, stream, max_units=MAX_UNITS):
        stream, = pooled(stream, max_units=max_units)
        self.letters = sorted(set(stream))
        self.index = {u: i for i, u in enumerate(self.letters)}
        size = len(self.letters)
        ids = np.array([self.index[u] for u in stream])
        c1 = np.bincount(ids, minlength=size).astype(float)
        c2 = np.zeros((size, size))
        np.add.at(c2, (ids[:-1], ids[1:]), 1)
        c3 = np.zeros((size, size, size))
        np.add.at(c3, (ids[:-2], ids[1:-1], ids[2:]), 1)
        self.frequency = c1
        p1 = (c1 + 0.5) / (c1.sum() + 0.5 * size)
        row2 = c2.sum(axis=1, keepdims=True)
        p2 = INTERPOLATION * np.divide(c2, row2, out=np.zeros_like(c2), where=row2 > 0) + (1 - INTERPOLATION) * p1
        p2 = np.where(row2 > 0, p2, p1)
        row3 = c3.sum(axis=2, keepdims=True)
        p3 = INTERPOLATION * np.divide(c3, row3, out=np.zeros_like(c3), where=row3 > 0) + (1 - INTERPOLATION) * p2[None]
        self.log_p = np.log2(np.where(row3 > 0, p3, np.broadcast_to(p2[None], p3.shape))).astype(np.float32)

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


def whole_syllables(stream):
    """one unit per syllable: the units between breaks joined"""
    syllables, current = [], ""
    for unit in stream:
        if unit == BOUNDARY:
            syllables.append(current)
            current = ""
        else:
            current += unit
    return syllables


def rank_key(model, unit_counts):
    """the n-th most frequent unit → the n-th most frequent letter (the rare tail shares the last letter)"""
    letters = np.argsort(-model.frequency)
    key = np.empty(len(unit_counts), dtype=int)
    key[np.argsort(-unit_counts)] = letters[np.minimum(np.arange(len(unit_counts)), len(letters) - 1)]
    return key


def fit_key(model, train, units, rng, restarts):
    """best many-to-one key on the training trigrams: from random starts, each unit in turn takes the letter that
    lowers the score most (all letters weighed at once), until no unit moves; boundary fixed"""
    boundary = units.index(BOUNDARY) if BOUNDARY in units else None
    a, b, c, counts = train
    unit_counts = np.bincount(c, weights=counts, minlength=len(units)) + 0.1
    total, letters = counts.sum(), np.arange(len(model.letters))[:, None]
    involved = [np.flatnonzero((a == u) | (b == u) | (c == u)) for u in range(len(units))]
    x_log_x = lambda t: t * np.log2(np.maximum(t, 1e-12))
    best_key, best_bits = None, float("inf")
    for restart in range(restarts):
        key = rank_key(model, unit_counts) if restart == 0 else np.array([rng.randrange(len(model.letters)) for _ in units])
        if boundary is not None:
            key[boundary] = model.index[BOUNDARY]
        moved = True
        while moved:
            moved = False
            for unit in rng.sample(range(len(units)), len(units)):
                if unit == boundary:
                    continue
                rows = involved[unit]
                ka, kb, kc = (np.where(x[rows] == unit, letters, key[x[rows]]) for x in (a, b, c))
                model_bits = -(counts[rows] * model.log_p[ka, kb, kc]).sum(axis=1) / total
                # emission bits = (Σ_letters T log T − Σ_units n log n) / N; only the totals of the letters change
                rest = np.bincount(key, weights=unit_counts, minlength=len(model.letters))
                rest[key[unit]] -= unit_counts[unit]
                emission = (x_log_x(rest + unit_counts[unit]) - x_log_x(rest)) / unit_counts.sum()
                choice = int(np.argmin(model_bits + emission))
                if choice != key[unit] and (model_bits + emission)[choice] < (model_bits + emission)[key[unit]] - 1e-12:
                    key[unit], moved = choice, True
        bits = model.bits(train, key) + emission_bits(key, unit_counts - 0.1)
        if bits < best_bits:
            best_key, best_bits = key.copy(), bits
    return best_key


def pooled(*streams, max_units=MAX_UNITS):
    """units rarer than MIN_UNIT_COUNT, or beyond the max_units most frequent, become one unit"""
    counts = sum((Counter(stream) for stream in streams), Counter())
    kept = {u for u, n in counts.most_common(max_units - 1) if n >= MIN_UNIT_COUNT} | {BOUNDARY}
    return [[u if u in kept else RARE for u in stream] for stream in streams]


def solve(model, train_stream, test_stream, rng, restarts):
    train_stream, test_stream = pooled(train_stream, test_stream, max_units=len(model.letters))
    units = sorted(set(train_stream) | set(test_stream))
    train, test = trigram_types(train_stream, units), trigram_types(test_stream, units)
    key = fit_key(model, train, units, rng, restarts)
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


def solve_all(task):
    """one language model against every text; a process of its own"""
    name, model_text, equal, sources, seed, restarts = task
    model, rng = Model(model_text, equal), random.Random(f"{seed} {name}")
    return name, {source: solve(model, *halves, rng, restarts) for source, halves in sources.items()}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--segment", choices=list(RESTARTS), default="syllables")
    parser.add_argument("--seed", type=int, default=SEED, help="another seed shows how far the optimizer wanders")
    parser.add_argument("--chinese", choices=list(CHINESE_GENRES), default="novels")
    parser.add_argument("--sloppy", type=float, default=0, help="share of misspelled sounds in all model and calibration texts")
    parser.add_argument("--restarts", type=int, help="random starts of the key search")
    parser.add_argument("--workers", type=int, default=6)
    args = parser.parse_args()
    segment, restarts = args.segment, args.restarts or RESTARTS[args.segment]
    rng = random.Random(args.seed)
    cut = "syllables" if segment == "whole" else segment
    streams = language_streams(cut, args.chinese)
    if args.sloppy:
        streams = {name: tuple(sloppy_stream(text, args.sloppy, rng) for text in pair) for name, pair in streams.items()}
    voynich = voynich_halves(cut)
    if segment == "whole":
        streams = {name: tuple(map(whole_syllables, pair)) for name, pair in streams.items()}
        voynich = tuple(map(whole_syllables, voynich))
    cap = WHOLE_UNITS if segment == "whole" else MAX_UNITS
    covered = lambda stream: 1 - pooled(stream, max_units=cap)[0].count(RARE) / len(stream)
    left_out = [name for name, (model_text, _) in streams.items() if covered(model_text) < MIN_COVERAGE]
    streams = {name: pair for name, pair in streams.items() if name not in left_out}
    if left_out:
        print(f"left out, under {MIN_COVERAGE:.0%} of the text in {cap} units: {', '.join(left_out)}")
    equal = min(len(set(pooled(model_text, max_units=cap)[0])) for model_text, _ in streams.values())
    sources = {"VOYNICH": voynich}
    for name, (_, calibration) in streams.items():
        hidden = disguised(calibration, rng)
        sources[name] = (hidden[:len(hidden) // 2], hidden[len(hidden) // 2:])  # short texts (Hebrew syllables) too
    names = list(streams)
    print(f"segmentation: {segment}, Chinese texts: {args.chinese}, misspelled: {args.sloppy:.0%}; {equal} units per language model and solved text, the rest pooled")
    bits, keys = {}, {}
    tasks = [(name, streams[name][0], equal, sources, args.seed, restarts) for name in names]
    with Pool(args.workers) as pool:
        for name, solved in pool.imap_unordered(solve_all, tasks):
            for source, result in solved.items():
                bits[(source, name)], keys[(source, name)] = result
    print("held-out bits per unit (rows: text solved, columns: language model; lower = models the text better; * = best)")
    print(f"{'':16}" + "".join(f"{n[:10]:>11}" for n in names))
    for source in sources:
        row = [bits[(source, name)] for name in names]
        print(f"{source:16}" + "".join(f"{v:10.3f}{'*' if v == min(row) else ' '}" for v in row))
    shown = [u for u, _ in Counter(voynich[0] + voynich[1]).most_common(SHOWN_KEY_UNITS)]
    for name in names:
        key = keys[("VOYNICH", name)]
        print(f"\nVOYNICH key under {name}: " + " ".join(f"{u}={key.get(u, RARE)}" for u in shown))


if __name__ == "__main__":
    main()
