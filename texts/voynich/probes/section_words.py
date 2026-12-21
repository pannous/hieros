#!/usr/bin/env python3
"""Chinese words that belong to one section (花 hua, 菜 cai in the herbal; 星 xing, 青 qing in the sky pages)
read backwards through our mapping: does the Voynich syllable of that sound shape gather in its section?
A character's shape = (onset class, coda class) in any of four varieties, with wiggle on both sides:
onset classes that our mapping may confuse count as one, codas match loosely (entering-tone stops ≈ -l/-r or open).
The 'vowel' level also asks the EVA nucleus to fit the character's vowel through the adopted vowel map.
Statistic: plant words' herbal/sky log-ratio minus sky words' herbal/sky log-ratio; null = the two lists shuffled,
so a section's own sound habits (shedy in the bio pages, ch- in the herbal) cancel out."""
import math
import random
import re
import sys
from collections import Counter

from entropy_languages import unihan
from sound_classes import MERGED_CLASSES, VARIETIES, eva_syllable
from voynich_corpus import tokens

SEED = 1
PERMUTATIONS = 20_000
SMOOTHING = 0.5  # added to both hit counts of a log-ratio
SECTION_GROUPS = {"herbal": {"H", "P"}, "sky": {"A", "Z", "C", "S"}}  # illustration type: H herbal, P pharma …
VARIETY_NAMES = ["Mandarin", "Cantonese", "Sino-Vietnamese", "Tang (Late MC)"]
WORDS = {
    "herbal": "花 菜 草 葉 根 莖 藥 樹 木 果 實 苗 香 枝 籽 茶 蔘 汁 油 種",
    "sky": "星 青 天 月 日 年 春 夏 秋 冬 宿 辰 時 光 雲 風 陰 陽 北 南 東 西 斗 夜",
}
ONSET_WIGGLE = [{"P", "F"}, {"L", "R"}, {"TS", "S"}, {"NG", "0"}, {"T"}, {"N"}, {"K"}, {"M"}]
CODA_WIGGLE = {"NG": {"NG", "y"}, "N": {"N"}, "M": {"M", "N"}, "open": {"open", "y"},
               "P": {"T/L/R", "open"}, "T": {"T/L/R", "open"}, "K": {"T/L/R", "open"}, "T/L/R": {"T/L/R"}}
# Chinese main vowel → EVA nuclei it may be spelled with (adopted map a=a, o=oi, e=ə/u, ee=e/i, eo=o, plus wiggle)
VOWEL_WIGGLE = [(r"ɿ|^∅$", {"∅", "e"}), (r"a", {"a", "o"}), (r"[oɔ]", {"eo", "o", "e"}), (r"[uʊü]", {"e", "eo"}),
                (r"[eəɛʌɤ]", {"e", "ee", "o"}), (r"[iɪy]", {"ee", "e", "∅"})]


def onset_group(cls):
    cls = MERGED_CLASSES.get(cls, cls)
    return frozenset(next(g for g in ONSET_WIGGLE if cls in g))


def nuclei(chinese_nucleus):
    return next((eva for pattern, eva in VOWEL_WIGGLE if re.search(pattern, chinese_nucleus)), {"a", "o", "e", "ee"})


def shapes(character, with_vowel):
    """EVA (onset group, nucleus or None, coda) shapes a character may be spelled with, over all varieties"""
    out = set()
    for name, field, parse in VARIETIES:
        reading = unihan(field).get(character)
        if name not in VARIETY_NAMES or not reading or not (classes := parse(reading.split()[0])):
            continue
        onset, nucleus, coda = classes
        for eva_coda in CODA_WIGGLE.get(coda, {coda}):
            for eva_nucleus in (nuclei(nucleus or "∅") if with_vowel else {None}):
                out.add((onset_group(onset), eva_nucleus, eva_coda))
    return out


def eva_shape(syllable, with_vowel):
    onset, nucleus, coda, _ = syllable
    return onset_group(onset), nucleus if with_vowel else None, coda


def section_counts(with_vowel):
    counts = {group: Counter() for group in SECTION_GROUPS}
    for t in tokens():
        group = next((g for g, codes in SECTION_GROUPS.items() if t.I in codes), None)
        if group and (syllable := eva_syllable(t.word)):
            counts[group][eva_shape(syllable, with_vowel)] += 1
    return counts


def log_ratio(character, counts, totals, with_vowel):
    hits = {g: sum(counts[g][s] for s in shapes(character, with_vowel)) for g in counts}
    return math.log(((hits["herbal"] + SMOOTHING) / totals["herbal"]) / ((hits["sky"] + SMOOTHING) / totals["sky"])), hits


def contrast(ratios, herbal_words):
    herbal = [ratios[c] for c in herbal_words]
    sky = [r for c, r in ratios.items() if c not in herbal_words]
    return sum(herbal) / len(herbal) - sum(sky) / len(sky)


def run(with_vowel, rng, focus):
    counts = section_counts(with_vowel)
    totals = {g: sum(c.values()) for g, c in counts.items()}
    words = {g: w.split() for g, w in WORDS.items()}
    ratios, hits = {}, {}
    for character in words["herbal"] + words["sky"]:
        ratios[character], hits[character] = log_ratio(character, counts, totals, with_vowel)
    observed = contrast(ratios, set(words["herbal"]))
    pool = list(ratios)
    null = []
    for _ in range(PERMUTATIONS):
        rng.shuffle(pool)
        null.append(contrast(ratios, set(pool[:len(words["herbal"])])))
    p = sum(n >= observed for n in null) / len(null)
    print(f"\n## level: onset + coda{' + vowel' if with_vowel else ''}   (single-syllable tokens: herbal "
          f"{totals['herbal']}, sky {totals['sky']})")
    for group in words:
        print(f"  {group} words, herbal/sky log-ratio (+ = herbal-leaning), hits herbal:sky")
        print("   " + "  ".join(f"{c}{ratios[c]:+.2f}({hits[c]['herbal']}:{hits[c]['sky']})" for c in words[group]))
    print(f"  contrast herbal words − sky words {observed:+.3f}   null sd {sd(null):.3f}   p {p:.4f}")
    for character in focus:
        wanted = shapes(character, with_vowel)
        spelled = Counter(t.word for t in tokens() if eva_syllable(t.word))
        examples = [w for w, _ in spelled.most_common() if eva_shape(eva_syllable(w), with_vowel) in wanted][:8]
        print(f"  {character} {ratios[character]:+.2f}  spelled e.g. {' '.join(examples)}")


def sd(values):
    mean = sum(values) / len(values)
    return math.sqrt(sum((v - mean) ** 2 for v in values) / len(values))


def main():
    focus = sys.argv[1:] or ["花", "菜", "青", "星"]
    rng = random.Random(SEED)
    for with_vowel in (False, True):
        run(with_vowel, rng, focus)


if __name__ == "__main__":
    main()
