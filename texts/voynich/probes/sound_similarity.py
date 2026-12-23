#!/usr/bin/env python3
"""One similarity between our reading of a syllable and a variety's reading of a character (user 2026-12-23: "everything should go
through a similarity matrix"; coarse now, precise later). similarity = onset × medial × vowel × coda × ending, each in [0, 1].
Vowels: distance in (height, backness, rounding), so ɨ is near i and ə, ɔ near o; consonants and codas: small tables.
usage: PYTHONPATH=. python3 sound_similarity.py SOUND CHARACTERS   (prints the similarity in every variety)"""
import math
import re
import sys
from contextlib import contextmanager
from functools import cache

from chinese_varieties import EAR
from read_aloud import O_SOUND

# vowel: (height 3 close … 0 open, backness 0 front … 2 back, rounded)
VOWEL_FEATURES = {"i": (3, 0, 0), "y": (3, 0, 1), "ɨ": (3, 1, 0), "ʉ": (3, 1, 1), "ɯ": (3, 2, 0), "u": (3, 2, 1), "ɿ": (3, 1, 0), "ʅ": (3, 1, 0),
                  "ʮ": (3, 1, 1), "ʯ": (3, 1, 1), "ɪ": (2.5, .3, 0), "ʏ": (2.5, .3, 1), "ʊ": (2.5, 1.7, 1), "e": (2, 0, 0), "ø": (2, 0, 1),
                  "ɘ": (2, 1, 0), "ɤ": (2, 2, 0), "o": (2, 2, 1), "ᴇ": (1.5, 0, 0), "ə": (1.5, 1, 0), "ɛ": (1, 0, 0), "œ": (1, 0, 1),
                  "ɜ": (1, 1, 0), "ʌ": (1, 2, 0), "ɔ": (1, 2, 1), "æ": (.5, 0, 0), "ɐ": (.5, 1, 0), "a": (0, 1, 0), "ɑ": (0, 2, 0), "ɒ": (0, 2, 1)}
CONSONANT_EAR = {k: v for k, v in EAR.items() if k not in VOWEL_FEATURES}  # the European ear merges consonants; vowels go by distance
# our vowel classes: (target vowels, width); similarity = exp(-(distance to the nearest target / width)²)
VOWEL_CLASSES = {"a": ("a", 1.7), "ə": ("əɨ", 1.6), "e": ("əɨ", 1.6), "E": ("ei", 1.3), "o": ("o", 1.3), "U": ("uo", 1.3), "u": ("u", 1.3),
                 "i": ("i", 1.3), O_SOUND: ("iuo", 1.6), "y": ("y", 1.3), "ᵊ": ("ə", 2.2), "Uᵊ": ("uo", 1.6), "": ("iəu", 2.2)}
# after a medial the ear merges more: u + a/o (ua, uo), i + a/ɛ (ian, iɛn: Old Mandarin 賢 xjɛn)
MEDIAL_TARGETS = {("u", "a"): "ao", ("i", "a"): "aɛe", ("i", "e"): "aɛe"}  # pinyin ian is said [iɛn] (Wade-Giles nien): ian = ien
MEDIAL_AS_VOWEL = .8  # their medial heard as our vowel: 花 hua as hu, 一 jat as i
PREFIX_CONFIDENCE = {"(qo)": .9, O_SOUND: .8}  # a match found only after stripping a prefix counts less (user 2026-12-23)
VOWEL_TOKENS = sorted(VOWEL_CLASSES, key=len, reverse=True)
# what follows the onset in our reading: medial letters, a vowel part, a nasal coda
OUR_MEDIALS = {"i": "i", "y": "i", "u": "u", "w": "u"}
OUR_CODAS = ("ng", "n", "m")
NO_MEDIAL_RHYMES = {"an"}  # 干 kan never had the i of 見 kjɛn (user 2026-12-23)
MEDIAL_SIMILARITY = {"i": {"i": 1, "y": .7, "": .3, "u": .2}, "u": {"u": 1, "y": .5, "": .4, "i": .2}, "none": {"": 1, "i": .4, "u": .5, "y": .4}}
CODA_SIMILARITY = {"n": {"n": 1, "ŋ": .7, "~": .8, "m": .6}, "ŋ": {"ŋ": 1, "n": .7, "~": .8, "m": .5}, "m": {"m": 1, "n": .6, "ŋ": .5, "~": .6},
                   "nasal": {"n": 1, "ŋ": 1, "m": 1, "~": 1, "": 1, "i": .8, "u": .8},  # ⁿ: a nasal or no ending (Dunhuang open 46 % = Voynich with y open, user 2026-12-23)
                   "open": {"": 1, "i": .8, "u": .8, "~": .4, "n": .2, "ŋ": .2, "m": .2},
                   "i": {"i": 1, "": .6, "u": .4}, "u": {"u": 1, "": .6, "i": .4}}
MISSING = .05  # any pair no table names
MIN_SIMILARITY = .35  # a character below this is no candidate
# -l stopped / -r open is a hint, not a law (user 2026-12-23: "way too harsh … just an idea, a hint"):
# a marked ending that disagrees costs a little, an unmarked syllable says nothing about a stop
STOP_HINT = .7
LIQUID = 2  # stopped = False/True/LIQUID: a final -r/-l in a foreign script of the time (Dunhuang: old -t written -r) fits our -l and -r alike
ENDING_NAMES = {False: "no stop", True: "stop", LIQUID: "liquid"}
def stop_similarity(ending, stopped):
    if ending is None or ending == "nasal" or stopped == LIQUID and ending in ("stop", "open"):
        return 1
    return 1 if (ending == "stop") == stopped else STOP_HINT
ENDING_MARKS = {"ˡ": "stop", "ᵗ": "stop", "ʳ": "open", "ⁿ": "nasal"}
# their onset (plain spelling, aspiration as h) by our onset class
ONSET_SIMILARITY = {
    "K": {"k": 1, "g": 1, "ts": 1, "c": 1, "ɟ": .9, "dz": .9, "kh": .6, "tsh": .6, "z": .4, "s": .3, "h": .2},
    "H": {"h": 1, "tsh": 1, "kh": .5, "f": .4, "s": .4, "ts": .4, "k": .3},
    "S": {"s": 1, "z": 1, "dz": .5, "ts": .4, "tsh": .4, "h": .3},
    "N": {"n": 1, "m": 1, "ɱ": 1, "l": .6, "ŋ": .4, "d": .3, "r": .3},
    "L": {"n": 1, "l": 1, "m": 1, "ɱ": 1, "r": .5, "d": .3},  # read_aloud LIQUID_OR_NASAL (Min key)
    "ŋ": {"ŋ": 1, "g": .8, "": .8, "ɰ": .8, "n": .5},
    "t": {"t": 1, "d": 1, "th": 1, "ɖ": 1, "ts": .3, "n": .2},
    "tʰ": {"th": 1, "t": .6, "d": .6, "tsh": .4},
    "k": {"k": 1, "c": .9, "g": .8, "kh": .6},
    "kʰ": {"kh": 1, "k": .6, "g": .6, "h": .5, "tsh": .5},
    "Kʰ": {"kh": 1, "tsh": 1, "k": .6, "ts": .6, "h": .5},
    "p": {"p": 1, "b": 1, "f": 1, "ph": 1, "v": .7, "m": .3},
    "pʰ": {"ph": 1, "p": .6, "b": .6, "f": .6},
    "f": {"f": 1, "p": 1, "b": 1, "h": 1, "v": 1, "ph": .6},
    "fʰ": {"ph": 1, "f": 1, "p": .6, "b": .6, "h": .4},
    "l": {"l": 1, "n": .6, "r": .5, "d": .3},
    "lʰ": {"l": 1, "n": .5, "d": .3},
    "Nʰ": {"n": 1, "m": 1, "l": .6},
    "r": {"r": 1, "j": 1, "n": 1, "z": 1, "dz": 1, "l": .6},
    "rʰ": {"r": 1, "l": .6, "z": .4, "j": .4},
    "": {"": 1, "ɰ": 1, "ŋ": .6, "h": .3},
}
ONSET_SIMILARITY["Š"] = ONSET_SIMILARITY["S"]
# Cantonese and Hakka turned h-/kʰ- before u into f- (花 faa, 苦 fu); elsewhere f- is an old p- (方 pjaŋ, 風 pjuwŋ) and no H
SOUTHERN_ONSETS = {"C": {"H": {"f": 1}}, "K": {"H": {"f": 1}}}
OUR_ONSETS = sorted(ONSET_SIMILARITY, key=len, reverse=True)
THEIR_ONSETS = sorted({o for table in ONSET_SIMILARITY.values() for o in table} | {"j", "w", "v"}, key=len, reverse=True)
THEIR_MEDIALS = {"j": "i", "i": "i", "w": "u", "u": "u", "y": "y", "jw": "y", "ju": "y", "iw": "y"}
THEIR_SPELLINGS = {"ː": "", "η": "ŋ", "fh": "f", "ch": "tsh"}  # length marks, a Greek eta for ŋ (Min 1604), Tang fʰ, Wu cʰ
THEIR_CODAS = (("nn", "~"), ("ŋ", "ŋ"), ("n", "n"), ("m", "m"))
UNKNOWN = set()  # symbols a variety uses that the tables above do not know: printed by report_unknown()


def plain_ipa(syllable):
    """a variety's IPA reading with the consonants as a European ear hears them, the vowels kept"""
    heard = "".join(CONSONANT_EAR.get(c, c) for c in syllable.replace("ʈ", "t").replace("q", "k").replace("ɴ", "ŋ").replace("ʰ", "h").replace("ʃ", "s"))
    return re.sub("^dr", "dz", heard)  # dʑ dʐ: the ear hears dz


@cache
def ours(sound):
    """our syllable → (onset class, medial, vowel class, glide, coda, ending, rhyme) or None"""
    sound = sound.strip("·").replace("ː", "")
    ending = ENDING_MARKS.get(sound[-1:])
    core = sound[:-1] if ending else sound
    onset = next((o for o in OUR_ONSETS if o and core.startswith(o)), "")
    rhyme = core[len(onset):]
    coda = next((c for c in OUR_CODAS if rhyme.endswith(c) and rhyme != c), "")
    if onset == "ŋ" and not rhyme or rhyme == "ng":  # a lone y or dy: a syllabic ŋ
        return onset if rhyme else "", "free", "∅", "", "ŋ", ending or "nasal", rhyme
    body = rhyme[:len(rhyme) - len(coda)]
    medial = "free"
    if len(body) > 1 and body[0] in OUR_MEDIALS and body[1:2] not in ("", "ː"):
        medial, body = OUR_MEDIALS[body[0]], body[1:]
    elif rhyme in NO_MEDIAL_RHYMES:
        medial = "none"
    vowel = next((v for v in VOWEL_TOKENS if v and body.startswith(v)), "" if not body else None)
    if vowel is None:
        return None
    rest = body[len(vowel):]
    glide = {"": "", "U": "u", "u": "u", "i": "i", "E": "i"}.get(rest)
    if glide is None:
        return None
    coda = {"ng": "ŋ"}.get(coda, coda)
    return onset, medial, vowel, glide, coda, ending, rhyme


@cache
def theirs(reading):
    """a plain reading (stop already removed) → (onset, medial, nucleus, coda)"""
    for spelled, sound in THEIR_SPELLINGS.items():
        reading = reading.replace(spelled, sound)
    onset = next((o for o in THEIR_ONSETS if o and reading.startswith(o) and o not in "jw"), "")
    rest = reading[len(onset):]
    coda = ""
    for spelled, label in THEIR_CODAS:
        if rest.endswith(spelled) and len(rest) > len(spelled):
            coda, rest = label, rest[:-len(spelled)]
            if len(rest) > 1 and rest[-1] in "wu" and rest[-2] in VOWEL_FEATURES:  # Tang ɨwŋ 東: a rounding before the nasal
                rest = rest[:-1]
            break
    if not coda and rest in ("ŋ", "m", "n"):  # syllabic nasal after a consonant: Min thŋ 湯
        return onset, "", "", rest
    if not rest and onset in ("ŋ", "m", "n"):  # a lone syllabic nasal: Cantonese, Hakka ŋ 五
        return "", "", "", onset
    medial = ""
    glides = next((g for g in (rest[:2], rest[:1]) if g in THEIR_MEDIALS and rest[len(g):len(g) + 1] in VOWEL_FEATURES), "")
    if len(rest) > len(glides) > 0:
        medial, rest = THEIR_MEDIALS[glides], rest[len(glides):]
    if not coda and len(rest) > 1 and rest[-1] in "iuɪʊjwv":  # v: Old Uyghur letters write the u glide v
        coda, rest = ("i" if rest[-1] in "iɪj" else "u"), rest[:-1]
    for c in rest:
        if c not in VOWEL_FEATURES:
            UNKNOWN.add(c)
    nucleus = next((c for c in rest if c in VOWEL_FEATURES), "")
    return onset, medial, nucleus, coda


def vowel_similarity(vowel, nucleus, medial="", their_medial=""):
    if vowel == "∅":  # syllabic nasal of ours
        return 1 if not nucleus else .3
    targets, width = VOWEL_CLASSES[vowel]
    if not nucleus:
        return 1 if vowel == "" else .3
    targets = MEDIAL_TARGETS.get((medial, vowel), targets)

    def near(v):
        return math.exp(-(min(math.dist(VOWEL_FEATURES[t], VOWEL_FEATURES[v]) for t in targets) / width) ** 2)
    heard_medial = MEDIAL_AS_VOWEL * near(their_medial) if medial == "free" and their_medial else 0
    return max(near(nucleus), heard_medial)


@cache
def parts(sound, variety, reading, stopped):
    """the similarity split by part: ((part, ours, theirs, score), …); empty when ours cannot be parsed"""
    parsed = ours(sound)
    if not parsed:
        return ()
    onset, medial, vowel, glide, coda, ending, _ = parsed
    their_onset, their_medial, nucleus, their_coda = theirs(reading)
    onset_table = ONSET_SIMILARITY[onset] | SOUTHERN_ONSETS.get(variety, {}).get(onset, {})
    if their_onset in ("j", "w"):
        their_onset = ""
    if their_onset not in THEIR_ONSETS and their_onset:
        UNKNOWN.add(their_onset)
    found = [("onset", onset or "∅", their_onset or "∅", onset_table.get(their_onset, MISSING))]
    if medial != "free":
        found.append(("medial", medial, their_medial or "∅", MEDIAL_SIMILARITY[medial].get(their_medial, MISSING)))
    found.append(("vowel", vowel or "∅", nucleus or "∅", vowel_similarity(vowel, nucleus, medial, their_medial)))
    expected = coda or glide or (ending if ending in ("nasal", "open") else "open" if ending != "stop" else "")
    found.append(("coda", expected or "stop", their_coda or "∅", CODA_SIMILARITY[expected or "open"].get(their_coda, MISSING)))
    found.append(("stop", ending or "unmarked", ENDING_NAMES[stopped], stop_similarity(ending, stopped)))
    return tuple(found)


def similarity(sound, variety, reading, stopped):
    """how well a character read `reading` (plain, stopped?) in `variety` fits our syllable `sound`; 0 when ours cannot be parsed"""
    found = parts(sound, variety, reading, stopped)
    return math.prod(score for *_, score in found) if found else 0


TABLES = {"onsets": ONSET_SIMILARITY, "vowels": VOWEL_CLASSES, "codas": CODA_SIMILARITY}


@contextmanager
def patched(changes):
    """{table: {key: entries}} in force for the duration (a dict merges into the row, anything else replaces it); for testing wiggles"""
    saved = {name: {k: dict(v) if isinstance(v, dict) else v for k, v in TABLES[name].items()} for name in changes}
    for name, rows in changes.items():
        for key, value in rows.items():
            TABLES[name][key] = TABLES[name][key] | value if isinstance(value, dict) else value
    parts.cache_clear()
    try:
        yield
    finally:
        for name, table in saved.items():
            TABLES[name].clear()
            TABLES[name].update(table)
        parts.cache_clear()


def prefix_confidence(syllables):
    """our syllables of one word (read_aloud.syllable_split) → the confidence left after stripping its prefixes"""
    return math.prod(PREFIX_CONFIDENCE.get(s, 1) for s in syllables if s in PREFIX_CONFIDENCE or s.startswith("("))


def report_unknown():
    if UNKNOWN:
        print(f"sound_similarity: symbols no table knows (scored as mismatches): {' '.join(sorted(UNKNOWN))}", file=sys.stderr)


if __name__ == "__main__":
    from freq_candidates import VARIETY_NAMES, setup
    sounds = setup()[1]
    for character in sys.argv[2]:
        print(character, "  ".join(f"{v}:{sounds[character][v][0]} {similarity(sys.argv[1], v, *sounds[character][v]):.2f}"
                                    for v in VARIETY_NAMES if v in sounds.get(character, {})))
    report_unknown()
