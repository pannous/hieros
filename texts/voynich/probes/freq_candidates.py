#!/usr/bin/env python3
"""Candidate characters for every word in dictionary.tsv, found by sound (user 2026-12-23).
Our reading of each syllable becomes a pattern (onset class, rhyme, ending class) and is matched against the common
characters of dicts/chinese.freq.tsv in modern Mandarin and in varieties near 1400 (Old Mandarin 1324, Min 1604, Wu 1853,
Tang) plus the southern varieties that keep old endings (Cantonese, Hakka, Min, Wu). -l needs a stopped syllable, -r an open one.
Only characters found in the old medical texts; one column per old variety, ranked by frequency in the old texts (OLD_TEXTS) and by the medical text that fits the word's typical section
(tf-idf outlier); the user's column "modern" gets modern Mandarin by the modern frequency list, for recognition. The best eight are kept.
usage: PYTHONPATH=. python3 freq_candidates.py [--filter-homonyms]   (writes the candidate columns of dictionary.tsv, prints a summary)
Refuses to write while dictionary.tsv has uncommitted changes (the user edits it): commit them first.
--filter-homonyms: one-off pass over the user's candidate homonyms; later re-additions by the user stand.
--dialect-fit: which variety fits the data best under our key (user 2026-12-23), free of hand-picked readings: the old texts read
in each variety give a frequency for each of our syllable classes, compared with the Voynich frequencies (all, A, B); control: the
variety's readings shuffled over its characters (same sound inventory, frequency link broken). Writes dialect_fit.out."""
import itertools
import json
import math
import re
import subprocess
import sys
from dataclasses import replace
from collections import Counter, defaultdict
from pathlib import Path

from bath_homophones import TEXTS
from chinese_varieties import CORE, HISTORICAL, readings, simplified
from entropy_languages import HAN, body
from recipe_syllables import pinyin
from homonyms import WORDS, glyphs
import read_aloud
from read_aloud import CANONICAL, KEYS, O_SOUND, is_foreign, read, syllable_split, use_key
from section_keywords import SECTIONS as SECTION_NAMES
from sound_similarity import LIQUID, MIN_SIMILARITY, ours, parts, patched, plain_ipa, prefix_confidence, report_unknown, similarity
from voynich_corpus import tokens

ROOT = Path(__file__).resolve().parent.parent
DICTIONARY = ROOT / "dictionary.tsv"
FREQUENCY = ROOT.parent.parent / "dicts" / "chinese.freq.tsv"
OLD_COLUMN_PREFIX = "by sound"  # earlier header names of these columns; now just the dialect (user 2026-12-23)
MODERN = "modern"  # the user's column: modern Mandarin pinyin, for recognition only; cells the user typed stay (user 2026-12-23)
# old frequency: the medical classics plus 西遊記 (c. 1590), the vernacular Ming text nearest to speech around 1400;
# writing was Classical or northern vernacular, so there is no separate frequency list per dialect: one old ranking, read in each dialect
MEDICAL_TEXTS = ["黃帝內經", "傷寒論", "本草"]
OLD_TEXTS = [*MEDICAL_TEXTS, "西遊記"]  # for the dictionary columns only: in a test the hero 行者 of the novel decides the rhyme of 行
# each column in the spelling its source uses (user 2026-12-23: pinyin only for Mandarin), toneless
VARIETY_NAMES = {"O": "Old Mandarin 1324 (IPA)", "N": "Min 1604 (IPA)", "W": "Wu 1853 (IPA)", "T": "Tang (IPA)", "C": "Cantonese (jyutping)",
                 "K": "Hakka (IPA)", "n": "Min today (Tâi-lô)", "D": "Dunhuang, Tibetan letters", "U": "NW, Old Uyghur letters"}
# modern northwest dialects: background for the tests, not dictionary columns (user 2026-12-23: "Modern NW tables")
NORTHWEST_TODAY = {"S": ("Dunhuang today (沙洲)", "沙洲 《敦煌方言志》1988，完全体.tsv"), "J": ("Jiuquan today", "酒泉.tsv"),
                   "Z": ("Zhangye today", "张掖.tsv"), "L": ("Lanzhou today", "蘭州.tsv")}
TESTED_NAMES = VARIETY_NAMES | {v: name for v, (name, _) in NORTHWEST_TODAY.items()}
ROMANIZED = ("C", "n")  # their tables write ng as ŋ; shown again as the romanization spells it
# the user's column of candidate homonyms keeps only characters most old dialects agree on, or that the context argues for
# (user 2026-12-23): listed in homonyms.py under this spelling with a standing (section, picture or theory note)
HOMONYMS = "comment / candidate homonyms"
MIN_AGREEING = 1  # of the seven old varieties: one fitting dialect is enough (user 2026-12-23; four dropped 上 under shody)
NUMERAL_ROW = re.compile(r"\d")
FILTER_FLAG = "--filter-homonyms"
FOCUS_COLUMNS = [VARIETY_NAMES["O"], VARIETY_NAMES["T"], VARIETY_NAMES["C"], MODERN]
BEST, PER_SYLLABLE = 8, 3  # four missed likely homonyms (chaiin: 前 千 錢 乾 先 鮮 閑 鹹; user 2026-12-23)
VARIETIES = {"O": HISTORICAL["Old Mandarin 1324"], "N": HISTORICAL["Min (Manila) 1604"], "W": HISTORICAL["Wu (Shanghai) 1853"],
             "T": CORE["Tang"], "C": CORE["Cantonese"], "K": CORE["Hakka (Meixian, 1900s)"], "n": CORE["Min (Taiwan)"],
             "D": HISTORICAL["Dunhuang, Tibetan letters"], "U": HISTORICAL["NW, Old Uyghur letters"], **{v: table for v, (_, table) in NORTHWEST_TODAY.items()}}
# modern Shanghai Wu is left out: it has merged -ŋ into -n and dropped most codas
# section → medical texts whose vocabulary it should share (sky, zodiac, cosmos: none, frequency alone)
SECTION_TEXTS = {"H": ["本草"], "P": ["本草", "傷寒論"], "S": ["傷寒論", "黃帝內經", "本草"], "B": ["傷寒論", "黃帝內經"], "T": ["黃帝內經"]}
MIN_SECTION_COUNT = 3
STOPS = ("p", "t", "k", "ʔ")
ROMANIZED_STOP = "h"  # Min and Wu romanizations write the glottal stop as final h
# clean endings (user 2026-12-23: "focus on -ng -ian -uang, where it's consistent between dialects"): the character must end in this
# nasal in every judge variety; Hakka, Min and Wu are no judges, they merge -n and -ŋ
CLEAN_CODAS = {**dict.fromkeys(["ian", "yan", "uan", "yuan", "an"], "n"), **dict.fromkeys(["eng", "Eng", "Ung", "ong", "iang", "yang", "uang", "wang"], "ŋ")}  # dy alone: no -ŋ in Mandarin 五
# (their vowels moved: Mandarin -ian is Tang -en, Cantonese -in, so they cannot judge the vowel without letting everything in)
MIN_CLEAN_COUNT = 5  # words shown in the focus list
FOCUS = Path(__file__).with_suffix(".out")
# the long tail (user 2026-12-23: rare words are our friends): every word seen at least RARE_MIN_COUNT times that dictionary.tsv
# lacks, in a generated file of its own (nobody edits it; rewritten on every run)
RARE = ROOT / "rare.tsv"
RARE_MIN_COUNT = 2
# what this script last wrote into the user's column: a cell is overwritten only while it still holds exactly that (or is empty)
FIT_FLAG, FIT_OUT, FIT_SHUFFLES, FIT_SEED = "--dialect-fit", Path(__file__).with_name("dialect_fit.out"), 5, 1
COMPARE_FLAG, COMPARE_OUT = "--compare-keys", Path(__file__).with_name("key_compare.out")
CALIBRATE_FLAG, CALIBRATE_OUT = "--calibrate", Path(__file__).with_name("fit_calibration.out")
CALIBRATION_VARIETY, CALIBRATION_NOISE, CALIBRATION_SEED = "K", (0, .3, .6, .9), 2  # positive control: Hakka read through our key
VARIANT_FLAG, VARIANT_OUT = "--compare-variants", Path(__file__).with_name("variant_compare.out")
GALLOWS = ("k", "t", "p", "f")
ASPIRATED = {"K": "kʰ", "t": "tʰ", "p": "pʰ", "f": "pʰ"}  # the benched gallows follow their letter
# wiggles the share comparison asks for (sound_shares.py, user 2026-12-23: test all four)
WIGGLES = {"d also b-, l also n- (Min m > b, n > l)": {"similarity": {"onsets": {"N": {"b": 1}, "l": {"n": 1}}}},
           "bare consonant carries i/ɨ": {"similarity": {"vowels": {"": ("iɨ", 1.3)}}},
           "first-line p/f an opener": {"openers": True}}
OPENER = re.compile(r"(?<!c)[pf](?!h)")
openers_stripped = False  # set by a variant: the first p/f of a paragraph-first-line word is an opening sign, not a sound
stops_stripped = False  # set by a variant: the signs of a stop are writing, not sounds
STOP_FLAG, STOP_OUT = "--compare-stops", Path(__file__).with_name("stop_compare.out")
STOP_KEYS = (CANONICAL, "y is an open ending", "y and dy both open")
KEY_FLAG = "--key"
GOOD_FIT = .6  # a Voynich syllable whose best character stays below this is poorly matched in that variety
GAP_SHOWN = 10  # gaps listed per variety and direction
WIGGLE_SHOWN = 8  # key changes proposed per variety
ORPHANS_SHOWN = 20
WIGGLE_MIN_COUNT = 50  # Voynich syllables at least this frequent vote for key changes
REVERSE_MIN_TOKENS = 20  # only Voynich syllables this frequent can account for a variety's syllable
WRITTEN = Path(__file__).with_suffix(".written.json")
EMPTY_CELLS = ("", "—")
LETTER_VARIETIES = ("D", "U")  # spellings in a foreign script of the time, not reconstructions
TIBETAN_PREFIX = re.compile(r"^(?:[ɦrsml]|(?!dz|dʑ)[bdg])+(?=[^aeiouɨəjwʰ])")  # prefix and superscript letters: brtan 旦 → tan
TIBETAN_SUBSCRIPT = re.compile(r"^[^aeiouɨəjw]+?([rl])(?=[aeiouɨə])")  # a root with subscript r/l is heard as the liquid: klu 樓, kʰri 立
LETTER_LIQUIDS = "rl"
LETTER_STOPS = "bdgptkqɣsxh"
ENDINGS = {"ˡ": "stop", "ʳ": "open", "ⁿ": "nasal"}
PINYIN_ONSETS = [("zh", "ts"), ("ch", "tsh"), ("sh", "s"), ("x", "s"), ("q", "tsh"), ("j", "ts"), ("c", "tsh"), ("z", "ts"), ("p", "ph"), ("t", "th"),
                 ("k", "kh"), ("b", "p"), ("d", "t"), ("g", "k")]
JYUTPING_ONSETS = [("ng", "ŋ"), ("gw", "kw"), ("kw", "khw"), ("c", "tsh"), ("z", "ts"), ("p", "ph"), ("t", "th"), ("k", "kh"), ("b", "p"), ("d", "t"), ("g", "k")]
VOWEL_SPELLINGS = [("aa", "a"), ("eoi", "oi"), ("eo", "o"), ("oe", "o"), ("yu", "y"), ("oo", "o"), ("ü", "y"), ("v", "y")]
TONE = str.maketrans("āáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ", "aaaaeeeeiiiioooouuuuüüüü")


def respelled(syllable, onsets):
    onset = next(((a, b) for a, b in onsets if syllable.startswith(a)), ("", ""))
    rest = syllable[len(onset[0]):]
    for a, b in VOWEL_SPELLINGS:
        rest = rest.replace(a, b)
    return onset[1] + rest.replace("ng", "ŋ")


def letters(spelling, variety):
    """a spelling in Tibetan or Old Uyghur letters (original material, user 2026-12-23) → (sound, stopped): the letters' values are left
    open where they are unknown: Tibetan prefix letters drop out of the onset, the a-chung ɦ inside a rhyme only separates vowels,
    final -r/-l (old -t in this dialect) is its own class, final stops and a post-final s mark a stopped syllable"""
    s = TIBETAN_SUBSCRIPT.sub(r"\1", TIBETAN_PREFIX.sub("", spelling)) if variety == "D" else spelling
    s = s[:1] + s[1:].replace("ɦ", "")
    if s[-1:] in LETTER_LIQUIDS and len(s) > 2:
        return plain_ipa(s[:-1]), LIQUID
    stopped = s[-1:] in LETTER_STOPS and len(s) > 2
    return plain_ipa(s.rstrip(LETTER_STOPS) if stopped else s), stopped


def plain(syllable, variety):
    """(sound without its stop, stopped?) in one spelling for all varieties"""
    if variety in LETTER_VARIETIES:
        return letters(syllable, variety)
    if variety == "C":
        s = respelled(syllable, JYUTPING_ONSETS)
    elif variety == "M":
        s = re.sub("^y(?=[iu])|^w(?=u)", "", syllable)
        s = respelled(re.sub("^y", "i", re.sub("^w", "u", s)), PINYIN_ONSETS)
    elif variety in "nw":
        s = respelled(syllable.replace("chh", "tsh").replace("ch", "tsh" if variety == "w" else "ts").replace("c", "ts"), [])
    else:
        s = plain_ipa(syllable)
    stopped = syllable.endswith(STOPS) or (variety in "nwW" and syllable.endswith(ROMANIZED_STOP) and len(syllable) > 2)
    return (s[:-1] if stopped and s[-1:] in "ptkhʔ" else s), stopped


def clean_coda(sound):
    """the nasal ending our reading names clearly (-n or -ŋ), or None"""
    parsed = ours(sound)
    return parsed and CLEAN_CODAS.get(parsed[-1])


def frequency_list():
    rows = [line.split("\t") for line in FREQUENCY.read_text().splitlines() if line.count("\t") >= 3]
    mandarin = pinyin()  # Unihan: the pinyin column of the frequency list is not always clean
    ranks = {}
    for r in rows:
        if r[0].isdigit() and len(r[1]) == 1:
            ranks.setdefault(r[1], int(r[0]))
    # the list is simplified, the old texts traditional: a traditional character takes its simplified form's rank (見 ← 见)
    ranks |= {old: min(ranks[new], ranks.get(old, ranks[new])) for old, new in simplified().items() if new in ranks}
    return {c: (rank, mandarin[c]) for c, rank in ranks.items() if c in mandarin}


def section_of(word, sections, totals):
    """the section where the word stands out most (share there / share overall)"""
    own = sections[word]
    if own.total() < MIN_SECTION_COUNT:
        return None
    return max(own, key=lambda s: own[s] / totals[s])


def text_shares():
    out = {}
    for section, names in SECTION_TEXTS.items():
        counts = Counter("".join(HAN.findall("".join(body(TEXTS[n]) for n in names))))
        total = counts.total()
        out[section] = {c: 10_000 * n / total for c, n in counts.items()}
    return out


_FOUND = {}


def candidates(sound, section, variety, ranks, sounds, shares, confidence=1):
    """cached: many words share their syllables"""
    key = (sound, section, variety, id(ranks), confidence)
    if key not in _FOUND:
        _FOUND[key] = fresh_candidates(sound, section, variety, ranks, sounds, shares, confidence)
    return _FOUND[key]


def fresh_candidates(sound, section, variety, ranks, sounds, shares, confidence=1):
    """characters whose reading in this variety is similar enough to our syllable, best first (similarity × (frequency in the
    ranking list + section fit))"""
    scored = []
    for c, rank in ranks.items():
        if variety not in sounds[c]:
            continue
        fit = confidence * similarity(sound, variety, *sounds[c][variety])
        if fit >= MIN_SIMILARITY:
            scored.append((fit * (math.log10(len(ranks) / rank) + math.log10(1 + shares.get(section, {}).get(c, 0))), c))
    return [c for _, c in sorted(scored, reverse=True)]


def shown(found, spelled, n):
    """the first n distinct entries (simplified forms can merge two characters: 麵 面 → 面 mian)"""
    return " / ".join(list(dict.fromkeys(spelled[c] for c in found))[:n])


def modern_form(character, mandarin, to_simplified=simplified()):
    """the simplified character when it keeps the reading (乾 qián stays, 乾 → 干 is only gān)"""
    new = to_simplified.get(character, character)
    return new if mandarin.get(new, "").split("/")[0] == mandarin.get(character, "").split("/")[0] else character


def numeral_text(characters, spelled):
    """'二/兩' → '二 ɲi / 兩 ljaŋ' in one variety's spelling; ? where the variety has no reading"""
    def reading(c):
        return spelled[c].split(" ", 1)[1] if c in spelled else "?"
    return " / ".join(f"{numeral} {' '.join(reading(c) for c in numeral)}" for numeral in characters.split("/") if numeral)


def ranked(counts):
    return {c: k for k, (c, _) in enumerate(counts.most_common(), 1)}


def votes(word, columns, section, sounds, shares):
    """how many old varieties each character fits the word's single syllable in; None for longer or unreadable words"""
    if is_foreign(word):
        return None
    split = [s for _, s in syllable_split(word)]
    syllables = [s for s in split if not (s == O_SOUND or s.startswith("("))]
    if len(syllables) != 1 or not ours(syllables[0]):
        return None
    confidence = prefix_confidence(split)
    return Counter(c for variety, ranks, _ in columns.values() for c in candidates(syllables[0], section, variety, ranks, sounds, shares, confidence))


def supported_by(word, fits):
    """character → True when enough old varieties fit it or homonyms.py argues for it"""
    return lambda c: fits[c] >= MIN_AGREEING or by_context(word, c)


def by_context(word, character):
    spellings, _, standing = WORDS.get(character, ([], "", ""))
    return word in spellings and bool(standing)


def filtered_homonyms(cell, supported):
    """(the user's entries that most dialects or the context support, dropped entries); new characters go only to the dialect columns"""
    entries = [e for e in cell.split(" / ") if e.strip()]
    def entry_stays(entry):
        characters = "".join(HAN.findall(entry))
        return not characters or any(supported(c) for c in characters)
    kept = [e for e in entries if entry_stays(e)]
    return " / ".join(kept), [e.strip() for e in entries if e not in kept]


def cell_text(word, column, section, sounds, shares):
    """the candidates of one column for one word; several syllables get their own short lists"""
    variety, ranks, spelled = column
    if is_foreign(word):
        return "‹loan›"
    split = [s for _, s in syllable_split(word)]
    syllables = [s for s in split if not (s == O_SOUND or s.startswith("("))] or split
    confidence = prefix_confidence(split) if syllables != split else 1
    found = {s: candidates(s, section, variety, ranks, sounds, shares, confidence) for s in syllables}
    if len(syllables) == 1:
        return shown(found[syllables[0]], spelled, BEST) or "—"
    return " · ".join(f"{s}: {shown(found[s], spelled, PER_SYLLABLE) or '—'}" for s in syllables)


def setup(texts=MEDICAL_TEXTS):
    """frequencies, readings of every character in every variety, the candidate columns, where each Voynich word occurs, and the character counts of the texts"""
    shares = text_shares()
    old_counts = Counter("".join(HAN.findall("".join(body(TEXTS[n]) for n in texts))))
    modern = frequency_list()
    tables = {v: readings(t) for v, t in VARIETIES.items()}
    mandarin = pinyin()
    pool = set(old_counts) | set(modern)
    sounds = {c: ({"M": plain(mandarin[c].split("/")[0], "M")} if c in mandarin else {})
              | {v: plain(table[c], v) for v, table in tables.items() if table.get(c)} for c in pool}
    old_ranks = ranked(old_counts)
    classical = set(old_counts)
    columns = {name: (v, old_ranks, {c: f"{c} {s.replace('ŋ', 'ng') if v in ROMANIZED else s}" for c, s in tables[v].items()})
               for v, name in VARIETY_NAMES.items()}
    # modern Mandarin only for recognition: the frequency list, restricted to characters the old texts use (no 的 们 她)
    columns[MODERN] = ("M", {c: rank for c, (rank, _) in modern.items() if c in classical}, {c: f"{modern_form(c, mandarin)} {p.split('/')[0]}" for c, (_, p) in modern.items()})
    sections, totals = defaultdict(Counter), Counter()
    for t in tokens():
        sections[t.word][t.I] += 1
        totals[t.I] += 1
    return shares, sounds, columns, sections, totals, old_counts


def main():
    shares, sounds, columns, sections, totals, old_counts = setup(OLD_TEXTS)
    if subprocess.run(["git", "diff", "--quiet", "HEAD", "--", DICTIONARY], cwd=ROOT).returncode:
        sys.exit(f"{DICTIONARY} has uncommitted changes (the user's?): commit them first, then rerun")
    filter_homonyms = FILTER_FLAG in sys.argv[1:]
    written = json.loads(WRITTEN.read_text()) if WRITTEN.exists() else {}
    written_now = {}
    lines = DICTIONARY.read_text().split("\n")
    header = lines[0].split("|")
    ours = [k for k, name in enumerate(header) if name in VARIETY_NAMES.values() or name.startswith(OLD_COLUMN_PREFIX)]
    first = ours[0] if ours else len(header)
    modern_column = columns.pop(MODERN)
    header[first:first + len(ours)] = list(columns)
    modern_position, homonyms_position = header.index(MODERN), header.index(HOMONYMS)
    dropped = []
    lines[0] = "|".join(header)
    filled, kept, focus = 0, 0, []
    for k, line in enumerate(lines[1:], 1):
        cells = line.split("|")
        word = cells[0]
        if NUMERAL_ROW.match(word) and len(cells) > 3:  # numerals: their character is known, each dialect's reading of it
            cells += [""] * (first - len(cells))
            cells[first:first + len(ours)] = [numeral_text(cells[3], column[2]) for column in columns.values()]
            lines[k] = "|".join(cells)
            continue
        if not re.fullmatch("[a-z]+", word) or len(cells) < 4 or not cells[3].isdigit() or int(cells[3]) != sections[word].total():
            continue  # key and numeral rows: their count is a sign count, not a word count
        cells += [""] * (first - len(cells))
        section = section_of(word, sections, totals)
        texts = {name: cell_text(word, column, section, sounds, shares) for name, column in columns.items()}
        cells[first:first + len(ours)] = texts.values()
        texts[MODERN] = cell_text(word, modern_column, section, sounds, shares)
        fits = votes(word, columns, section, sounds, shares)
        if filter_homonyms and fits is not None:
            cells[homonyms_position], lost = filtered_homonyms(cells[homonyms_position], supported_by(word, fits))
            dropped += [f"{word}\t{cells[2]}\t{e}" for e in lost]
        current = cells[modern_position].strip()
        if current in EMPTY_CELLS or current in (written.get(word), texts[MODERN]):
            cells[modern_position] = written_now[word] = texts[MODERN]
        else:
            kept += 1
        lines[k] = "|".join(cells)
        filled += 1
        if not is_foreign(word) and clean_coda(syllable_split(word)[-1][1]) and int(cells[3]) >= MIN_CLEAN_COUNT and len([s for e, s in syllable_split(word) if s != O_SOUND and not s.startswith("(")]) == 1:
            focus.append("\t".join([word, cells[1], cells[2], cells[3], str(section and SECTION_NAMES.get(section, section))]
                                   + [texts[name] for name in FOCUS_COLUMNS]))
    DICTIONARY.write_text("\n".join(lines))
    WRITTEN.write_text(json.dumps(written_now, ensure_ascii=False, indent=0))
    FOCUS.write_text("clean endings in our reading (-ng, -ian, -uan)\n"
                     + "\t".join(["EVA", "glyphs", "reading", "count", "section", *FOCUS_COLUMNS]) + "\n" + "\n".join(focus) + "\n"
                     + f"\ndropped from '{HOMONYMS}': fits fewer than {MIN_AGREEING} old dialects, no argument in homonyms.py\n"
                     + "\n".join(dropped) + "\n")
    print(f"{filled} words filled in {DICTIONARY.name}; {kept} cells the user typed in '{MODERN}' kept")
    in_dictionary = {line.split("|")[0] for line in lines}
    rare = sorted((w for w, where in sections.items() if where.total() >= RARE_MIN_COUNT and w not in in_dictionary),
                  key=lambda w: (-sections[w].total(), w))
    rows = ["|".join(["EVA", "glyphs", "reading", "count", "section", *VARIETY_NAMES.values(), MODERN])]
    unglyphed = []
    for word in rare:
        section = section_of(word, sections, totals) or sections[word].most_common(1)[0][0]  # too rare to stand out: where it occurs
        try:
            drawn = glyphs(word)
        except StopIteration:  # a sign the glyph table lacks (homonyms.glyphs): shown as ? and reported below
            drawn = "?"
            unglyphed.append(word)
        rows.append("|".join([word, drawn, read(word), str(sections[word].total()), str(section and SECTION_NAMES.get(section, section))]
                             + [cell_text(word, column, section, sounds, shares) for name, column in columns.items() if name != MODERN]
                             + [cell_text(word, modern_column, section, sounds, shares)]))
    RARE.write_text("\n".join(rows) + "\n")
    print(f"{len(rare)} long-tail words written to {RARE.name}")
    if unglyphed:
        print(f"{len(unglyphed)} words with signs missing from the glyph table (homonyms.glyphs): {' '.join(unglyphed)}")


# signs of a stop (ending_choice.py --stops): dy or y after l, r, a dy alone, and the words in -m and -g, at a line end or before a drawing
STOP_SIGN = re.compile(r"^dy$|(?<=[lr])d?y$|^.*[mg]$")


def without_stop_signs():
    """the tokens, with the sign of a stop taken off the last word of each stretch; a word that is nothing else is left out"""
    running = list(tokens())
    for t, following in zip(running, running[1:] + [None]):
        stop = t.locus == "P" and (following is None or following.after_gap or (following.folio, following.line) != (t.folio, t.line))
        if (word := STOP_SIGN.sub("", t.word) if stop else t.word):
            yield replace(t, word=word)


def voynich_classes(language=None):
    """our readable syllables, counted over the running text (prefixes and the bare o sound left out; a prefixed word weighs less)"""
    counts = Counter()
    for t in without_stop_signs() if stops_stripped else tokens():
        if (language and t.L != language) or not re.fullmatch("[a-z]+", t.word) or is_foreign(t.word):
            continue
        word = OPENER.sub("", t.word, count=1) if openers_stripped and t.para_start else t.word
        if not word:
            continue
        split = [s for _, s in syllable_split(word)]
        for s in split:
            if s != O_SOUND and not s.startswith("(") and ours(s):
                counts[s.strip("·")] += prefix_confidence(split)
    return counts


def class_distribution(fits, char_counts):
    """share of each syllable class in the old texts: a character counts in every class its reading fits, weighted by the similarity"""
    mass = Counter()
    for c, n in char_counts.items():
        for s, weight in fits.get(c, {}).items():
            mass[s] += n * weight
    total = mass.total()
    return {s: m / total for s, m in mass.items()}


def ranks_of(values):
    order = sorted(range(len(values)), key=values.__getitem__)
    out = [0.0] * len(values)
    for r, k in enumerate(order):
        out[k] = r
    return out


def rank_correlation(a, b):
    ra, rb = ranks_of(a), ranks_of(b)
    ma, mb = sum(ra) / len(ra), sum(rb) / len(rb)
    cov = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    return cov / math.sqrt(sum((x - ma) ** 2 for x in ra) * sum((y - mb) ** 2 for y in rb))


def agreement(shares, voynich):
    """(overlap = summed minimum of the two distributions, rank correlation over all our classes, Voynich share with no character)"""
    total = voynich.total()
    classes = list(voynich)
    q = [voynich[s] / total for s in classes]
    p = [shares.get(s, 0) for s in classes]
    return sum(map(min, p, q)), rank_correlation(p, q), sum(qs for ps, qs in zip(p, q) if not ps)


def variety_gaps(name, variety, scores, by_reading, counts, voynich):
    """both directions of what a variety lacks: frequent Voynich syllables without a good character, frequent syllables
    of the variety's texts that no frequent Voynich syllable writes"""
    best = {s: max(((row[s], r) for r, row in scores.items()), key=lambda pair: pair[0]) for s in voynich}
    total = voynich.total()
    graded = sum(n * best[s][0] for s, n in voynich.items()) / total
    poor = [(n, s) for s, n in voynich.items() if best[s][0] < GOOD_FIT]
    mass = {r: sum(counts[c] for c in chars) for r, chars in by_reading.items()}
    frequent = [s for s, n in voynich.items() if n >= REVERSE_MIN_TOKENS]
    heard = {r: max(scores[r][s] for s in frequent) for r in mass}
    unheard = sorted(((m, r) for r, m in mass.items() if heard[r] < MIN_SIMILARITY), reverse=True)
    text = sum(mass.values())

    def example(r):
        return "".join(sorted(by_reading[r], key=counts.get, reverse=True)[:3])
    wiggles = Counter()
    for s, n in voynich.items():
        if n >= WIGGLE_MIN_COUNT and best[s][0] < 1:
            for part, ours_, theirs_, score in parts(s, variety, *best[s][1]):
                if score < 1:
                    wiggles[part, ours_, theirs_] += n * (1 - score)
    weight = sum(wiggles.values()) or 1
    return {s: fit for s, (fit, _) in best.items()}, graded, "\n".join([
        f"## {name}: Voynich matched at {graded:.2f} on average (best character per syllable, by tokens); "
        f"{sum(n for n, _ in poor) / total:.0%} of Voynich syllables below {GOOD_FIT}; {sum(m for m, _ in unheard) / text:.0%} of the variety's text unwritten",
        "   Voynich syllables it lacks: " + "  ".join(f"{s} {round(n)}×→{best[s][1][0]} {best[s][0]:.2f}" for n, s in sorted(poor, reverse=True)[:GAP_SHOWN]),
        "   key wiggles that would make it fit (part: ours → theirs, share of the missing fit): "
        + "  ".join(f"{part}: {a} → {b} {w / weight:.0%}" for (part, a, b), w in wiggles.most_common(WIGGLE_SHOWN)),
        "   its syllables Voynich lacks: " + "  ".join(f"{r[0]}{'ˀ' if r[1] else ''} {example(r)} {m / text:.1%}" for m, r in unheard[:GAP_SHOWN]), ""])


def orphans(best, voynich):
    """the frequent Voynich syllables the old varieties match worst, even taking the best variety for each (Mandarin today left out)"""
    old = [name for name in best if name in VARIETY_NAMES.values()]
    total = voynich.total()
    top = {s: max(old, key=lambda name: best[name][s]) for s, n in voynich.items() if n >= WIGGLE_MIN_COUNT}
    rows = sorted(top, key=lambda s: best[top[s]][s])[:ORPHANS_SHOWN]
    below = sum(n for s, n in voynich.items() if s in top and best[top[s]][s] < GOOD_FIT)
    return "\n".join([f"## The {ORPHANS_SHOWN} frequent Voynich syllables (at least {WIGGLE_MIN_COUNT}×) worst matched even by their best old variety "
                      f"({below / total:.1%} of syllables have no variety at {GOOD_FIT} or better)"]
                     + [f"   {s} {round(voynich[s])}×: best {best[top[s]][s]:.2f} in {top[s]}" for s in rows])


def fit_key(sounds, old_counts, voynich=None):
    """the dialect test under the key in use: (table lines, gap texts, best fit per variety and syllable, summary per variety);
    `voynich` replaces the Voynich syllable counts (calibration)"""
    import random
    voynich = voynich or {"all": voynich_classes(), "A": voynich_classes("A"), "B": voynich_classes("B")}
    classes = set().union(*voynich.values())
    rng = random.Random(FIT_SEED)
    gaps, best, summary = [], {}, {}
    lines = ["Which variety fits under our key: old texts (" + ", ".join(MEDICAL_TEXTS) + ") read in each variety → share of each of our "
             f"{len(classes)} syllable classes, against the Voynich shares. overlap = summed minimum (1 = same), ρ = rank correlation, "
             f"none = Voynich share with no fitting character; shuffled = readings shuffled over the variety's characters, mean of {FIT_SHUFFLES}.", ""]
    lines.append(f"{'variety':28} {'coverage':>8} | " + " | ".join(f"{k:^31}" for k in voynich))
    lines.append(f"{'':28} {'':>8} | " + " | ".join(f"{'overlap ρ none  shuffled ov ρ':^31}" for _ in voynich))
    for v, name in {"M": "Mandarin today (control)", **TESTED_NAMES}.items():
        readable = {c: sounds[c][v] for c in old_counts if v in sounds.get(c, {})}
        by_reading = defaultdict(list)
        for c, r in readable.items():
            by_reading[r].append(c)
        scores = {r: {s: similarity(s, v, *r) for s in classes} for r in by_reading}
        reading_fits = {r: {s: w for s, w in row.items() if w >= MIN_SIMILARITY} for r, row in scores.items()}
        fits = {c: reading_fits[r] for c, r in readable.items()}
        counts = {c: old_counts[c] for c in readable}
        real = class_distribution(fits, counts)
        shuffled = []
        for _ in range(FIT_SHUFFLES):
            moved = list(fits.values())
            rng.shuffle(moved)
            shuffled.append(class_distribution(dict(zip(fits, moved)), counts))
        coverage = sum(counts.values()) / old_counts.total()
        cells, lifts = [], {}
        for part, counts_v in voynich.items():
            ov, rho, none = agreement(real, counts_v)
            controls = [agreement(sh, counts_v) for sh in shuffled]
            ov_control, rho_control = (sum(c[k] for c in controls) / FIT_SHUFFLES for k in (0, 1))
            cells.append(f"{ov:.3f} {rho:+.2f} {none:4.0%}  {ov_control:.3f} {rho_control:+.2f}")
            lifts[part] = ov - ov_control
            if part == "all":
                summary[name] = (ov, ov_control, rho, rho_control)
        lines.append(f"{name:28} {coverage:8.0%} | " + " | ".join(cells))
        print(lines[-1], flush=True)
        best[name], graded, text = variety_gaps(name, v, scores, by_reading, counts, voynich["all"])
        per_part = {part: (sum(n * best[name][s] for s, n in counts_v.items()) / counts_v.total(), lifts[part]) for part, counts_v in voynich.items()}
        summary[name] = (graded, *summary[name], per_part)
        gaps.append(text)
    gaps.append(orphans(best, voynich["all"]))
    return lines, gaps, best, summary


def dialect_fit():
    _, sounds, _, _, _, old_counts = setup()
    lines, gaps, _, _ = fit_key(sounds, old_counts)
    FIT_OUT.write_text("\n".join(lines + [""] + gaps) + "\n")
    report_unknown()


def gallows_variants():
    """every other assignment of the four gallows sounds to the four letters (stop_permutations.py did this by meaning)"""
    canonical = [read_aloud.ONSETS[g] for g in GALLOWS]
    for order in itertools.permutations(canonical):
        if list(order) != canonical:
            onsets = dict(zip(GALLOWS, order)) | {f"c{g}h": ASPIRATED[s] for g, s in zip(GALLOWS, order)}
            yield "gallows " + " ".join(f"{g}={s}" for g, s, c in zip(GALLOWS, order, canonical) if s != c), {"key": {"onsets": onsets}}


def run_variant(name, spec, sounds, old_counts):
    global openers_stripped, stops_stripped
    KEYS.setdefault(name, spec.get("key", {}))
    use_key(name)
    openers_stripped, stops_stripped = spec.get("openers", False), spec.get("stops", False)
    _FOUND.clear()
    try:
        with patched(spec.get("similarity", {})):
            return fit_key(sounds, old_counts)[3]
    finally:
        use_key(CANONICAL)
        openers_stripped = stops_stripped = False


def compare(specs, out, title):
    """the dialect test under each variant; a variant built for one variety raises that variety's match by construction,
    the frequency agreement against the shuffled control is the fairer measure"""
    _, sounds, _, _, _, old_counts = setup()
    results = {}
    for name, spec in specs.items():
        print(f"variant {name}", flush=True)
        results[name] = run_variant(name, spec, sounds, old_counts)
    names = list(results[CANONICAL])
    old = [n for n in names if n not in (VARIETY_NAMES["O"], "Mandarin today (control)")]

    def mean(name, value):
        return sum(value(results[name][v]) for v in old) / len(old)

    ranked_names = sorted(results, key=lambda k: -mean(k, lambda r: r[0]))
    lines = [title, "match = best character per Voynich syllable, averaged over tokens; Δov / Δρ = overlap / rank correlation minus the "
             f"shuffled control; means over the {len(old)} old varieties without Old Mandarin", "",
             f"{'variant':44} {'match':>6} {'Δov':>7} {'Δρ':>7} | " + " ".join(f"{n.split()[0][:9]:>9}" for n in old)]
    for k in ranked_names:
        lines.append(f"{k:44} {mean(k, lambda r: r[0]):6.3f} {mean(k, lambda r: r[1] - r[2]):+7.3f} {mean(k, lambda r: r[3] - r[4]):+7.3f} | "
                     + " ".join(f"{results[k][n][0]:9.3f}" for n in old))
    lines += ["", "overlap minus its shuffled control, per variety"]
    lines += [f"{k:44} {'':22} | " + " ".join(f"{results[k][n][1] - results[k][n][2]:+9.3f}" for n in old) for k in ranked_names]
    for language in "AB":
        for column, title in enumerate(("match", "overlap minus its shuffled control")):
            lines += ["", f"Currier {language} alone: {title}, mean and per variety"]
            lines += [f"{k:44} {mean(k, lambda r: r[-1][language][column]):+22.3f} | "
                      + " ".join(f"{results[k][n][-1][language][column]:+9.3f}" for n in old) for k in ranked_names]
    out.write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    report_unknown()


def compare_keys():
    compare({key: {} for key in KEYS}, COMPARE_OUT, "Keys compared (freq_candidates.py --compare-keys)")


def compare_stops():
    specs = {CANONICAL: {}} | {k + mark: {"key": KEYS[k], "stops": bool(mark)} for k in STOP_KEYS for mark in ("", ", no stop signs")}
    compare(specs, STOP_OUT, "Stop signs left out (freq_candidates.py --compare-stops)")


def compare_variants():
    compare({CANONICAL: {}} | WIGGLES | dict(gallows_variants()), VARIANT_OUT,
            "Variants compared (freq_candidates.py --compare-variants): the four wiggles from sound_shares.py and every other gallows assignment")


def character_classes(variety, sounds, characters, classes):
    """how our key would write each character if the language were `variety`: character → our best-matching syllable
    (a tie goes to the class listed first, so pass `classes` in a fixed order)"""
    return {c: max(classes, key=lambda s: similarity(s, variety, *sounds[c][variety])) for c in characters if variety in sounds.get(c, {})}


def encoded_classes(variety, sounds, old_counts, classes, noise, rng):
    """the old texts as our key would write them if the language were `variety`; a share `noise` of the tokens goes to a random
    syllable drawn from the real Voynich distribution"""
    real = voynich_classes()
    pool, weights = list(real), list(real.values())
    counts = Counter()
    for c, best in character_classes(variety, sounds, old_counts, classes).items():
        kept = round(old_counts[c] * (1 - noise))
        counts[best] += kept
        counts.update(rng.choices(pool, weights, k=old_counts[c] - kept))
    return counts


def calibrate():
    """positive control for the dialect test (user 2026-12-23 verdict question): does Δρ rise when the text really is the variety?"""
    import random
    _, sounds, _, _, _, old_counts = setup()
    classes = list(voynich_classes())
    rng = random.Random(CALIBRATION_SEED)
    results = {}
    for noise in CALIBRATION_NOISE:
        print(f"noise {noise}", flush=True)
        fake = encoded_classes(CALIBRATION_VARIETY, sounds, old_counts, classes, noise, rng)
        results[noise] = fit_key(sounds, old_counts, {"all": fake})[3]
    results["Voynich"] = fit_key(sounds, old_counts, {"all": voynich_classes()})[3]
    names = list(results["Voynich"])
    lines = [f"Calibration (freq_candidates.py --calibrate): the old texts read in {VARIETY_NAMES[CALIBRATION_VARIETY]} and written with our key, "
             "a share of tokens randomised; then the same dialect test. Δρ / Δov = rank correlation / overlap minus the shuffled control.", "",
             f"{'variety':28} | " + " | ".join(f"{('noise ' + format(k, '.0%')) if k != 'Voynich' else k:^16}" for k in results),
             f"{'':28} | " + " | ".join(f"{'Δov    Δρ':^16}" for _ in results)]
    for name in names:
        lines.append(f"{name:28} | " + " | ".join(f"{r[name][1] - r[name][2]:+.3f} {r[name][3] - r[name][4]:+.3f}".center(16) for r in results.values()))
    CALIBRATE_OUT.write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


def chosen_key():
    """--key NAME from the command line, canonical otherwise"""
    args = sys.argv[1:]
    return args[args.index(KEY_FLAG) + 1] if KEY_FLAG in args else CANONICAL


if __name__ == "__main__":
    use_key(chosen_key())
    if COMPARE_FLAG in sys.argv[1:]:
        compare_keys()
    elif CALIBRATE_FLAG in sys.argv[1:]:
        calibrate()
    elif STOP_FLAG in sys.argv[1:]:
        compare_stops()
    elif VARIANT_FLAG in sys.argv[1:]:
        compare_variants()
    elif FIT_FLAG in sys.argv[1:]:
        dialect_fit()
    else:
        main()
