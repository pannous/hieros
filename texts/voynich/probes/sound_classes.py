#!/usr/bin/env python3
"""Onset and coda shares of Chinese-sphere varieties against EVA, by sound class (the exact dialect is unknown, so
what all varieties share is the evidence; where they disagree, nothing follows).

Chinese side: the characters of 西遊記 (data/pg23962.txt) read in Mandarin, Cantonese, Sino-Korean, Sino-Vietnamese
and Tang Late Middle Chinese (Unihan), each syllable split into an onset class and a coda class.
EVA side: words of ZL 3b with a prefix (qo/o/a) stripped (y- is the onset ŋ-); the first sign is the onset, the ending the coda, both
classed by the candidate mapping below (beliefs.md, 2026-12-21).

Classes: P p/b · T t/d · K k/g · F f/v · M · N · NG · L · R r/ʐ · TS affricates · S sibilants · H h/x · 0 zero."""
import re
import unicodedata
from collections import Counter

from voynich_corpus import tokens
from entropy_languages import CHINESE, han, unihan

SAMPLE_CHARACTERS = 200_000
# sounds the script does not tell apart: the Chinese class on the left is counted as the one on the right
MERGED_CLASSES = {"H": "K"}  # k ≈ h: Mandarin h is velar [x]
ONSET_CLASSES = [c for c in ["P", "T", "K", "F", "M", "N", "NG", "L", "R", "TS", "S", "H", "0"] if c not in MERGED_CLASSES]
CODA_CLASSES = ["open", "N", "NG", "M", "P", "T/L/R", "K"]
SEARCH_ROUNDS = 50
EVA_VOWELS = "oaei"
APICAL_ONSETS = {"TS", "S", "R"}  # Mandarin zi ci si zhi chi shi ri: syllabic consonant, no vowel
NUCLEUS_CODAS = ["NG", "N", "M", "T/L/R", "y", "open"]
NUCLEI_SHOWN = 7
TONE_MARKS = {"\u0300", "\u0301", "\u0303", "\u0309", "\u0323", "\u0304", "\u030c"}

# candidate EVA mapping: onset = first sign after the prefix, coda = word ending
EVA_PREFIX = re.compile(r"^(qo|q|o|a)")
EVA_ONSETS = [("y", "NG"), ("ckh|cth|cph|cfh", "TS"), ("ch", "TS"), ("sh", "S"), ("s", "S"), ("k", "K"), ("t", "T"), ("p", "P"),
              ("f", "P"), ("d", "N"), ("l", "L"), ("r", "R"), ("", "0")]
EVA_CODAS = [("dy", "NG"), ("in", "N"), ("m", "M"), ("l", "T/L/R"), ("r", "T/L/R"), ("", "open")]

# per variety: (onset spellings longest first, class), (coda spellings, class)
MANDARIN = ([("zh", "TS"), ("ch", "TS"), ("sh", "S"), ("b", "P"), ("p", "P"), ("m", "M"), ("f", "F"), ("d", "T"),
             ("t", "T"), ("n", "N"), ("l", "L"), ("g", "K"), ("k", "K"), ("h", "H"), ("j", "TS"), ("q", "TS"),
             ("x", "S"), ("r", "R"), ("z", "TS"), ("c", "TS"), ("s", "S")],
            [("ng", "NG"), ("n", "N"), ("r", "T/L/R")])
CANTONESE = ([("gw", "K"), ("kw", "K"), ("ng", "NG"), ("b", "P"), ("p", "P"), ("m", "M"), ("f", "F"), ("d", "T"),
              ("t", "T"), ("n", "N"), ("l", "L"), ("g", "K"), ("k", "K"), ("h", "H"), ("z", "TS"), ("c", "TS"),
              ("s", "S")],
             [("ng", "NG"), ("n", "N"), ("m", "M"), ("p", "P"), ("t", "T/L/R"), ("k", "K")])
VIETNAMESE = ([("ngh", "NG"), ("ng", "NG"), ("nh", "N"), ("ph", "F"), ("th", "T"), ("tr", "TS"), ("ch", "TS"),
               ("gh", "K"), ("gi", "TS"), ("kh", "H"), ("qu", "K"), ("b", "P"), ("c", "K"), ("đ", "T"), ("d", "TS"),
               ("g", "K"), ("h", "H"), ("k", "K"), ("l", "L"), ("m", "M"), ("n", "N"), ("p", "P"), ("r", "R"),
               ("s", "S"), ("t", "T"), ("v", "F"), ("x", "S")],
              [("ng", "NG"), ("nh", "NG"), ("n", "N"), ("m", "M"), ("ch", "K"), ("c", "K"), ("t", "T/L/R"),
               ("p", "P")])
TANG = ([("tsh", "TS"), ("ts", "TS"), ("tj", "TS"), ("dz", "TS"), ("ch", "TS"), ("ng", "NG"), ("nj", "N"),
         ("shr", "S"), ("sh", "S"), ("ph", "P"), ("bh", "P"), ("th", "T"), ("dh", "T"), ("kh", "K"), ("gh", "K"),
         ("q", "0"), ("b", "P"), ("p", "P"), ("d", "T"), ("t", "T"), ("g", "K"), ("k", "K"), ("m", "M"), ("n", "N"),
         ("l", "L"), ("r", "R"), ("s", "S"), ("z", "S"), ("j", "TS"), ("c", "TS"), ("h", "H"), ("x", "H"),
         ("f", "F"), ("v", "F")],
        [("ng", "NG"), ("n", "N"), ("m", "M"), ("p", "P"), ("t", "T/L/R"), ("k", "K")])
HANGUL_ONSETS = "K K N T T L M P P S S 0 TS TS TS K T P H".split()
HANGUL_CODAS = {1: "K", 4: "N", 8: "T/L/R", 16: "M", 17: "P", 21: "NG"}


def strip_tones(text):
    return unicodedata.normalize("NFC", "".join(c for c in unicodedata.normalize("NFD", text) if c not in TONE_MARKS))


def parts(reading, scheme):
    """(onset class, nucleus spelling, coda class) of one romanized syllable"""
    onsets, codas = scheme
    onset, cut = next(((c, len(sp)) for sp, c in onsets if reading.startswith(sp)), ("0", 0))
    coda, end = next(((c, len(sp)) for sp, c in codas if reading.endswith(sp) and len(reading) - len(sp) >= cut),
                     ("open", 0))
    return onset, reading[cut:len(reading) - end], coda


def split_by(reading, scheme):
    onset, _, coda = parts(reading, scheme)
    return onset, coda


def hangul(reading):
    index = ord(reading[0]) - 0xAC00
    if not 0 <= index < 11172:
        return None
    return HANGUL_ONSETS[index // 588], HANGUL_CODAS.get(index % 28, "open")


def variety(text, field, parse):
    readings = unihan(field)
    onsets, codas = Counter(), Counter()
    for character in text:
        if character in readings and (classes := parse(readings[character])):
            onsets[MERGED_CLASSES.get(classes[0], classes[0])] += 1
            codas[classes[1]] += 1
    return onsets, codas


def eva():
    onsets, codas = Counter(), Counter()
    for t in tokens():
        rest = EVA_PREFIX.sub("", t.word)
        onsets[next(c for spelling, c in EVA_ONSETS if re.match(spelling, rest))] += 1
        codas[next(c for spelling, c in EVA_CODAS if t.word.endswith(spelling))] += 1
    return onsets, codas


def shares(counter, classes):
    total = sum(counter.values()) or 1
    return [counter[c] / total for c in classes]


def table(title, classes, rows):
    print(f"\n## {title} (% of syllables / words); last column: distance to EVA (half L1, 0 = same, 1 = disjoint)")
    print(f"  {'':22}" + "".join(f"{c:>7}" for c in classes) + "   dist")
    reference = rows[0][1]
    for name, values in rows:
        distance = sum(abs(a - b) for a, b in zip(values, reference)) / 2
        print(f"  {name:22}" + "".join(f"{100 * v:7.1f}" for v in values) + f"   {distance:.2f}")


def eva_onset_signs():
    signs = Counter()
    for t in tokens():
        rest = EVA_PREFIX.sub("", t.word)
        signs[next((spelling.split("|")[0] if "|" in spelling else spelling) or "zero"
                   for spelling, _ in EVA_ONSETS if re.match(spelling, rest))] += 1
    return signs


def best_onset_map(target, rounds=SEARCH_ROUNDS):
    """many-to-one assignment of EVA onset signs to sound classes that best matches the target shares (local search
    from the candidate map). Free choices are many, so a better fit is a hint, not evidence."""
    signs = eva_onset_signs()
    total = sum(signs.values())
    names = list(signs)
    start = {spelling.split("|")[0] if "|" in spelling else (spelling or "zero"): c for spelling, c in EVA_ONSETS}
    mapping = {n: start[n] for n in names}

    def distance(m):
        got = Counter()
        for n in names:
            got[m[n]] += signs[n] / total
        return sum(abs(got[c] - t) for c, t in zip(ONSET_CLASSES, target)) / 2

    best = distance(mapping)
    improved = True
    while improved and rounds:
        improved, rounds = False, rounds - 1
        for n in names:
            for c in ONSET_CLASSES:
                trial = {**mapping, n: c}
                if (d := distance(trial)) < best - 1e-9:
                    mapping, best, improved = trial, d, True
    print(f"\n## best many-to-one EVA onset map against the cluster mean: distance {distance({n: start[n] for n in names}):.2f} → {best:.2f}")
    for n in sorted(names, key=lambda n: -signs[n]):
        change = "" if mapping[n] == start[n] else f"   (candidate {start[n]})"
        print(f"  {n:5} {100 * signs[n] / total:5.1f} %  → {mapping[n]}{change}")


def eva_parts(word):
    """(nucleus, coda) of a one-syllable EVA word, else None. Final y is kept apart as coda 'y' (ŋ or open)."""
    rest = EVA_PREFIX.sub("", word)
    onset = next(re.match(sp, rest) for sp, _ in EVA_ONSETS if re.match(sp, rest))
    rest = rest[onset.end():]
    coda, spelling = next((c, sp) for sp, c in EVA_CODAS if rest.endswith(sp))
    nucleus = rest[:len(rest) - len(spelling)]
    if coda == "open" and nucleus.endswith("y"):
        coda, nucleus = "y", nucleus[:-1]
    if coda == "N":
        nucleus = nucleus.rstrip("i")
    return (nucleus or "∅", coda) if set(nucleus) <= set(EVA_VOWELS) else None


def nuclei(text):
    """which vowel stands before which coda: EVA against Mandarin and Cantonese (shares within each coda)"""
    by_source = {"EVA": Counter(p for t in tokens() if (p := eva_parts(t.word)))}
    for name, field, scheme, clean in [("Mandarin", "kMandarin", MANDARIN, strip_tones),
                                       ("Cantonese", "kCantonese", CANTONESE, lambda r: re.sub(r"\d", "", r))]:
        readings, counts = unihan(field), Counter()
        for character in text:
            if character in readings:
                onset, nucleus, coda = parts(clean(readings[character]), scheme)
                if name == "Mandarin" and nucleus == "i" and onset in APICAL_ONSETS:
                    nucleus = "ɿ"
                counts[(nucleus or "∅", coda)] += 1
        by_source[name] = counts
    for coda in NUCLEUS_CODAS:
        print(f"\n## vowel before coda {coda} (% of syllables with that coda, top {NUCLEI_SHOWN})")
        for name, counts in by_source.items():
            total = sum(n for (_, c), n in counts.items() if c == coda) or 1
            top = sorted(((n, v) for (v, c), n in counts.items() if c == coda), reverse=True)[:NUCLEI_SHOWN]
            share = 100 * total / sum(counts.values())
            print(f"  {name:10} ({share:4.1f} % of syllables) " + "  ".join(f"{v} {100 * n / total:.0f}" for n, v in top))


def main():
    text = "".join(han(CHINESE["西遊記"]) for _ in [0])[:SAMPLE_CHARACTERS]
    varieties = [
        ("Mandarin", "kMandarin", lambda r: split_by(strip_tones(r), MANDARIN)),
        ("Cantonese", "kCantonese", lambda r: split_by(re.sub(r"\d", "", r), CANTONESE)),
        ("Sino-Korean", "kHangul", lambda r: hangul(r)),
        ("Sino-Vietnamese", "kVietnamese", lambda r: split_by(strip_tones(r), VIETNAMESE)),
        ("Tang (Late MC)", "kTang", lambda r: split_by(strip_tones(r.lstrip("*")), TANG)),
    ]
    eva_onsets, eva_codas = eva()
    onset_rows, coda_rows = [("EVA (candidate map)", shares(eva_onsets, ONSET_CLASSES))], [
        ("EVA (candidate map)", shares(eva_codas, CODA_CLASSES))]
    for name, field, parse in varieties:
        onsets, codas = variety(text, field, parse)
        onset_rows.append((name, shares(onsets, ONSET_CLASSES)))
        coda_rows.append((name, shares(codas, CODA_CLASSES)))
    cluster = lambda rows: [sum(col) / (len(rows) - 1) for col in zip(*[v for _, v in rows[1:]])]
    onset_rows.append(("cluster mean", cluster(onset_rows)))
    coda_rows.append(("cluster mean", cluster(coda_rows)))
    print(f"{len(text)} characters of 西遊記")
    table("onsets", ONSET_CLASSES, onset_rows)
    table("codas", CODA_CLASSES, coda_rows)
    best_onset_map(onset_rows[-1][1])
    nuclei(text)


if __name__ == "__main__":
    main()
