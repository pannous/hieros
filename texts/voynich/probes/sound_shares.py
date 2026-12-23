#!/usr/bin/env python3
"""Share comparisons with the current reading key (user 2026-12-23: "our mapping is good enough … frequency count comparisons,
more specific"): onset groups, medials, vowel groups and endings of the Voynich syllables, against each old variety
reading the old texts (token frequencies). Voynich − mean shows where our key writes too much or too little of a sound:
a missing group (labials) has to hide inside a surplus one.
Voynich side: freq_candidates.voynich_classes (prefixes left out, prefixed words weigh less), all and per Currier language.
usage: PYTHONPATH=. python3 sound_shares.py   (writes sound_shares.out)"""
from collections import Counter
from pathlib import Path

from freq_candidates import VARIETY_NAMES, setup, voynich_classes
from read_aloud import O_SOUND
from sound_similarity import ours, theirs

OLD_VARIETIES = "NnWTCK"  # Old Mandarin left out: it lost the stop endings (user 2026-12-23)
LANGUAGES = ("A", "B")
# broad groups both sides share; our classes are ranges (K = k/g/ts/tɕ), so the Chinese side is pooled to match
OUR_ONSETS = {"velar, affricate, h": "K H k kʰ Kʰ", "sibilant": "S Š", "dental t": "t tʰ", "n / m": "N Nʰ", "l": "l lʰ",
              "r": "r rʰ", "labial p / f": "p pʰ f fʰ", "zero, w, j, ŋ": "∅ ŋ"}
THEIR_ONSETS = {"velar, affricate, h": "k kh g ts tsh dz c ch ɟ h x tɕ tɕh dʑ ʈʂ ɰ", "sibilant": "s z ʂ ɕ ʃ ʒ", "dental t": "t th d ɖ",
                "n / m": "n m ɲ ȵ ɱ", "l": "l", "r": "r ʐ ɻ", "labial p / f": "p ph b f v bh", "zero, w, j, ŋ": "∅ j w ŋ η"}
OUR_VOWELS = {"a": "a", "ə / e": "ə e", "E (e~i)": "E", "i": "i", "o / u": "o U u Uᵊ", f"{O_SOUND} (prefix-like yi)": O_SOUND,
              "inherent ᵊ": "ᵊ", "none (syllabic ŋ)": "∅"}
THEIR_VOWELS = {"a": "aɑæɐʌ", "ə / e": "əɨɤ", "E (e~i)": "eɛ", "i": "iy", "o / u": "oɔuʊ"}
UNWRITTEN = "unwritten (bare l, s, ch, d …)"  # pieces our split leaves without a vowel: an inherent vowel, or a coda of the neighbour
SHOWN_SHARE = .002
OUT = Path(__file__).with_suffix(".out")


def group(value, table, split=str.split):
    return next((g for g, members in table.items() if value in split(members)), f"[{value}]")


def our_features(sound):
    onset, medial, vowel, glide, coda, ending, _ = ours(sound)
    return {"onset": group(onset or "∅", OUR_ONSETS), "medial": medial if medial in ("i", "u") else "none",
            "vowel": group(vowel, OUR_VOWELS) if vowel else UNWRITTEN, "ending": coda or {"nasal": "nasal (n~ŋ~m)", "stop": "stop", "open": "open"}.get(ending, "open")}


def their_features(reading, stopped):
    onset, medial, nucleus, coda = theirs(reading)
    vowel = next((g for ch in nucleus for g, members in THEIR_VOWELS.items() if ch in members), "none (syllabic ŋ)")
    return {"onset": group(onset or "∅", THEIR_ONSETS), "medial": medial if medial in ("i", "u") else "none",
            "vowel": vowel, "ending": "stop" if stopped else {"ŋ": "ŋ", "n": "n", "m": "m", "~": "nasal (n~ŋ~m)"}.get(coda, "open")}


def shares(weighted):
    """[(features, weight)] → {dimension: {group: share}}"""
    out = {}
    for features, weight in weighted:
        for dimension, value in features.items():
            out.setdefault(dimension, Counter())[value] += weight
    return {d: {g: n / c.total() for g, n in c.items()} for d, c in out.items()}


def voynich(language=None):
    return shares((our_features(s), n) for s, n in voynich_classes(language).items() if ours(s))


def variety(v, sounds, old):
    return shares((their_features(*sounds[c][v]), n) for c, n in old.items() if v in sounds.get(c, {}))


def table(dimension, columns):
    names = list(columns)

    def mean(g):
        return sum(columns[v][dimension].get(g, 0) for v in OLD_VARIETIES) / len(OLD_VARIETIES)
    groups = sorted({g for c in columns.values() for g in c[dimension]}, key=lambda g: -max(c[dimension].get(g, 0) for c in columns.values()))
    lines = [f"## {dimension}", f"{'':22}" + "".join(f"{n:>9}" for n in names) + f"{'V − mean':>10}"]
    for g in groups:
        if max(c[dimension].get(g, 0) for c in columns.values()) >= SHOWN_SHARE:
            lines.append(f"{g:22}" + "".join(f"{100 * columns[n][dimension].get(g, 0):9.1f}" for n in names)
                         + f"{100 * (columns['Voynich'][dimension].get(g, 0) - mean(g)):+10.1f}")
    return lines + [""]


def main():
    _, sounds, _, _, _, old = setup()
    columns = {"Voynich": voynich(), **{f"V-{lang}": voynich(lang) for lang in LANGUAGES}}
    columns |= {v: variety(v, sounds, old) for v in OLD_VARIETIES}
    lines = [__doc__.split("\n")[0], "shares in % of syllables (Voynich) and of old-text tokens (varieties); V − mean: Voynich minus the mean of the varieties",
             "varieties: " + ", ".join(f"{v} {VARIETY_NAMES[v]}" for v in OLD_VARIETIES), ""]
    for dimension in ("onset", "medial", "vowel", "ending"):
        lines += table(dimension, columns)
    OUT.write_text("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
