#!/usr/bin/env python3
"""Where are the plain affricates? ch 󿐌󿐏 is aspiration (alone tsʰ), so z/zh/j (ts tʂ tɕ) have no sign yet.
Compares fine-grained syllable onsets: Voynich (read_aloud units, every syllable, with the sign that follows)
against Mandarin and Cantonese initials of 西遊記, aspirated and plain apart. A sign that is over-represented
by about the share of the plain affricates is the candidate.
Usage: affricate_slots.py"""
import re
import unicodedata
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
# whole onset maps: Voynich sign group → spelled initials of each variety (Unihan romanization, tones stripped)
VOYNICH_GROUPS = {"k": ["k", "ckh"], "t": ["t", "cth"], "p": ["p", "cph", "cfh"], "f": ["f"], "ch": ["ch"],
                  "sh/s": ["sh", "s"], "d": ["d"], "l": ["l"], "r": ["r"], "zero/ŋ": ["∅", "y"]}
SHARED = {"f": ["f"], "d": ["n", "m"], "l": ["l"], "r": ["r"], "zero/ŋ": ["0", "ng", "y", "w"]}
# now = ch is the affricate; breathy = ch is h + aspirated affricates, k takes the plain ones;
# palatal = k also takes j/q/x (user: k 󿐪 = q/x)
ONSET_MAPS = {
    ("kMandarin", "now"): {"k": ["g", "k", "h"], "ch": ["z", "c", "zh", "ch", "j", "q"], "sh/s": ["sh", "x", "s"]},
    ("kMandarin", "breathy"): {"k": ["g", "k", "j", "zh", "z"], "ch": ["h", "q", "ch", "c"], "sh/s": ["sh", "x", "s"]},
    ("kMandarin", "palatal"): {"k": ["g", "k", "h", "j", "q", "x"], "ch": ["zh", "ch", "z", "c"], "sh/s": ["sh", "s"]},
    ("kCantonese", "now"): {"k": ["g", "gw", "k", "kw", "h"], "ch": ["z", "c"], "sh/s": ["s"], "zero/ŋ": ["0", "ng", "j", "w"]},
    ("kCantonese", "breathy"): {"k": ["g", "gw", "k", "kw", "z"], "ch": ["h", "c"], "sh/s": ["s"], "zero/ŋ": ["0", "ng", "j", "w"]},
    ("kKorean", "now"): {"k": ["k", "kh", "h"], "ch": ["c", "ch"], "sh/s": ["s", "ss"]},
    ("kKorean", "breathy"): {"k": ["k", "kh", "c"], "ch": ["h", "ch"], "sh/s": ["s", "ss"]},
}
STOPS = {"kMandarin": {"t": ["d", "t"], "p": ["b", "p"]}, "kCantonese": {"t": ["d", "t"], "p": ["b", "p"]},
         "kKorean": {"t": ["t", "th"], "p": ["p", "ph"]}}


def spelled_initials(field, text):
    readings = unihan(field)
    counts = Counter()
    for c in text:
        if c in readings:
            plain = "".join(x for x in unicodedata.normalize("NFD", readings[c]) if not unicodedata.combining(x))
            counts[re.match(r"[^aeiouyəɛɔæɑɨʉɯ\d]*", plain).group(0) or "0"] += 1
    return counts


def map_fit(voynich, field, groups, text):
    """half-L1 between Voynich sign-group shares and the variety's initials pooled by the map;
    initials no group takes count fully against the map"""
    chinese, mapping = shares(spelled_initials(field, text)), {**SHARED, **STOPS[field], **groups}
    v = {g: sum(voynich.get(sign, 0) for sign in signs) for g, signs in VOYNICH_GROUPS.items()}
    c = {g: sum(chinese.get(i, 0) for i in mapping[g]) for g in VOYNICH_GROUPS}
    unmapped = 1 - sum(c.values())
    return sum(abs(v[g] - c[g]) for g in VOYNICH_GROUPS) / 2 + unmapped / 2, unmapped, c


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
    voynich = shares(by_unit)
    print("\nwhole onset map fit (half-L1, lower is closer)")
    print("  Voynich: " + " ".join(f"{g} {sum(voynich.get(s, 0) for s in signs):.1%}" for g, signs in VOYNICH_GROUPS.items()))
    for (field, name), groups in ONSET_MAPS.items():
        distance, unmapped, pooled = map_fit(voynich, field, groups, text)
        print(f"  {field:10} {name:8} {distance:.3f} (unmapped {unmapped:.1%}): " + " ".join(f"{g} {v:.1%}" for g, v in pooled.items()))


if __name__ == "__main__":
    main()
