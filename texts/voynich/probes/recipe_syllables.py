#!/usr/bin/env python3
"""Which recipe characters could stand behind our collapsed syllables (user 2026-12-23: "find qian cian jian cuan … Kong … all candidates").
Our classes in pinyin: K = g, j, zh, z (plain); H = h, q, x, ch, c (breathy/aspirated); S/Š = s, sh, x. Counted in the medical texts.
usage: PYTHONPATH=. python3 recipe_syllables.py > recipe_syllables.out"""
from collections import Counter

from bath_homophones import TEXTS
from entropy_languages import DATA, HAN, body
from homonyms import glyphs
from read_aloud import shown

RECIPE_TEXTS = ["傷寒論", "本草", "黃帝內經"]
K, H, S = ["g", "j", "zh", "z"], ["h", "q", "x", "ch", "c"], ["s", "sh", "x"]
# our syllable: (EVA examples, pinyin onsets, pinyin finals)
TARGETS = {"Kian": (["qokaiin", "okaiin", "kaiin"], K, ["ian", "an"]), "Hian": (["chaiin"], H, ["ian", "an"]),
           "Kuan": (["qokain", "okain"], K, ["uan", "an"]), "Huan": (["chain"], H, ["uan"]),
           "Kong": (["qokeody"], K, ["ong", "iong"]), "Hong": (["cheody", "chody"], H, ["ong", "iong"]),
           "KEng": (["qokeedy", "okeedy"], K, ["ing", "eng"]), "Keng": (["qokedy", "okedy"], K, ["eng", "ing"]),
           "HEng": (["cheedy"], H, ["ing", "eng"]), "Heng": (["chedy"], H, ["eng", "ing"]),
           "Sian": (["saiin"], S, ["ian", "an"]), "Suan": (["sain"], S, ["uan", "an"]), "Šeng": (["shedy"], S, ["eng", "ing"]),
           "KEⁿ": (["qokeey", "okeey"], K, ["i", "ie", "ian"]), "HEⁿ": (["cheey"], H, ["i", "ie", "ian"]),
           "KUˡ": (["qokol", "okol"], K, ["u", "uo"]), "HUˡ": (["chol", "chor"], H, ["u", "uo"]),
           "Koˡ": (["okeol", "qokeol"], K, ["e", "o", "uo"]), "Hoˡ": (["cheol", "cheor"], H, ["e", "o", "uo"]),
           "Kaˡ": (["okal", "qokal", "okar", "qokar"], K, ["a", "e", "ia"])}
SHOWN, MIN_PER_10K = 10, 1.0
TONE = str.maketrans("āáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü", "aaaaeeeeiiiioooouuuuvvvvv")


def pinyin():
    out = {}
    for line in (DATA / "Unihan_Readings.txt").read_text().splitlines():
        if "\tkMandarin\t" in line:
            code, _, value = line.split("\t")
            out[chr(int(code[2:], 16))] = value.split()[0].translate(TONE)
    return out


def split(syllable):
    onset = next((o for o in ["zh", "ch", "sh", "b", "p", "m", "f", "d", "t", "n", "l", "g", "k", "h", "j", "q", "x", "r", "z", "c", "s", "y", "w"] if syllable.startswith(o)), "")
    return onset, syllable[len(onset):]


def main():
    reading = pinyin()
    counts = Counter()
    for name in RECIPE_TEXTS:
        counts.update("".join(HAN.findall(body(TEXTS[name]))))
    total = sum(counts.values())
    for ours, (examples, onsets, finals) in TARGETS.items():
        found = [(n, c) for c, n in counts.items() if c in reading and split(reading[c])[0] in onsets and split(reading[c])[1] in finals
                 and 10_000 * n / total >= MIN_PER_10K]
        print(f"\n## {ours}: " + ", ".join(f"{w} {glyphs(w)} {shown(w)}" for w in examples))
        print("  " + "  ".join(f"{c} {reading[c]} {10_000 * n / total:.0f}" for n, c in sorted(found, reverse=True)[:SHOWN]) + "   (per 10,000 characters)")


if __name__ == "__main__":
    main()
