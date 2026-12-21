#!/usr/bin/env python3
"""Where are the plain affricates? ch 󿐌󿐏 is aspiration (alone tsʰ), so z/zh/j (ts tʂ tɕ) have no sign yet.
Compares fine-grained syllable onsets: Voynich (read_aloud units, every syllable, with the sign that follows)
against Mandarin and Cantonese initials of 西遊記, aspirated and plain apart. A sign that is over-represented
by about the share of the plain affricates is the candidate.
Usage: affricate_slots.py"""
import re
from collections import Counter

from voynich_corpus import tokens
from entropy_languages import CHINESE, han, unihan
from read_aloud import CODAS, ONSETS, PREFIXES, UNITS, VARIANT_SIGNS, WORD_INITIAL_ONLY, ASPIRATION, with_rhyme, RHYME_MARK

SAMPLE_CHARACTERS = 200_000
SHOWN = 22
# pinyin / jyutping initial → phonetic category (plain vs aspirated kept apart)
MANDARIN_INITIALS = [("zh", "tʂ"), ("ch", "tʂʰ"), ("sh", "ʂ"), ("z", "ts"), ("c", "tsʰ"), ("j", "tɕ"), ("q", "tɕʰ"),
                     ("x", "ɕ"), ("b", "p"), ("p", "pʰ"), ("d", "t"), ("t", "tʰ"), ("g", "k"), ("k", "kʰ"),
                     ("m", "m"), ("f", "f"), ("n", "n"), ("l", "l"), ("h", "h"), ("r", "r"), ("s", "s"),
                     ("y", "0"), ("w", "0")]
CANTONESE_INITIALS = [("gw", "k"), ("kw", "kʰ"), ("ng", "ŋ"), ("z", "ts"), ("c", "tsʰ"), ("b", "p"), ("p", "pʰ"),
                      ("d", "t"), ("t", "tʰ"), ("g", "k"), ("k", "kʰ"), ("m", "m"), ("f", "f"), ("n", "n"),
                      ("l", "l"), ("h", "h"), ("s", "s"), ("j", "0"), ("w", "0")]
PLAIN_AFFRICATES = {"ts", "tʂ", "tɕ"}


def initial(reading, scheme):
    reading = re.sub(r"[\d\u0300-\u036f]", "", reading.split()[0].lower())
    return next((sound for spelling, sound in scheme if reading.startswith(spelling)), "0")


def chinese_onsets(field, scheme, text):
    readings = unihan(field)
    return Counter(initial(readings[c], scheme) for c in text if c in readings)


def voynich_onsets():
    """onset unit of every syllable, keyed (unit, following unit)"""
    counts = Counter()
    for t in tokens():
        units = with_rhyme(UNITS.findall(t.word.translate(VARIANT_SIGNS)))
        start = 1 if len(units) > 2 and units[0] in PREFIXES and units[1] in ONSETS else 0
        if start == len(units) or units[start] not in ONSETS:
            counts[("∅", "")] += 1
        for i in range(start, len(units)):
            unit = units[i]
            if (i == len(units) - 1 and unit in CODAS) or unit not in ONSETS or (i > start and (unit in WORD_INITIAL_ONLY or (unit == ASPIRATION and units[i - 1] in ONSETS))):
                continue
            following = units[i + 1] if i + 1 < len(units) else "#"
            counts[(unit, "rhyme" if following.startswith(RHYME_MARK) else following)] += 1
    return counts


def shares(counter):
    total = sum(counter.values())
    return {k: n / total for k, n in counter.most_common()}


def main():
    text = han(CHINESE["西遊記"])[:SAMPLE_CHARACTERS]
    for name, field, scheme in [("Mandarin", "kMandarin", MANDARIN_INITIALS), ("Cantonese", "kCantonese", CANTONESE_INITIALS)]:
        s = shares(chinese_onsets(field, scheme, text))
        plain = sum(v for k, v in s.items() if k in PLAIN_AFFRICATES)
        print(f"{name}: plain affricates {plain:.1%} · " + " ".join(f"{k} {v:.1%}" for k, v in s.items()))
    pairs = voynich_onsets()
    by_unit = Counter()
    for (unit, _), n in pairs.items():
        by_unit[unit] += n
    print("\nVoynich syllable onsets: " + " ".join(f"{k} {v:.1%}" for k, v in shares(by_unit).items()))
    total = sum(pairs.values())
    for unit in ["k", "t", "p", "f", "ch", "sh", "s", "d", "l", "r", "ckh", "cth"]:
        row = Counter({f: n for (u, f), n in pairs.items() if u == unit})
        print(f"  {unit:4} {by_unit[unit] / total:5.1%} → " + " ".join(f"{f} {n / by_unit[unit]:.0%}" for f, n in row.most_common(8)))


if __name__ == "__main__":
    main()
