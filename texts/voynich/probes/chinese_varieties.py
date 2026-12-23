#!/usr/bin/env python3
"""Readings of Chinese characters in many varieties (user 2026-12-22: always include Min, Wu and Hakka).
Sources: about 1,900 dialect tables of the open 漢字音典 (MIT, github.com/osfans/MCPDict, tools/tables/data) in
probes/data/mcpdict, its mcpdict.db for Taiwan Min (mn) and Shanghai Wu (sh).
readings(table) → {character: syllable in IPA without tone}; the first reading of a character counts."""
import re
import sqlite3
import unicodedata
import zipfile
from collections import Counter
from functools import lru_cache

from entropy_languages import DATA

FOLDER = DATA / "mcpdict"
DATABASE = FOLDER / "mcpdict.db"
# the core set every Chinese match attempt includes beside the Unihan varieties
CORE = {"Min (Taiwan)": "db:mn", "Wu (Shanghai)": "db:sh", "Hakka (Meixian, 1900s)": "1900s梅惠客家話字表.tsv",
        "Cantonese": "db:ct", "Tang": "盛唐.tsv"}  # Cantonese and Tang: user 2026-12-22
HISTORICAL = {"Late Tang": "中唐.tsv", "Dunhuang, Tibetan letters": "藏文唐宋西北方音.tsv", "Old Mandarin 1324": "中原音韻.tsv", "NW, Old Uyghur letters": "突厥-回鶻文唐宋西北方音.tsv",
              "Wu (Shanghai) 1853": "1853上海.tsv", "Min (Manila) 1604": "1604马尼拉漳州2026-06-22.tsv"}
# sounds a European would not keep apart, merged
EAR = {**dict.fromkeys("ɿʅɯɨɪʮʯ", "i"), **dict.fromkeys("əɤɛɘɜᴇ", "e"), **dict.fromkeys("ɔɒøœ", "o"),
       **dict.fromkeys("ɑæɐʌ", "a"), "ʊ": "u", "ʏ": "y", "ɲ": "n", "ȵ": "n", "ɳ": "n", "ʰ": "h", "ʔ": "",
       **dict.fromkeys("ʂɕʃ", "s"), **dict.fromkeys("xχɣɦħ", "h"), **dict.fromkeys("ʐʑɻɹʒ", "r"), "ʋ": "v", "β": "v",
       "ɓ": "b", "ɗ": "d", "ɬ": "l", "ɡ": "g", "ȶ": "t", "ʦ": "ts", "ʨ": "ts", "ʧ": "ts",
       "ˠ": "", "ʲ": "", "ʷ": "u", "ʁ": "h", "ɴ": "ŋ"}
VOWELS = set("aeiouy")
HAN = "\u3400-\u9fff"
TONES = re.compile(r"[\d¹²³⁴⁵⁶⁷⁸⁹⁰˥˦˧˨˩꜀-꜏()\[\]*|/ˀ'’ʼ`-]")
SYLLABLE = re.compile(r"^[^\W\d_]{1,7}$")
VOWEL = re.compile("[aeiouyɑɐɒæəɛɜɤɔɨɯɿʅɪʊʏøœʌʮʯ]|[mnŋ]$")
INITIAL = re.compile(rf"^(?!.*[aeiouyɑɐɒæəɛɜɤɔɨɯɿʅɪʊʏøœʌʮʯ{HAN}])[^\W\d_][^\d\s]{0,4}$")
HEADER_ROWS = 2
ZERO = ("0", "∅", "ø", "Ø", "零")  # no initial consonant
RIME_ROW = re.compile(r"^([^\t\[［]{0,6})\t?\s*(?=[\[［])")
TONED_ROW = re.compile(rf"^([^\W\d_{HAN}]+\d+)(?=[{HAN}])")  # tsɿ55资姿咨
NOTE = re.compile(r"\{[^}]*\}|（[^）]*）|\([^)]*\)|〔[^〕]*〕")
OTHER_NOTES = re.compile(r"（[^）]*）|\([^)]*\)|〔[^〕]*〕")  # every note but the {} one, which carries the citations
CHARACTER_NOTE = re.compile(rf"([{HAN}])(\{{[^}}]*\}})?")
CITATION = re.compile(r"\d+\.\d+")  # a manuscript place, page.line


def without_tone(syllable):
    marked = unicodedata.normalize("NFD", syllable.strip().split(",")[0].split("/")[0].replace("'", "ʰ"))
    nasal = marked.replace("\u0303", "ŋ")  # nasal vowel = vowel + ŋ
    return TONES.sub("", "".join(c for c in nasal if not unicodedata.combining(c))).lower()


TONE_DIGITS = re.compile(r"(\d+)\D*$")
BRACKET_TONE = re.compile(rf"\[(\d)\]|([{HAN}])")  # 1604 Min: [1]悲卑[2]脾 — the tone stands before its characters


def tone_of(syllable):
    """the tone number a table writes after a syllable (first reading), or '' when none is written"""
    found = TONE_DIGITS.search(syllable.strip().split(",")[0].split("/")[0])
    return found.group(1) if found else ""


def from_standard_table(lines, spell=without_tone):
    """HSD format: initial, final, tone, characters; a character spelled several ways keeps the spelling its notes cite most often
    (Dunhuang Tibetan letters: 2,521 spellings from 18 manuscripts, user 2026-12-23: original material over reconstructions), else the first"""
    cited = {}
    for line in lines:
        cells = OTHER_NOTES.sub("", line).split("\t")
        if len(cells) > 3 and not cells[0].startswith(("@", "/")):
            value = cells[2].strip() if spell is tone_of else spell(("" if cells[0] in ZERO else cells[0]) + NOTE.sub("", cells[1]))
            for character, note in CHARACTER_NOTE.findall(cells[3]):
                cited.setdefault(character, Counter())[value] += len(CITATION.findall(note)) or 1
    return {character: counts.most_common(1)[0][0] for character, counts in cited.items()}


def from_rime_table(lines, spell=without_tone):
    """'#rime' headers, then 'initial <tab> [tone]characters', or a whole syllable with its tone in the first cell"""
    out, rime = {}, ""
    for line in lines:
        head, _, rest = RIME_ROW.sub(r"\1\t", TONED_ROW.sub(r"\1\t", NOTE.sub("", line))).partition("\t")
        if line.startswith("#") or not rest.strip():
            rime = head.lstrip("#").strip()
            continue
        whole = head[-1:].isdigit()
        initial = "" if head.strip() in ZERO else head.strip()
        syllable = spell(head if whole else initial + rime)
        for bracket, character in BRACKET_TONE.findall(rest):
            if bracket and spell is tone_of:
                syllable = bracket
            elif character:
                out.setdefault(character, syllable)
    return out


def is_initial_column(cells):
    """only consonants, in tables that keep the initial and the final in two columns"""
    filled = [c for c in cells[HEADER_ROWS:] if c]
    initials = [c for c in filled if c in ZERO or INITIAL.match(c)]
    return len(filled) > len(cells) / 2 and len(initials) > 0.9 * len(filled)


def from_rows(lines, spell=without_tone):
    """one character per row; the pronunciation is the column with the most different well-formed syllables"""
    rows = [line.split("\t") for line in lines]
    width = max(map(len, rows))
    cells = [[row[i].strip() if i < len(row) else "" for row in rows] for i in range(width)]
    character_column = max(range(width), key=lambda i: len({c for c in cells[i] if re.fullmatch(f"[{HAN}]", c)}))
    def kinds(i):
        syllables = [without_tone(c) for c in cells[i][1:] if c]
        good = [s for s in syllables if SYLLABLE.match(s) and VOWEL.search(s) and not re.search(f"[{HAN}]", s)]
        return len(set(good)) if len(good) > 0.8 * max(len(syllables), 1) else 0
    headed = [next((i for i, c in enumerate(cells) if re.search(name, " ".join(c[:HEADER_ROWS]))), None) for name in ("[聲声]母|^initial", "[韻韵]母|^final")]
    if None in headed or re.search(f"[{HAN}]", "".join(cells[headed[0]][HEADER_ROWS:])):
        sound_column = max(range(width), key=kinds)
        initial_column = sound_column - 1 if sound_column and is_initial_column(cells[sound_column - 1]) else None
    else:
        initial_column, sound_column = headed
    if initial_column is not None:
        cells.append([("" if a in ZERO else a) + b for a, b in zip(cells[initial_column], cells[sound_column])])
        sound_column = width
    out = {}
    for character, sound in zip(cells[character_column], cells[sound_column]):
        if re.fullmatch(f"[{HAN}]", character) and (s := without_tone(sound)) and SYLLABLE.match(s):
            out.setdefault(character, spell(sound))
    return out


def is_rime_table(lines):
    return sum(l.startswith("#") for l in lines) > 9 or sum(bool(RIME_ROW.match(l) or TONED_ROW.match(l)) for l in lines) > len(lines) / 3


@lru_cache(maxsize=None)
def simplified():
    """traditional → simplified, for tables that only list the simplified character"""
    text = zipfile.ZipFile(DATA / "Unihan.zip").read("Unihan_Variants.txt").decode()
    pairs = re.findall(r"^U\+(\w+)\tkSimplifiedVariant\tU\+(\w+)", text, re.M)
    return {chr(int(a, 16)): chr(int(b, 16)) for a, b in pairs}


@lru_cache(maxsize=None)
def readings(table):
    known = {c: s for c, s in table_readings(table).items() if s and not re.search(f"[{HAN}]", s)}
    return known | {old: known[new] for old, new in simplified().items() if new in known and old not in known}


def table_readings(table, spell=without_tone):
    """character → reading; spell=tone_of gives the tone number instead"""
    if table.startswith("db:"):
        rows = sqlite3.connect(DATABASE).execute(f"select unicode, {table[3:]} from mcpdict where {table[3:]} != ''")
        clean = spell if spell is tone_of else lambda value: spell(value).replace("ng", "ŋ")
        return {chr(int(code, 16)): clean(re.sub(r"(?<=.)\(.*?\)", "", value)) for code, value in rows}  # sing1(seng1): the colloquial reading in brackets is a second one
    lines = [l for l in (FOLDER / table).read_text(errors="replace").splitlines() if l.strip()]
    if any("HSD" in line for line in lines[:9]):
        return from_standard_table(lines, spell)
    return from_rime_table(lines, spell) if is_rime_table(lines) else from_rows(lines, spell)


@lru_cache(maxsize=None)
def tones(table):
    """character → tone number as the table writes it (traditional forms filled in from simplified ones)"""
    known = {c: s for c, s in table_readings(table, tone_of).items() if s}
    return known | {old: known[new] for old, new in simplified().items() if new in known and old not in known}


def tables():
    return sorted(p.name for p in FOLDER.glob("*.tsv"))


def european_ear(syllable):
    return "".join(EAR.get(c, c) for c in syllable)


def sloppy(word, rate, rng, letters):
    """each sound changed with probability rate: exchanged within its class, dropped or doubled"""
    out = []
    for c in word:
        if rng.random() >= rate:
            out.append(c)
            continue
        change = rng.random()
        if change < 0.6:
            out.append(rng.choice(letters[c in VOWELS]))
        elif change >= 0.8:
            out += [c, c]
    return out or list(word)


def respelled(words, rate, rng):
    if not rate:
        return words
    counts = Counter(c for w in words for c in w)
    letters = {v: [c for c in counts.elements() if (c in VOWELS) == v] or list(counts) for v in (True, False)}
    return [sloppy(w, rate, rng, letters) for w in words]
