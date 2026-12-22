#!/usr/bin/env python3
"""Frequencies cannot tell the gallows k 󿐢, t 󿐣, p 󿐡, f 󿐠 apart (onset_permutations.py). Can meaning?

For each of the 24 assignments of the four gallows (benched forms follow their plain gallows) to the stop classes
K T P F, each expected Chinese word is spelled in Voynich: onset sign = the gallows given its initial's class,
coda = its final's class (ng → dy/g, n → iin/in, i → y, m → m, else open); one-syllable words only.
Score = mean log2 enrichment of those words in the section where the word is expected (sky, herbal, bio).
The list below is fixed before looking: everyday words of each topic whose Mandarin initial is a stop
(breathy key: k = g/k/j/zh/z, t = d/t, p = b/p, f = f).

usage: PYTHONPATH=. python3 stop_permutations.py"""
import itertools
import math
import re
from collections import Counter, defaultdict

from entropy_languages import unihan
from read_aloud import syllables
from sound_classes import strip_tones
from voynich_corpus import tokens

GALLOWS = {"k": ("ckh", "k"), "t": ("cth", "t"), "p": ("cph", "p"), "f": ("cfh", "f")}
CLASSES = ["K", "T", "P", "F"]
INITIAL_CLASS = [("zh", "K"), ("ch", None), ("sh", None), ("g", "K"), ("k", "K"), ("j", "K"), ("z", "K"),
                 ("d", "T"), ("t", "T"), ("b", "P"), ("p", "P"), ("f", "F")]
SECTIONS = {"sky": {"A", "Z", "C"}, "herbal": {"H", "P"}, "bio": {"B"}}
EXPECTED = {
    "sky": "天斗東宮光北度極道",  # heaven, Dipper, east, palace/house, light, north, degree, pole, path (黃道 ecliptic)
    "herbal": "根莖皮苦甘毒治主枝節子",  # root, stem, bark, bitter, sweet, poison, treats, governs, branch, node, seed
    "bio": "腹胎體骨肚頭膽胞",  # belly, womb/foetus, body, bone, belly, head, gall, womb
}
PREFIX = re.compile(r"^(qo|q|o)")
VOYNICH_CODAS = [("dy", "NG"), ("g", "NG"), ("in", "N"), ("m", "M"), ("y", "I")]  # else open
MIN_TOKENS = 5


def chinese_spelling(character):
    """(stop class, coda class) of the character's first Mandarin reading, or None if it has no stop initial"""
    reading = strip_tones(unihan("kMandarin")[character].split()[0])
    cls = next((c for spelling, c in INITIAL_CLASS if reading.startswith(spelling)), None)
    if not cls:
        return None
    coda = "NG" if reading.endswith("ng") else "N" if reading.endswith("n") else "I" if reading.endswith("i") and \
        len(reading) > 2 else "M" if reading.endswith("m") else "open"
    return cls, coda


def voynich_spelling(word):
    """(gallows letter, coda class) of a one-syllable word, or None"""
    rest = PREFIX.sub("", word)
    gallows = next((g for g, signs in GALLOWS.items() if rest.startswith(signs)), None)
    if not gallows or syllables(word) != 1:
        return None
    return gallows, next((c for ending, c in VOYNICH_CODAS if word.endswith(ending)), "open")


def main():
    counts, section_tokens, total = defaultdict(Counter), Counter(), 0
    for t in tokens():
        section = next((s for s, kinds in SECTIONS.items() if t.I in kinds), None)
        total += 1
        section_tokens[section] += 1
        if spelling := voynich_spelling(t.word):
            counts[spelling][section] += 1
    base = {s: section_tokens[s] / total for s in SECTIONS}
    expected = [(c, section, chinese_spelling(c)) for section, chars in EXPECTED.items() for c in chars]
    expected = [e for e in expected if e[2]]
    print(f"section base shares: " + " ".join(f"{s} {v:.1%}" for s, v in base.items()))
    print("expected words: " + " ".join(f"{c}({s[0]} {sp[0]}{sp[1]})" for c, s, sp in expected))
    results = []
    for perm in itertools.permutations(GALLOWS):
        sign_of = dict(zip(CLASSES, perm))
        scores, rows = [], []
        for character, section, (cls, coda) in expected:
            row = counts[(sign_of[cls], coda)]
            n = sum(row.values())
            if n < MIN_TOKENS:
                continue
            enrichment = (row[section] + 0.5) / (n + 1) / base[section]
            scores.append(math.log2(enrichment))
            rows.append(f"{character} {sign_of[cls]}+{coda} {row[section]}/{n} ×{enrichment:.2f}")
        results.append((sum(scores) / len(scores), perm, rows))
    results.sort(reverse=True)
    print("\nrank  score  K T P F")
    for rank, (score, perm, rows) in enumerate(results, 1):
        marker = "  ← current" if perm == tuple(GALLOWS) else ""
        print(f"{rank:4}  {score:+.3f}  {' '.join(perm)}{marker}")
    for score, perm, rows in [results[0]] + [r for r in results if r[1] == tuple(GALLOWS)]:
        print(f"\n{' '.join(f'{c}={g}' for c, g in zip(CLASSES, perm))}: " + " · ".join(rows))


if __name__ == "__main__":
    main()
