#!/usr/bin/env python3
"""Read Voynich lines aloud with the current sound mapping (notes/beliefs.md → Current sound mapping).
Prints per line: Voynich Unicode glyphs, EVA, reading. Vowels: a = a, o = ᴵ (v or y + i), e = ə/u, ee = e/i, eo = o (systematic match, beliefs.md).
--ipa adds a line in IPA, where every letter class shows the whole range of sounds it stands for (IPA_WARNING).
Usage: read_aloud.py FOLIO [FOLIO ...] [--lines N] [--key KEY] [--ipa]"""
import argparse
import ast
import re
from collections import defaultdict
from pathlib import Path

from voynich_corpus import tokens

UNICODE_TABLE = Path(__file__).resolve().parent.parent / "voynich_to_unicode.py"
UNITS = re.compile(r"ckh|cth|cph|cfh|ch|sh|iin|in|dy|qo|eee|ee|eo|.")
PREFIXES = {"qo", "q", "o"}  # a- is no prefix: aly, ary are the syllables al, ar (user 2026-12-21)  # stripped only before an onset consonant
O_SOUND = "ᴵ"  # one letter for the o sign (user 2026-12-23, was glyph + small i); its consonant (v or y) is decided later
O_AFTER_CONSONANT = "U"  # u, uo or o: o after a consonant (chol = HUˡ 虎 hu, dol = NUˡ 木 mu; user 2026-12-23)
PREFIX_SOUNDS = {"o": O_SOUND}  # the others stay unread, in brackets
ASPIRATION = "ch"  # 󿐌󿐏 is aspiration (user 2026-12-21): after a consonant it aspirates it (pch = pʰ, like the bench of cph);
# alone it is the breathy onset: h or an aspirated affricate (pinyin h/ch/q/c; earlier tsʰ, tɕ); k holds g/k + j/zh/z
ASPIRATION_MARK = "ʰ"
NASAL_ONSET = "N"  # d 󿐉: n- or m-, the usual capital for an unspecified nasal, like the other collapsed classes (user 2026-12-23; was nᵈ, the Late Tang post-stopped nasal)
# collapsed sound classes are written as capitals (archiphonemes, user 2026-12-23): one letter, several possible sounds
PLAIN_AFFRICATE_OR_K = "K"  # k, g, ts, tɕ, tʂ
BREATHY = "H"  # h, x, tsʰ, tɕʰ
SIBILANT = "S"  # s, ʂ, ɕ, ʃ
SIBILANT_SH = "Š"  # the same class written with 󿐊󿐏
E_OR_I = "E"  # ee: e or i
ONSETS = {"k": PLAIN_AFFRICATE_OR_K, "t": "t", "p": "p", "f": "f", "d": NASAL_ONSET, "l": "l", "r": "r", "ch": BREATHY, "sh": SIBILANT_SH, "s": SIBILANT,
          "y": "ŋ", "ckh": "kʰ", "cth": "tʰ", "cph": "pʰ", "cfh": "pʰ"}  # benched = aspirated (user 2026-12-21)
FINAL_Y = "ⁿ"  # a nasal ending, as in oteey 天 tʰẽ and 三 sã (user 2026-12-23; was iᵝ)
FINAL_Y_VOWEL = "i"  # spoken before ⁿ when y follows a consonant: sy = Siⁿ
# final l/r by dialect key (user 2026-12-21; statistics.md → Coda variants): normal = Mandarin, open ending + tone/length mark
# (coda fit 0.038); south = Cantonese/Tang, l the entering stop -t/-k as in Sino-Korean -l < -t, r open (≈ 0.10)
FINAL_LR = {"normal": {"l": "ˡ", "r": "ʳ"}, "south": {"l": "ᵗ", "r": "ʳ"}}
CODAS = {"dy": "ng", "d": NASAL_ONSET, "iin": "n", "in": "n", "m": "m", **FINAL_LR["normal"], "y": FINAL_Y}
MEDIAL = {"dy": "nᵑ", "iin": "n", "in": "n", "y": "ᵑ"}
INHERENT_VOWEL = {"p": "ᵊ", "f": "ᵊ"}  # user: p carries ə (≈ a/u, as in feng) unless a vowel follows (p, f: 60 %, 51 % before a consonant)
VOWELS = {"a": "a", "ai": "ia", "o": O_SOUND, "e": "ə", "ee": E_OR_I, "eo": "o", "eee": "iː"}  # beliefs.md, systematic match (sound_classes.py vowel_maps); ai = ia, the a/i flip as in aiin = ian (user 2026-12-23)
SYLLABLE_BREAK = "·"
# word endings read as one rhyme (sound_classes.py coda_rhymes, consolidated with the user 2026-12-21); longest first
RHYME_ENDINGS = [(("ee", "dy"), E_OR_I + "ng"), (("e", "dy"), "eng"), (("o", "dy"), O_AFTER_CONSONANT + "ng"), (("a", "iin"), "ian"),
                 (("a", "in"), "uan"), (("g",), "uang")]  # pinyin spelling (user 2026-12-23); eedy = E + ng, uang dropped as too rare (user 2026-12-23)
BARE_NG = "iang"  # dy straight after a consonant (chdy, shdy)
RHYME_MARK = "="
OPEN = FINAL_LR["normal"]["r"]
# -dy as an open ending, not ng (2026-12-31): the vowel before it stays, and a bare consonant takes i, as before -y
DY_OPEN = {"codas": {"dy": OPEN}, "bare": FINAL_Y_VOWEL + OPEN,
           "rhymes": {("ee", "dy"): E_OR_I + OPEN, ("e", "dy"): VOWELS["e"] + OPEN, ("o", "dy"): O_AFTER_CONSONANT + OPEN}}
Y_OPEN = {"codas": {"y": OPEN}, "onsets": {"y": FINAL_Y_VOWEL}}
ZERO_ONSET = {"ia": "ya", "ian": "yan", "iang": "yang", "uan": "yuan", "uang": "wang"}  # pinyin for a rhyme with no onset; uan = yuan 元 (user 2026-12-23)
# keys (user 2026-12-23): canonical = aiin as pinyin ian, which is said [iɛn] (Wade-Giles nien): ian and ien are one sound; the others are the
# wiggles the sound similarity asks for to fit one variety (freq_candidates.py --dialect-fit, notes/theories/sloppy_dialects.md)
CANONICAL = "canonical"
LIQUID_OR_NASAL = "L"  # n, l or m: Min merges n- and l-
KEYS = {CANONICAL: {},
        "min": {"vowels": {"e": "i", "ee": "i"}, "rhymes": {("e", "dy"): "ing", ("ee", "dy"): "ing"}, "onsets": {"d": LIQUID_OR_NASAL}},
        "hakka": {"rhymes": {("e", "dy"): "ung", ("a", "in"): "on"}},
        "tang": {"rhymes": {("a", "iin"): "en"}},  # Tang nen ken, Cantonese nin gin: no i medial
        "south": {"codas": FINAL_LR["south"]},
        # the next word chooses -l or -r, so they may be one sound (user's choice 2026-12-31): one old stop, or one open ending as the control
        "l and r one stop": {"codas": {"l": "ˡ", "r": "ˡ"}}, "l and r both open": {"codas": {"l": "ʳ", "r": "ʳ"}},
        # o before l, k, t is dropped after -y, so -y ends in a vowel (user's choice 2026-12-31, notes/theories/o_joins_words.md): it is said
        # as i, or it only marks an open syllable; the o in front is a helping vowel, which the dialect test leaves out under every key
        "y is the vowel i": {"codas": {"y": FINAL_Y_VOWEL}, "onsets": {"y": FINAL_Y_VOWEL}},
        "y is an open ending": Y_OPEN, "dy is an open ending": DY_OPEN,
        "y and dy both open": DY_OPEN | Y_OPEN | {"codas": DY_OPEN["codas"] | Y_OPEN["codas"]},
        # k and t have the same neighbours (minimal_pairs.py), so they may be one consonant (user's choice 2026-12-31)
        "k and t both k": {"onsets": {"t": PLAIN_AFFRICATE_OR_K, "cth": "kʰ"}}, "k and t both t": {"onsets": {"k": "t", "ckh": "tʰ"}}}
_CANONICAL_TABLES = {"vowels": dict(VOWELS), "rhymes": list(RHYME_ENDINGS), "onsets": dict(ONSETS), "codas": dict(CODAS), "zero": dict(ZERO_ONSET), "bare": BARE_NG}


def use_key(name):
    """switch every reading to one key; the tables change in place, so all importers follow"""
    global BARE_NG
    changes = KEYS[name]
    BARE_NG = changes.get("bare", _CANONICAL_TABLES["bare"])
    for table, canonical in (("vowels", VOWELS), ("onsets", ONSETS), ("codas", CODAS)):
        canonical.clear()
        canonical.update(_CANONICAL_TABLES[table] | changes.get(table, {}))
    rhymes = changes.get("rhymes", {})
    RHYME_ENDINGS[:] = [(ending, rhymes.get(ending, sound)) for ending, sound in _CANONICAL_TABLES["rhymes"]]
    ZERO_ONSET.clear()
    ZERO_ONSET.update(_CANONICAL_TABLES["zero"] | {sound: "y" + sound for sound in rhymes.values() if sound.startswith("i")})  # pinyin ing = ying


# IPA mode (user 2026-12-23): a range per letter class, never one value; the warning goes with every IPA output
IPA_WARNING = ("IPA here is a range of sounds per letter class, not a reconstruction: the values are uncertain, and the language "
               "behind the script may have shifted its sounds consistently over the centuries without anyone noticing.")
IPA_SOUNDS = {PLAIN_AFFRICATE_OR_K + ASPIRATION_MARK: "kʰ~tsʰ~tɕʰ", PLAIN_AFFRICATE_OR_K: "k~g~ts~tɕ~tʂ", BREATHY: "x~h~tsʰ~tɕʰ",
              SIBILANT: "s~ʂ~ɕ", SIBILANT_SH: "s~ʂ~ɕ", NASAL_ONSET + ASPIRATION_MARK: "n~m", NASAL_ONSET: "n~m", LIQUID_OR_NASAL: "n~l~m",
              "ng": "ŋ", E_OR_I: "e~i", O_AFTER_CONSONANT: "u~o", "e": "ə", "ᵊ": "ə", O_SOUND: "(ʋ~j)i", "y": "j", FINAL_Y: "(n~ŋ~m)",
              "iang": "iaŋ", "yang": "jaŋ", "ian": "i{a~ɛ}n", "yan": "j{a~ɛ}n", "ᵑ": "(ŋ)", "ˡ": "(p~t~k~ʔ)", "ᵗ": "(p~t~k~ʔ)", "ʳ": "", SYLLABLE_BREAK: "."}
IPA_UNITS = sorted(IPA_SOUNDS, key=len, reverse=True)


def ipa(word):
    """the reading in IPA, ranges in braces"""
    reading, out = read(word), []
    while reading:
        unit = next((u for u in IPA_UNITS if reading.startswith(u)), reading[0])
        sound = IPA_SOUNDS.get(unit, unit)
        out.append(f"{{{sound}}}" if "~" in sound and sound[0] not in "(ij" else sound)
        reading = reading[len(unit):]
    return "/" + "".join(out) + "/"


# Loans are marked by hand (user 2026-12-23) until Chinese multi-syllable strings (为什么 weishenme) are checked;
# every other long word is read as Chinese syllables. Seed: the zodiac and star names argued in notes/beliefs.md.
LOANS = {"okary", "oteesed", "orchey", "osarsheeeo", "odairan", "otair", "otalef", "okeos"}
FOREIGN_MARKS = "‹›"
# rare signs read as variants of common ones (substitution + position test, 2026-12-21; statistics.md → Rare signs as variants)
VARIANT_SIGNS = str.maketrans({"b": "y", "u": "y", "j": "d", "x": "s"})
WORD_INITIAL_ONLY = {"y"}  # y opens a syllable only at the word start
LOAN_ENDINGS = {"y": "b", "l": "l", "r": "r"}  # inside a loan the last sign is a consonant: okary = ʿaqrab, alef, sartan


def eva_to_unicode():
    tree = ast.parse(UNICODE_TABLE.read_text())
    assignment = next(n for n in tree.body if isinstance(n, ast.Assign) and n.targets[0].id == "eva_to_unicode")
    return ast.literal_eval(assignment.value)


def with_rhyme(units):
    """replace a known word ending by one rhyme unit"""
    for ending, sound in RHYME_ENDINGS:
        if len(units) >= len(ending) and tuple(units[-len(ending):]) == ending:
            return units[:-len(ending)] + [RHYME_MARK + sound]
    if len(units) > 1 and units[-1] == "dy" and units[-2] in ONSETS:
        return units[:-1] + [RHYME_MARK + BARE_NG]
    return units


def flipped(units):
    """a + i (not the aiin/ain rhymes) is one vowel, read ia: the a/i flip"""
    out = []
    for unit in units:
        if unit == "i" and out and out[-1] == "a":
            out[-1] = "ai"
        else:
            out.append(unit)
    return out


PREFIX_PIECE = "prefix"


def unit_texts(word, units):
    """the EVA letters behind each read unit (variant signs kept as written)"""
    texts, at = [], 0
    for unit in units:
        length = len(unit) if not unit.startswith(RHYME_MARK) else len(word) - at
        texts.append(word[at:at + length])
        at += length
    return texts


def pieces(word):
    """[EVA letters, sound] per read unit, an aspiration joined to its consonant"""
    reading = read(word, keep_pieces := [])
    return keep_pieces if "".join(p[1] for p in keep_pieces) == reading else [[word, reading]]


def syllable_split(word):
    """[(EVA, reading)] per syllable: our syllable breaks and the o/qo prefix; loans stay whole"""
    if is_foreign(word):
        return [(word, shown(word))]
    out, units = [], pieces(word)
    for k, (eva, sound, *_) in enumerate(units):
        if not out or sound.startswith(SYLLABLE_BREAK) or (k == 1 and units[0][2:] == [PREFIX_PIECE]):
            out.append([eva, sound.removeprefix(SYLLABLE_BREAK)])
        else:
            out[-1][0] += eva
            out[-1][1] += sound
    return [tuple(s) for s in out]


SYLLABLE_NUCLEUS = re.compile(f"[aeiouəEU{O_SOUND}]|ng")


def certain_syllables(word):
    """syllable_split, but a piece without a vowel (a bare l, S or H) is not trusted as a syllable and stays joined to its neighbour"""
    out = []
    for eva, sound in syllable_split(word):
        is_prefix = not out and (sound == O_SOUND or sound.startswith("("))
        if out and not SYLLABLE_NUCLEUS.search(sound) or out and not out[-1][2] and not SYLLABLE_NUCLEUS.search(out[-1][1]):
            out[-1][0] += eva
            out[-1][1] += sound
        else:
            out.append([eva, sound, is_prefix])
    return [(eva, sound) for eva, sound, _ in out]


def read(word, keep_pieces=None):
    units = with_rhyme(flipped(UNITS.findall(word.translate(VARIANT_SIGNS))))
    texts = unit_texts(word, units)
    sounds, start = [], 0
    if (len(units) > 2 and units[0] in PREFIXES and units[1] in ONSETS) or (len(units) == 2 and units[0] in PREFIXES and units[1].startswith(RHYME_MARK)):  # o + final r is a vowel and coda; o + ain = article + yuan
        sounds, start = [PREFIX_SOUNDS.get(units[0], f"({units[0]})")], 1
        if keep_pieces is not None:
            keep_pieces.append([texts[0], sounds[0], PREFIX_PIECE])
    for i in range(start, len(units)):
        unit, last = units[i], i == len(units) - 1
        follows_vowel = i + 1 < len(units) and (units[i + 1] in VOWELS or units[i + 1].startswith(RHYME_MARK))
        inherent = "" if follows_vowel else INHERENT_VOWEL.get(unit, "")
        if unit.startswith(RHYME_MARK):
            rhyme = unit[len(RHYME_MARK):]
            sounds.append(ZERO_ONSET.get(rhyme, rhyme) if i == start else rhyme)
        elif i == start and unit in ONSETS:
            sounds.append(ONSETS[unit] + inherent)
        elif last and unit in CODAS:
            vowel = FINAL_Y_VOWEL if unit == "y" and CODAS[unit] != FINAL_Y_VOWEL and i > start and units[i - 1] not in VOWELS else ""
            sounds.append(vowel + CODAS[unit])
        elif unit == ASPIRATION and i > start and units[i - 1] in ONSETS:  # pch kch tch: the consonant is aspirated
            sounds[-1] = sounds[-1].removesuffix(INHERENT_VOWEL.get(units[i - 1], "")) + ASPIRATION_MARK
        elif unit in ONSETS and unit not in WORD_INITIAL_ONLY:  # a new syllable inside the word (Chinese has no clusters)
            sounds.append(SYLLABLE_BREAK + ONSETS[unit] + inherent)
        else:
            sound = O_AFTER_CONSONANT if unit == "o" and i > start else MEDIAL.get(unit, VOWELS.get(unit, unit))
            sounds.append(ZERO_ONSET.get(sound, sound) if i == start else sound)
        if keep_pieces is not None:
            if len(keep_pieces) == len(sounds):  # the unit changed the last sound (aspiration)
                keep_pieces[-1] = [keep_pieces[-1][0] + texts[i], sounds[-1]]
            else:
                keep_pieces.append([texts[i], sounds[-1]])
    return "".join(sounds)


def syllables(word):
    return read(word).count(SYLLABLE_BREAK) + 1


def is_foreign(word):
    return word in LOANS


def shown(word):
    reading = read(word)
    if not is_foreign(word):
        return reading
    loan = reading.replace(SYLLABLE_BREAK, "")  # loans are read as whole words, not syllables (user 2026-12-21)
    last = word.translate(VARIANT_SIGNS)[-1]
    if last in LOAN_ENDINGS and not word.endswith("dy") and loan.endswith(CODAS[last]):
        loan = loan.removesuffix(CODAS[last])
        loan = (loan.removesuffix(FINAL_Y_VOWEL) if last == "y" else loan) + LOAN_ENDINGS[last]
    return f"{FOREIGN_MARKS[0]}{loan}{FOREIGN_MARKS[1]}"


def candidate_characters(word):
    """Chinese characters proposed for this word in homonyms.WORDS (hypothetical; several = still open)"""
    from homonyms import WORDS  # late import: homonyms imports this module
    return [c for c, (words, *_rest) in WORDS.items() if word in words]


def glossed(word):
    characters = candidate_characters(word)
    return shown(word) + (" " + "/".join(characters) if characters else "")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("folios", nargs="+")
    parser.add_argument("--lines", type=int, default=5)
    parser.add_argument("--key", choices=KEYS, default=CANONICAL, help="reading key (canonical, or the wiggles for one variety)")
    parser.add_argument("--ipa", action="store_true", help="add the reading in IPA, as ranges")
    args = parser.parse_args()
    use_key(args.key)
    if args.ipa:
        print(IPA_WARNING)
    glyph = eva_to_unicode()
    lines = defaultdict(list)
    for t in tokens():
        if t.folio in args.folios:
            lines[(t.folio, t.line)].append(t.word)
    for folio in args.folios:
        for (f, number), words in sorted(lines.items(), key=lambda kv: kv[0][1]):
            if f != folio or number > args.lines:
                continue
            print(f"{f}.{number}")
            print("  " + " ".join("".join(glyph.get(c, c) for c in w) for w in words))
            print("  " + " ".join(words))
            print("  " + " ".join(glossed(w) for w in words))
            if args.ipa:
                print("  " + " ".join(ipa(w) for w in words))


if __name__ == "__main__":
    main()
