#!/usr/bin/env python3
"""Calibrated sequence test (user 2026-12-23: "Sequence test", after the inventory test proved blind): do Voynich syllable
sequences follow the character sequences of the old texts read through our key?
Each old variety writes the old texts with our key (freq_candidates.character_classes: character → our best syllable). A bigram
model trained on that stream (half A of the text runs) scores the Voynich syllable stream: gain = bits per syllable saved by the
previous syllable (unigram cross-entropy − bigram cross-entropy). Negative control: readings shuffled across characters.
Positive control: half B of the old texts written as Hakka, with 0/30/60/90 % of the syllables replaced by random Voynich
syllables, scored the same way and cut to the length of the Voynich stream.
--genre=medical|medical_novel|buddhist|dharani|verse|all picks the training texts (user 2026-12-23: the grammar looks formulaic and parallel,
Dunhuang and Uyghur Chinese was mostly Buddhist); other genres write sequence_fit.<genre>.out
usage: PYTHONPATH=. python3 sequence_fit.py [--genre=buddhist]   (writes sequence_fit.out)"""
import math
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

from bath_homophones import TEXTS
from entropy_languages import HAN, body
from freq_candidates import MEDICAL_TEXTS, OLD_TEXTS, TESTED_NAMES, character_classes, setup, voynich_classes
from read_aloud import O_SOUND, is_foreign, syllable_split
from sound_similarity import ours
from voynich_corpus import tokens

OLD_VARIETIES = "NnWTCKDUSJZL"  # Old Mandarin left out: it lost the stop endings (user 2026-12-23)
POSITIVE_VARIETY = "K"
NOISE = (0, .3, .6, .9)
MIN_CLASS_COUNT = 3  # our syllables rarer than this in the Voynich are left out of the vocabulary
CONTEXT_PRIOR = 5  # bigram counts are pulled toward the unigram by this many pseudo-observations
SHUFFLES = 20  # z from fewer shuffles was unstable
SEED = 3
SHOWN_PAIRS = 10
OUT = Path(__file__).with_suffix(".out")
GENRE_FLAG = "--genre="
DEFAULT_GENRE = "medical"
LOCAL_GENRES = {DEFAULT_GENRE: MEDICAL_TEXTS, "medical_novel": OLD_TEXTS}  # "medical" held the novel 西遊記 too until 2026-12-29
DOWNLOADED = Path(__file__).parent / "data" / "buddhist"  # zh.wikisource raw pages, fetched by data/buddhist/fetch.py
GENRES = {"buddhist": ["heart", "diamond", "amitabha"], "dharani": ["dabei", "lengyan", "wangsheng", "zhunti", "xiaozai"],
          "verse": ["qianziwen", "shijing", "lisao", "jiuge"]}
GENRES["all"] = [*GENRES["buddhist"], *GENRES["dharani"], *GENRES["verse"]]
GENRES |= {"Tang poems": ["tangshi"], "star song": ["butiange"]}
WIKI_MARKUP = re.compile(r"\{\{[^{}]*\}\}|<ref[^>]*/>|<ref[^>]*>.*?</ref>|<[^>]+>|\[\[(?:Category|File|Image|Author):[^\]]*\]\]", re.S)
VARIANT = re.compile(r"\{\{另\|([^|{}]*)\|[^{}]*\}\}")  # {{另|逑|仇}}: keep the main reading
SCRIPT_VARIANT = re.compile(r"-\{(?:[^{}]*zh-hant:([^;{}]*)[^{}]*|([^{}:;]*))\}-")  # -{zh-hans:后; zh-hant:後}- → 後
VERSE = re.compile(r"<poem>(.*?)</poem>|^:(?!《)([^\n]*)", re.S | re.M)  # poem blocks and ':' verse lines, not the commentaries around them


def voynich_lines(vocabulary):
    """per line: [[syllables of one word], …]; a foreign or unreadable word breaks the line"""
    lines = defaultdict(list)
    for t in tokens():
        if not t.locus.startswith("P"):
            continue
        key = (t.folio, t.line)
        readable = re.fullmatch("[a-z]+", t.word) and not is_foreign(t.word)
        syllables = [s.strip("·") for _, s in syllable_split(t.word) if s != O_SOUND and not s.startswith("(") and ours(s)] if readable else []
        if not syllables or any(s not in vocabulary for s in syllables):
            lines[key].append(None)
        else:
            lines[key].append(syllables)
    return lines.values()


def voynich_streams(vocabulary, stir=None):
    """(bigrams inside words, bigrams along the line across word breaks); stir = a random generator that shuffles the words of each line"""
    inside, running = [], []
    for words in voynich_lines(vocabulary):
        if stir:
            stir.shuffle(words)
        run = []
        for syllables in words:
            if syllables is None:
                running.extend(zip(run, run[1:]))
                run = []
                continue
            inside.extend(zip(syllables, syllables[1:]))
            run += syllables
        running.extend(zip(run, run[1:]))
    return inside, running


def genre_text(genre):
    if genre in LOCAL_GENRES:
        return "\n".join(body(TEXTS[name]) for name in LOCAL_GENRES[genre])
    pages = []
    for name in GENRES[genre]:
        text = (DOWNLOADED / f"{name}.raw").read_text()
        text = SCRIPT_VARIANT.sub(lambda m: m.group(1) or m.group(2) or "", VARIANT.sub(r"\1", text))
        text = "\n".join(block or line for block, line in VERSE.findall(text)) or text
        while WIKI_MARKUP.search(text):  # nested templates come off from the inside out
            text = WIKI_MARKUP.sub(" ", text)
        pages.append(text)
    return "\n".join(pages)


def text_runs(genre):
    """runs of Han characters from the genre's texts, split into halves A and B by alternating runs"""
    runs = HAN.findall(genre_text(genre))
    return runs[::2], runs[1::2]


def encoded(runs, mapping):
    """runs written with our key; a character without a reading breaks the run"""
    out = []
    for run in runs:
        current = []
        for c in run:
            if c in mapping:
                current.append(mapping[c])
            elif current:
                out.append(current)
                current = []
        if current:
            out.append(current)
    return out


def bigrams(runs):
    return [pair for run in runs for pair in zip(run, run[1:])]


class Model:
    def __init__(self, runs, vocabulary):
        self.unigrams = Counter(s for run in runs for s in run)
        self.pairs = Counter(bigrams(runs))
        self.firsts = Counter(a for a, _ in self.pairs.elements())
        self.total, self.size = self.unigrams.total(), len(vocabulary)

    def unigram(self, s):
        return (self.unigrams[s] + 1) / (self.total + self.size)

    def bigram(self, a, b):
        return (self.pairs[a, b] + CONTEXT_PRIOR * self.unigram(b)) / (self.firsts[a] + CONTEXT_PRIOR)

    def gain(self, pairs):
        """bits per syllable the previous syllable saves"""
        return sum(math.log2(self.bigram(a, b) / self.unigram(b)) for a, b in pairs) / len(pairs)


def shuffled(mapping, rng):
    values = list(mapping.values())
    rng.shuffle(values)
    return dict(zip(mapping, values))


def noisy(runs, noise, pool, weights, rng, length):
    """runs with a share `noise` of syllables replaced by random Voynich syllables, cut to `length` bigrams"""
    out, count = [], 0
    for run in runs:
        out.append([rng.choices(pool, weights)[0] if rng.random() < noise else s for s in run])
        count += len(run) - 1
        if count >= length:
            break
    return out


def main():
    genre = next((a[len(GENRE_FLAG):] for a in sys.argv[1:] if a.startswith(GENRE_FLAG)), DEFAULT_GENRE)
    _, sounds, _, _, _, _ = setup()
    counts = voynich_classes()
    vocabulary = {s for s, n in counts.items() if n >= MIN_CLASS_COUNT}
    pool, weights = list(vocabulary), [counts[s] for s in vocabulary]
    inside, running = voynich_streams(vocabulary)
    half_a, half_b = text_runs(genre)
    characters = {c for run in half_a + half_b for c in run} & set(sounds)
    rng = random.Random(SEED)
    ordered = sorted(vocabulary, key=lambda s: -counts[s])  # ties go to the more frequent spelling, the same in every run
    maps = {v: character_classes(v, sounds, characters, ordered) for v in OLD_VARIETIES}
    models = {v: Model(encoded(half_a, m), vocabulary) for v, m in maps.items()}
    controls = {v: [Model(encoded(half_a, shuffled(m, rng)), vocabulary) for _ in range(SHUFFLES)] for v, m in maps.items()}
    positive_runs = encoded(half_b, maps[POSITIVE_VARIETY])
    fakes = {noise: bigrams(noisy(positive_runs, noise, pool, weights, rng, len(running))) for noise in NOISE}

    def cell(v, pairs):
        real = models[v].gain(pairs)
        control = [m.gain(pairs) for m in controls[v]]
        mean = sum(control) / len(control)
        spread = (sum((c - mean) ** 2 for c in control) / len(control)) ** .5 or 1e-9
        return f"{real:+.3f} {mean:+.3f} {(real - mean) / spread:+6.1f}"

    lines = [__doc__.split("\n")[0], f"training genre: {genre} ({', '.join(LOCAL_GENRES.get(genre) or GENRES[genre])})", f"vocabulary {len(vocabulary)} syllables; Voynich bigrams: {len(inside)} inside words, {len(running)} along lines; "
             f"models trained on {sum(len(r) for r in half_a)} characters (half A)",
             "cells: gain under the variety's model, mean gain under its shuffled readings, z of the difference (bits per syllable)", "",
             f"{'variety':26} | {'Voynich inside words':^22} | {'Voynich along lines':^22} | " + " | ".join(f"{f'Hakka text, noise {n:.0%}':^22}" for n in NOISE)]
    for v in OLD_VARIETIES:
        lines.append(f"{TESTED_NAMES[v]:26} | {cell(v, inside):^22} | {cell(v, running):^22} | " + " | ".join(f"{cell(v, fakes[n]):^22}" for n in NOISE))
    # which Voynich pairs the best variety predicts most (shown, not tested)
    best = max(OLD_VARIETIES, key=lambda v: models[v].gain(running))
    model = models[best]
    words = Counter(running)
    scored = sorted(words, key=lambda p: -words[p] * math.log2(model.bigram(*p) / model.unigram(p[1])))[:SHOWN_PAIRS]
    lines += ["", f"Voynich syllable pairs the {TESTED_NAMES[best]} model predicts best (count × bits saved):"]
    lines += [f"  {a}·{b} ×{words[a, b]}  {math.log2(model.bigram(a, b) / model.unigram(b)):+.2f} bits" for a, b in scored]
    (OUT if genre == DEFAULT_GENRE else OUT.with_suffix(f".{genre}.out")).write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
