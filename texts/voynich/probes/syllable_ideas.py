#!/usr/bin/env python3
"""Quick tests of loose ideas under the Chinese-syllable reading (each can fail on its own):
A  prefixes (none / o- / qo-) mark tone classes: compare how prefix depends on the coda with how Cantonese tone
   class (level / rising / departing / entering) depends on the coda
B  word repetition (chedy chedy) as often as syllable reduplication in Chinese
C  a Voynich word is one toneless syllable: token coverage of the top types against Mandarin toneless syllables,
   Mandarin toned syllables and characters"""
import math
import re
from collections import Counter

from entropy_languages import CHINESE, han, unihan
from sound_classes import CANTONESE, EVA_CODAS, SAMPLE_CHARACTERS, parts, strip_tones
from voynich_corpus import tokens

# Cantonese tone digit → Middle Chinese tone class (entering = stop coda, decided by the coda instead)
CANTONESE_TONE_CLASS = {"1": "level", "4": "level", "2": "rising", "5": "rising", "3": "departing", "6": "departing"}
STOP_CODAS = {"P", "T/L/R", "K"}
COVERAGE_TOPS = [10, 50, 100, 400, 1000]


def cramers_v(table):
    rows, cols = list(table), sorted({c for r in table.values() for c in r})
    total = sum(sum(r.values()) for r in table.values())
    row_sum = {r: sum(table[r].values()) for r in rows}
    col_sum = {c: sum(table[r][c] for r in rows) for c in cols}
    chi2 = sum((table[r][c] - row_sum[r] * col_sum[c] / total) ** 2 / (row_sum[r] * col_sum[c] / total)
               for r in rows for c in cols if row_sum[r] and col_sum[c])
    return math.sqrt(chi2 / (total * (min(len(rows), len(cols)) - 1)))


def show(title, table, column_order):
    print(f"\n  {title}: Cramér's V {cramers_v(table):.3f}")
    for row, counts in table.items():
        total = sum(counts.values()) or 1
        print(f"    {row:8} n={total:6}  " + "  ".join(f"{c} {100 * counts[c] / total:3.0f}%" for c in column_order))


def eva_prefix(word):
    return "qo-" if word.startswith("qo") else "o-" if word.startswith("o") and len(word) > 2 else "none"


def eva_coda(word):
    return next(c for spelling, c in EVA_CODAS if word.endswith(spelling))


def idea_a(text):
    print("\n## A  prefix as tone mark: prefix by coda (EVA) against tone class by coda (Cantonese)")
    eva = {}
    for t in tokens():
        eva.setdefault(eva_coda(t.word), Counter())[eva_prefix(t.word)] += 1
    show("EVA prefix by coda", eva, ["none", "o-", "qo-"])
    readings, cantonese = unihan("kCantonese"), {}
    for character in text:
        if character in readings and (m := re.match(r"([a-z]+)(\d)", readings[character])):
            _, _, coda = parts(m.group(1), CANTONESE)
            tone = "entering" if coda in STOP_CODAS else CANTONESE_TONE_CLASS[m.group(2)]
            cantonese.setdefault(coda, Counter())[tone] += 1
    show("Cantonese tone class by coda", cantonese, ["level", "rising", "departing", "entering"])
    non_stop = Counter()
    for coda, counts in cantonese.items():
        if coda not in STOP_CODAS:
            non_stop.update(counts)
    total = sum(non_stop.values())
    print("    tone classes of non-stop syllables: " + "  ".join(f"{c} {100 * non_stop[c] / total:.0f}%"
                                                              for c in ["level", "rising", "departing"]))


def repeats(sequence):
    return sum(a == b for a, b in zip(sequence, sequence[1:])) / max(len(sequence) - 1, 1)


def idea_b(text, mandarin_syllables):
    print("\n## B  immediate repetition (same unit twice in a row)")
    lines = {}
    for t in tokens():
        lines.setdefault((t.folio, t.line), []).append(t.word)
    voynich = sum(sum(a == b for a, b in zip(w, w[1:])) for w in lines.values()) / sum(len(w) - 1 for w in lines.values())
    print(f"  Voynich words (within a line) {100 * voynich:.2f}%   Chinese characters {100 * repeats(text):.2f}%   "
          f"Mandarin toneless syllables {100 * repeats(mandarin_syllables):.2f}%")


def coverage(sequence):
    counts = sorted(Counter(sequence).values(), reverse=True)
    total = sum(counts)
    return f"{len(counts):6} types  " + "  ".join(f"top{k} {100 * sum(counts[:k]) / total:3.0f}%" for k in COVERAGE_TOPS)


def idea_c(text, mandarin_syllables, mandarin_toned):
    print("\n## C  token coverage by the most frequent types")
    print(f"  {'Voynich words':26}{coverage([t.word for t in tokens()])}")
    print(f"  {'Mandarin toneless syllables':26}{coverage(mandarin_syllables)}")
    print(f"  {'Mandarin toned syllables':26}{coverage(mandarin_toned)}")
    print(f"  {'Chinese characters':26}{coverage(list(text))}")


def main():
    text = han(CHINESE["西遊記"])[:SAMPLE_CHARACTERS]
    mandarin = unihan("kMandarin")
    toned = [mandarin[c] for c in text if c in mandarin]
    toneless = [strip_tones(r) for r in toned]
    idea_a(text)
    idea_b(text, toneless)
    idea_c(text, toneless, toned)


if __name__ == "__main__":
    main()
