#!/usr/bin/env python3
"""Rare two-syllable Voynich words: predicted characters per syllable, then which pairs are real compounds in the old texts
(user 2026-12-23: frequent words are littered with homonyms, rare ones are our friends).
Each syllable gets its candidates from every old variety; a pair counts when it occurs as a bigram in the old texts.
Control: the same test with second syllables taken from other rare words (shuffled), to see how often hits come by chance.
Refinements (no more, to avoid tuning toward a result): pairs must be collocations (PMI), syllables must have a vowel.
usage: PYTHONPATH=. python3 rare_compounds.py   (writes rare_compounds.out)"""
import math
import random
from collections import Counter
from functools import cache
from pathlib import Path

from freq_candidates import candidates, section_of, setup
from bath_homophones import TEXTS
from entropy_languages import HAN, body
from homonyms import glyphs
from read_aloud import O_SOUND, SYLLABLE_NUCLEUS, is_foreign, read, syllable_split

MIN_COUNT, MAX_COUNT = 2, 9  # rare, but seen more than once (a hapax is too often a misreading)
LISTED_DEPTH = 5  # candidates per syllable and variety in the word listing
SWEEP = (2, 5, 25)  # candidate depths tried against chance
COMPOUND_TEXTS = ["黃帝內經", "傷寒論", "本草"]  # medical only: 西遊記 floods the hits with its own names (大聖 沙僧 悟空)
MIN_BIGRAM = 3  # occurrences in the old texts for a pair to count as a compound
MIN_PMI = 3.0  # refinement: the pair must be a collocation (log2 of observed / expected from its characters), not a chance juxtaposition like 之不
SHUFFLES = 20
SHOWN = 4
OUT = Path(__file__).with_suffix(".out")


def bigrams(texts):
    pairs, singles = Counter(), Counter()
    for name in texts:
        for run in HAN.findall(body(TEXTS[name])):
            pairs.update(run[k:k + 2] for k in range(len(run) - 1))
            singles.update(run)
    return pairs, singles


def main():
    shares, sounds, columns, sections, totals, old_counts = setup()
    old_columns = [c for name, c in columns.items() if c[0] != "M"]
    pairs, singles = bigrams(COMPOUND_TEXTS)
    total = singles.total()

    def collocation(pair):
        return math.log2(pairs[pair] * total / (singles[pair[0]] * singles[pair[1]])) >= MIN_PMI

    @cache
    def ranked_candidates(sound, section):
        return [candidates(sound, section, variety, ranks, sounds, shares) for variety, ranks, _ in old_columns]

    def predicted(sound, section, depth):
        return {c for found in ranked_candidates(sound, section) for c in found[:depth]}

    def rare_words(vowels_only):
        words = []
        for word, where in sections.items():
            if not MIN_COUNT <= where.total() <= MAX_COUNT or is_foreign(word):
                continue
            syllables = [s for _, s in syllable_split(word) if not (s == O_SOUND or s.startswith("("))]
            if len(syllables) == 2 and (not vowels_only or all(SYLLABLE_NUCLEUS.search(s) for s in syllables)):
                words.append((word, section_of(word, sections, totals) or where.most_common(1)[0][0], syllables))
        return words

    def compounds(section, first, second, depth, strict):
        found = [(pairs[a + b], a + b) for a in predicted(first, section, depth) for b in predicted(second, section, depth)
                 if pairs[a + b] >= MIN_BIGRAM and (not strict or collocation(a + b))]
        return sorted(found, reverse=True)

    def hit_rates(words, depth, strict):
        real = sum(1 for _, section, syllables in words if compounds(section, *syllables, depth, strict)) / len(words)
        rng = random.Random(0)
        chance = []
        for _ in range(SHUFFLES):
            seconds = [syllables[1] for _, _, syllables in words]
            rng.shuffle(seconds)
            chance.append(sum(1 for (_, section, syllables), second in zip(words, seconds)
                              if compounds(section, syllables[0], second, depth, strict)) / len(words))
        return real, sum(chance) / len(chance), max(chance)

    settings = {"plain": (False, False), f"collocations (PMI ≥ {MIN_PMI:g})": (False, True),
                "syllables with a vowel": (True, False), "vowel + collocations": (True, True)}
    lines = [f"rare two-syllable words (count {MIN_COUNT}–{MAX_COUNT}); a pair counts when attested ≥{MIN_BIGRAM}× in {' '.join(COMPOUND_TEXTS)}",
             "setting\twords\tcandidates per syllable and variety\treal words with a pair\tshuffled (chance)\tbest shuffle"]
    for name, (vowels_only, strict) in settings.items():
        words = rare_words(vowels_only)
        for depth in SWEEP:
            real, expected, best = hit_rates(words, depth, strict)
            lines.append(f"{name}\t{len(words)}\t{depth}\t{real:.1%}\t{expected:.1%}\t{best:.1%}")
    words = rare_words(True)
    results = [(word, section, compounds(section, *syllables, LISTED_DEPTH, True)) for word, section, syllables in words]
    lines += ["", f"vowel + collocations, {LISTED_DEPTH} candidates per variety", "EVA\tglyphs\treading\tcount\tsection\tcompounds (occurrences in the medical texts)"]
    for word, section, found in sorted(results, key=lambda r: -(r[2][0][0] if r[2] else 0)):
        if found:
            lines.append(f"{word}\t{glyphs(word)}\t{read(word)}\t{sections[word].total()}\t{section}\t"
                         + " / ".join(f"{pair} {n}" for n, pair in found[:SHOWN]))
    OUT.write_text("\n".join(lines) + "\n")
    print("\n".join(lines[:2 + len(settings) * len(SWEEP)]))


if __name__ == "__main__":
    main()
