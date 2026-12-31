#!/usr/bin/env python3
"""Share comparisons with the current reading key (user 2026-12-23: "our mapping is good enough … frequency count comparisons,
more specific"): onset groups, medials, vowel groups and endings of the Voynich syllables, against each old variety
reading the old texts (token frequencies). Voynich − mean shows where our key writes too much or too little of a sound:
a missing group (labials) has to hide inside a surplus one.
Voynich side: freq_candidates.voynich_classes (prefixes left out, prefixed words weigh less), all and per Currier language.
usage: PYTHONPATH=. python3 sound_shares.py   (writes sound_shares.out)
       PYTHONPATH=. python3 sound_shares.py --stops   (sound_shares_stops.out) is -r the old -t and -l the old -k? In Chinese -t follows
       the vowels of -n, and -k the vowels of -ŋ; the Voynich side uses only the written sign before the ending, no key"""
import re
import sys
from collections import Counter
from pathlib import Path

from chinese_varieties import readings
from freq_candidates import HAN, MEDICAL_TEXTS, TEXTS, VARIETIES, VARIETY_NAMES, body, setup, voynich_classes
from read_aloud import O_SOUND
from sound_similarity import ours, theirs
from voynich_corpus import tokens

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
BOOK_PIECE = 6_000  # about the size of the bath section
STOP_VARIETIES = "NnTCKD"  # Wu 1853 has only -k and -ʔ left
CHINESE_FINALS = {"-t": "[tr]", "-k": "[kgɣ]", "-p": "[pb]", "-n": "n", "-ŋ": "ŋ", "-m": "m"}  # Dunhuang writes r g b
VOYNICH_FINALS = {"-r": "r", "-l": "l", "-iin": "i+n", "-dy": "dy", "-m": "m"}
VOYNICH_PARTS = {"A": lambda t: t.L == "A", "B": lambda t: t.L == "B", "B baths": lambda t: t.L == "B" and t.I == "B",
                 "B stars": lambda t: t.L == "B" and t.I == "S", "B herbal": lambda t: t.L == "B" and t.I == "H"}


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


def vowel_before(spelling, finals, vowels):
    """(ending, the vowel written before it) or None"""
    return next(((name, m[1]) for name, end in finals.items() if (m := re.search(f"([{vowels}]){end}$", spelling))), None)


def vowel_profiles(weighted):
    profiles = {}
    for (ending, vowel), n in weighted:
        profiles.setdefault(ending, Counter())[vowel] += n
    return profiles


def distance(a, b):
    return sum(abs(a[v] / a.total() - b[v] / b.total()) for v in a | b) / 2


def pairing(profiles, first, second, dental, velar):
    """> 0: first goes with the dental nasal and second with the velar one, as Chinese -t with -n and -k with -ŋ"""
    d = {(x, y): distance(profiles[x], profiles[y]) for x in (first, second) for y in (dental, velar)}
    return d[first, velar] + d[second, dental] - d[first, dental] - d[second, velar], d


def stops():
    old = setup()[-1]
    lines = ["shares of the old stop endings, % of all syllables in the medical books, and how their vowels pair with the nasals (> 0 = -t with -n, -k with -ŋ)",
             f"{'':28}" + "".join(f"{e:>7}" for e in CHINESE_FINALS) + f"{'t+k+p':>8}{'pairing':>9}   distances -t:-n  -k:-ŋ  -t:-ŋ  -k:-n"]
    shape = "   {:15.2f}{:7.2f}{:7.2f}{:7.2f}"
    for v in STOP_VARIETIES:
        table = {c: s for c, s in readings(VARIETIES[v]).items() if s and c in old}
        total = sum(old[c] for c in table)
        profiles = vowel_profiles((found, old[c]) for c, s in table.items() if (found := vowel_before(s, CHINESE_FINALS, "".join(THEIR_VOWELS.values()))))
        share = {e: 100 * profiles.get(e, Counter()).total() / total for e in CHINESE_FINALS}
        value, d = pairing(profiles, "-t", "-k", "-n", "-ŋ")
        lines.append(f"{VARIETY_NAMES[v]:28}" + "".join(f"{share[e]:7.1f}" for e in CHINESE_FINALS) + f"{share['-t'] + share['-k'] + share['-p']:8.1f}{value:+9.2f}"
                     + shape.format(d["-t", "-n"], d["-k", "-ŋ"], d["-t", "-ŋ"], d["-k", "-n"]))
    lines += ["", "Voynich words: share of the endings after a, o, e, and the same pairing with -r as -t, -l as -k, -iin as -n, -dy as -ŋ",
              f"{'':28}" + "".join(f"{e:>7}" for e in VOYNICH_FINALS) + f"{'':8}{'pairing':>9}   distances -r:-iin -l:-dy -r:-dy -l:-iin"]
    details = []
    for part, chosen in VOYNICH_PARTS.items():
        words = [t.word for t in tokens() if t.locus_type[0] == "P" and chosen(t)]
        profiles = vowel_profiles((found, 1) for w in words if (found := vowel_before(w, VOYNICH_FINALS, "aoe")))
        value, d = pairing(profiles, "-r", "-l", "-iin", "-dy")
        lines.append(f"{part:28}" + "".join(f"{100 * profiles[e].total() / len(words):7.1f}" for e in VOYNICH_FINALS) + f"{'':8}{value:+9.2f}"
                     + shape.format(d["-r", "-iin"], d["-l", "-dy"], d["-r", "-dy"], d["-l", "-iin"]))
        details.append(f"  {part:10}" + "; ".join(f"{e} " + " ".join(f"{v} {100 * profiles[e][v] / profiles[e].total():.0f}" for v in "aoe") for e in VOYNICH_FINALS))
    return lines + ["", "vowel sign before each ending, %"] + details + stops_by_book()


def stops_by_book():
    """does the balance of -k and -t move from book to book as much as -l and -r from section to section?"""
    lines = ["", f"-k for every -t, by pieces of {BOOK_PIECE} characters: lowest, middle, highest; and the characters that carry them"]
    for v in STOP_VARIETIES:
        table = {c: found[0] for c, s in readings(VARIETIES[v]).items() if s and (found := vowel_before(s, CHINESE_FINALS, "".join(THEIR_VOWELS.values())))}
        for book in MEDICAL_TEXTS:
            text = "".join(HAN.findall(body(TEXTS[book])))
            pieces = [Counter(table.get(c) for c in text[i:i + BOOK_PIECE]) for i in range(0, len(text) - BOOK_PIECE + 1, BOOK_PIECE)]
            ratios = sorted(p["-k"] / max(p["-t"], 1) for p in pieces)
            common = {e: "".join(c for c, _ in Counter(c for c in text if table.get(c) == e).most_common(8)) for e in ("-k", "-t")}
            lines.append(f"  {VARIETY_NAMES[v]:28}{book:6}" + " ".join(f"{x:5.2f}" for x in (ratios[0], ratios[len(ratios) // 2], ratios[-1])) + f"  -k {common['-k']}  -t {common['-t']}")
    return lines


def main():
    if "--stops" in sys.argv[1:]:
        text = "\n".join(stops())
        OUT.with_name("sound_shares_stops.out").write_text(text + "\n")
        return print(text)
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
