#!/usr/bin/env python3
"""Spoken multi-syllable strings of 1200–1400 (爲甚麼, 做麼个, 這箇 …) against long Voynich words (user 2026-12-23: loans are
marked by hand until such strings are checked). Each phrase is read in every old variety and matched syllable by syllable
(sound_similarity, geometric mean over the syllables; o/qo prefixes stripped and weighed by their confidence).
Control: random phrases of the same length drawn from the most frequent characters of the old texts.
usage: PYTHONPATH=. python3 phrase_strings.py   (writes phrase_strings.out)"""
import math
import random
import re
from collections import Counter
from pathlib import Path

from freq_candidates import VARIETY_NAMES, setup
from homonyms import glyphs
from read_aloud import O_SOUND, certain_syllables, is_foreign
from sound_similarity import prefix_confidence, similarity
from voynich_corpus import tokens

# colloquial (Song/Yuan vernacular) and southern forms; classical 如何/何處 as a baseline of written phrases
PHRASES = {
    "why": ["爲甚麼", "做甚麼", "做麼个", "爲甚物", "爲啥", "點解", "爲乜"],
    "what / who": ["甚麼", "甚物", "麼个", "乜嘢", "甚麼人", "甚人", "啥人"],
    "how": ["怎麼", "怎生", "怎地", "如何", "恁地", "這般", "那般"],
    "this / that / one": ["這箇", "那箇", "一箇", "這裡", "那裡", "甚處", "何處"],
    "verbs and particles": ["不曾", "不得", "不是", "便是", "只是", "卻是", "沒有", "無有", "曉得", "知道", "不知"],
    "people and things": ["自家", "我們", "你們", "先生", "師父", "東西", "多少", "幾多", "一般", "一樣"],
}
OLD_VARIETIES = "NWTCKn"  # Old Mandarin left out: it lost the stop endings (user 2026-12-23)
GOOD = .6  # a word matches a phrase from this mean similarity
SHOWN = 3
CONTROL_POOL = 1500  # most frequent characters in the old texts
CONTROLS = 200  # random phrases per length
SEED = 1
OUT = Path(__file__).with_suffix(".out")


def readings(split):
    """(syllables, confidence): without prefixes, and with the o prefix kept as the syllable ᴵ (一 yi, user 2026-12-23: yige ~ oky)"""
    stripped = tuple(s.strip("·") for s in split if s != O_SOUND and not s.startswith("("))
    kept = tuple(s.strip("·") for s in split if not s.startswith("("))
    return {(stripped, prefix_confidence(split)), (kept, prefix_confidence([s for s in split if s != O_SOUND]))}


def by_length():
    """syllable count → [(word, count, syllables, confidence)] over every reading of every word"""
    counts = Counter(t.word for t in tokens() if re.fullmatch("[a-z]+", t.word) and not is_foreign(t.word))
    grouped = {}
    for word, n in counts.items():
        for core, confidence in readings([s for _, s in certain_syllables(word)]):
            if len(core) >= 2:
                grouped.setdefault(len(core), []).append((word, n, core, confidence))
    return grouped


def phrase_score(phrase, core, confidence, sounds):
    """best variety and its geometric-mean similarity; varieties lacking a character are skipped"""
    best = (0, "")
    for variety in OLD_VARIETIES:
        if all(variety in sounds.get(c, {}) for c in phrase):
            fit = math.prod(similarity(s, variety, *sounds[c][variety]) for s, c in zip(core, phrase)) ** (1 / len(phrase))
            best = max(best, (confidence * fit, variety))
    return best


def matches(phrase, grouped, sounds):
    best = {}
    for word, n, core, confidence in grouped.get(len(phrase), []):
        fit, variety = phrase_score(phrase, core, confidence, sounds)
        if fit >= GOOD and fit > best.get(word, (0,))[0]:
            best[word] = (fit, n, word, variety, core)
    return sorted(best.values(), reverse=True)


def matched_tokens(found):
    return sum(n for _, n, *_ in found)


def control(length, pool, grouped, sounds, rng):
    return sorted(matched_tokens(matches("".join(rng.sample(pool, length)), grouped, sounds)) for _ in range(CONTROLS))


def main():
    _, sounds, _, _, _, old_counts = setup()
    grouped = by_length()
    rng = random.Random(SEED)
    pool = [c for c, _ in old_counts.most_common() if sum(v in sounds.get(c, {}) for v in OLD_VARIETIES) == len(OLD_VARIETIES)][:CONTROL_POOL]
    lengths = {len(p) for group in PHRASES.values() for p in group}
    controls = {n: control(n, pool, grouped, sounds, rng) for n in sorted(lengths)}
    lines = [__doc__.split("\n")[0], f"match: mean similarity ≥ {GOOD}; tokens = Voynich tokens of matching words; "
             f"percentile = share of {CONTROLS} random phrases of the same length (from the {CONTROL_POOL} most frequent old characters) "
             "that match fewer tokens. Varieties: " + ", ".join(f"{v} {VARIETY_NAMES[v]}" for v in OLD_VARIETIES), ""]
    for n, values in controls.items():
        lines.append(f"control, {n} syllables: median {values[len(values) // 2]} tokens, 90th percentile {values[int(.9 * len(values))]}")
    missing = Counter()
    for topic, group in PHRASES.items():
        lines += ["", f"## {topic}", f"{'phrase':8} {'tokens':>6} {'pct':>4}  best words (EVA glyphs, our reading, similarity, variety, count)"]
        for phrase in group:
            lacking = [c for c in phrase if not any(v in sounds.get(c, {}) for v in OLD_VARIETIES)]
            if lacking:
                missing.update(lacking)
                lines.append(f"{phrase:8}   —  no old reading for {''.join(lacking)}")
                continue
            found = matches(phrase, grouped, sounds)
            tokens_matched = matched_tokens(found)
            percentile = sum(v < tokens_matched for v in controls[len(phrase)]) / CONTROLS
            best = "; ".join(f"{w} {glyphs(w)} {'·'.join(core)} {fit:.2f} {v} ×{n}" for fit, n, w, v, core in found[:SHOWN])
            lines.append(f"{phrase:8} {tokens_matched:6} {percentile:4.0%}  {best}")
    if missing:
        lines += ["", "characters no old table reads: " + " ".join(missing)]
    OUT.write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
