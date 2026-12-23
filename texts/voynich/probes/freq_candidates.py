#!/usr/bin/env python3
"""Candidate characters for every word in dictionary.tsv, found by sound (user 2026-12-23).
Our reading of each syllable becomes a pattern (onset class, rhyme, ending class) and is matched against the common
characters of dicts/chinese.freq.tsv in modern Mandarin and in varieties near 1400 (Old Mandarin 1324, Min 1604, Wu 1853,
Tang) plus the southern varieties that keep old endings (Cantonese, Hakka, Min, Wu). -l needs a stopped syllable, -r an open one.
Only characters found in the old medical texts; ranked by frequency and by the medical text that fits the word's typical section (tf-idf outlier); the best eight are kept.
usage: PYTHONPATH=. python3 freq_candidates.py   (writes the last column of dictionary.tsv, prints a summary)"""
import math
import re
from collections import Counter, defaultdict
from pathlib import Path

from bath_homophones import TEXTS
from chinese_varieties import CORE, HISTORICAL, european_ear, readings, simplified
from entropy_languages import HAN, body
from recipe_syllables import pinyin
from read_aloud import O_SOUND, is_foreign, syllable_split
from section_keywords import SECTIONS as SECTION_NAMES
from voynich_corpus import tokens

ROOT = Path(__file__).resolve().parent.parent
DICTIONARY = ROOT / "dictionary.tsv"
FREQUENCY = ROOT.parent.parent / "dicts" / "chinese.freq.tsv"
COLUMN_PREFIX = "by sound"
COLUMN = (COLUMN_PREFIX + " (frequency; no tag = modern Mandarin, else the variety that fits: O Old Mandarin 1324, N Min 1604, W Wu 1853, "
          "T Tang, C Cantonese, K Hakka, n Min today)")
BEST, PER_SYLLABLE = 8, 3  # four missed likely homonyms (chaiin: 前 千 錢 乾 先 鮮 閑 鹹; user 2026-12-23)
VARIETIES = {"O": HISTORICAL["Old Mandarin 1324"], "N": HISTORICAL["Min (Manila) 1604"], "W": HISTORICAL["Wu (Shanghai) 1853"],
             "T": CORE["Tang"], "C": CORE["Cantonese"], "K": CORE["Hakka (Meixian, 1900s)"], "n": CORE["Min (Taiwan)"]}
# modern Shanghai Wu is left out: it has merged -ŋ into -n and dropped most codas
# section → medical texts whose vocabulary it should share (sky, zodiac, cosmos: none, frequency alone)
SECTION_TEXTS = {"H": ["本草"], "P": ["本草", "傷寒論"], "S": ["傷寒論", "黃帝內經", "本草"], "B": ["傷寒論", "黃帝內經"], "T": ["黃帝內經"]}
MIN_SECTION_COUNT = 3
STOPS = ("p", "t", "k", "ʔ")
ROMANIZED_STOP = "h"  # Min and Wu romanizations write the glottal stop as final h
# our onset classes as patterns over the plain form (aspiration written h: tsh, kh, th, ph)
ONSETS = {"K": "(?:k|g|ts)(?!h)", "H": "(?:h|tsh)", "S": "(?:s|z)(?!h)", "Š": "(?:s|z)(?!h)", "N": "[nm]", "ŋ": "(?:ŋ|g|[jw])?",
          "t": "(?:[td]h?)(?!s)", "tʰ": "th", "kʰ": "kh", "pʰ": "ph", "Kʰ": "(?:kh|tsh)", "fʰ": "(?:ph|f)", "lʰ": "l", "Nʰ": "[nm]", "rʰ": "r",
          "p": "[pbf]h?", "f": "[fpbh](?!h)", "l": "l", "r": "(?:r|j|n|z|dz)", "k": "k(?!h)", "": "[jw]?"}
RHYMES = {"ian": "[ij][ae]n", "yan": "[ij][ae]n",  # Old Mandarin 賢 xjɛn "uan": "[uw][ao]n", "yuan": "[uw][ao]n", "an": "an",  # 干 kan never had the i of 見 kjɛn (user 2026-12-23)
          "iang": "[ij]?a[ŋn]",
          "yang": "[ij]?a[ŋn]", "eng": "[jiu]?[eiə]{1,2}[ŋn]", "Eng": "[jiu]?[eiə]{1,2}[ŋn]", "Ung": "[uwj]?[uo]{1,2}ŋ", "ong": "[uwj]?[uo]{1,2}ŋ",
          "uang": "[uw]a[ŋn]", "wang": "[uw]a[ŋn]", "ng": "(?:ŋ|m)", "a": "[ijw]?a", "ia": "[ij]a", "ya": "[ij]a", "ə": "(?:[jw]?e|u)",
          "E": "(?:[ij]?e|i|ie|ia|ei)", "o": "(?:[uw]?o|e)", "U": "(?:[uw]?[ou]|[uw]a)", "i": "(?:[ij]?i|ei)", O_SOUND: "[j]?i", "": "(?:i|e|u|y)?",
          "ᵊ": "[eau]", "Uᵊ": "(?:[uw]?[ou])"}
NASAL_OPTIONAL = "(?:n|ŋ|m)?"
# Cantonese and Hakka turned h-/kʰ- before u into f- (花 faa, 苦 fu); elsewhere f- is an old p- (方 pjaŋ, 風 pjuwŋ) and no H
SOUTHERN_ONSETS = {"H": "(?:h|tsh|f)"}
SOUTHERN_VARIETIES = ("C", "K")
# clean endings (user 2026-12-23: "focus on -ng -ian -uang, where it's consistent between dialects"): the character must end in this
# nasal in every judge variety; Hakka, Min and Wu are no judges, they merge -n and -ŋ
CLEAN_CODAS = {**dict.fromkeys(["ian", "yan", "uan", "yuan", "an"], "n"), **dict.fromkeys(["eng", "Eng", "Ung", "ong", "iang", "yang", "uang", "wang"], "ŋ")}  # dy alone: no -ŋ in Mandarin 五
CODA_JUDGES = ("M", "O", "T", "C")
# a clean word's candidate must fit entirely in Mandarin or in Old Mandarin 1324 (閑 xjan = Hian before pinyin x- merged it with 先 sjɛn);
# the other varieties judge only the ending
WHOLE_SYLLABLE_JUDGES = ("M", "O")
# (their vowels moved: Mandarin -ian is Tang -en, Cantonese -in, so they cannot judge the vowel without letting everything in)
MIN_CLEAN_COUNT = 5  # words shown in the focus list
FOCUS = Path(__file__).with_suffix(".out")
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


def plain(syllable, variety):
    """(sound without its stop, stopped?) in one spelling for all varieties"""
    if variety == "C":
        s = respelled(syllable, JYUTPING_ONSETS)
    elif variety == "M":
        s = re.sub("^y(?=[iu])|^w(?=u)", "", syllable)
        s = respelled(re.sub("^y", "i", re.sub("^w", "u", s)), PINYIN_ONSETS)
    elif variety in "nw":
        s = respelled(syllable.replace("chh", "tsh").replace("ch", "tsh" if variety == "w" else "ts").replace("c", "ts"), [])
    else:
        s = european_ear(syllable.replace("ʈ", "t").replace("q", "k").replace("ɴ", "ŋ").replace("ʰ", "h").replace("ʃ", "s"))
    stopped = syllable.endswith(STOPS) or (variety in "nwW" and syllable.endswith(ROMANIZED_STOP) and len(syllable) > 2)
    return (s[:-1] if stopped and s[-1:] in "ptkhʔ" else s), stopped


def pattern(sound):
    """our syllable (as read_aloud prints it) → ({variety or None: regex}, ending class, clean coda) or None when it cannot be matched"""
    sound = sound.strip("·")
    ending = ENDINGS.get(sound[-1:]) if sound else None
    core = sound[:-1] if ending else sound
    onset = next((o for o in sorted(ONSETS, key=len, reverse=True) if o and core.startswith(o)), "")
    rhyme = core[len(onset):]
    if rhyme not in RHYMES:
        return None
    nasal = NASAL_OPTIONAL if ending == "nasal" else ""
    def compiled(onsets):
        body_pattern = RHYMES["ng"] if onset == "ŋ" and not rhyme else onsets[onset] + RHYMES[rhyme]  # a lone y is a syllabic ŋ like dy
        return re.compile(f"^{body_pattern}{nasal}$")
    regexes = {v: compiled(ONSETS | SOUTHERN_ONSETS) for v in SOUTHERN_VARIETIES} | {None: compiled(ONSETS)}
    return regexes, ending or ("nasal" if rhyme[-1:] in "nŋg" else "open"), None if ending else CLEAN_CODAS.get(rhyme)


def clean_coda(sound):
    """the nasal ending our reading names clearly (-n or -ŋ), or None"""
    found = pattern(sound.strip("·"))
    return found[2] if found else None


def coda_agrees(readings_of, coda):
    judged = [readings_of[v] for v in CODA_JUDGES if v in readings_of]
    return all(not stopped and s.endswith(coda) for s, stopped in judged)


def matches(regex, ending, sound, stopped):
    if ending == "stop":
        return stopped and bool(regex.match(sound))
    return not stopped and bool(regex.match(sound))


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


def candidates(sound, section, chars, sounds, shares):
    found = pattern(sound)
    if not found:
        return []
    regexes, ending, coda = found
    scored = []
    for c, (rank, mandarin) in chars.items():
        if coda and not coda_agrees(sounds[c], coda):
            continue
        tags = [v for v, (s, stopped) in sounds[c].items() if matches(regexes.get(v, regexes[None]), ending, s, stopped)]
        if coda and not any(judge in tags for judge in WHOLE_SYLLABLE_JUDGES):
            continue
        if tags:
            fit = shares.get(section, {}).get(c, 0)
            scored.append((math.log10(len(chars) / rank) + math.log10(1 + fit), c, mandarin, tags))
    return sorted(scored, reverse=True)


def shown(found, n):
    return " / ".join(f"{c} {pinyin}" + ("" if "M" in tags else f" ({''.join(t for t in tags if t != 'M')})") for _, c, pinyin, tags in found[:n])


def main():
    shares = text_shares()
    classical = set().union(*shares.values())
    chars = {c: v for c, v in frequency_list().items() if c in classical}  # modern-only words (的 们 她) are not in the old medical texts
    tables = {v: readings(t) for v, t in VARIETIES.items()}
    sounds = {c: {"M": plain(p.split("/")[0], "M")} | {v: plain(table[c], v) for v, table in tables.items() if table.get(c)} for c, (_, p) in chars.items()}
    sections, totals = defaultdict(Counter), Counter()
    for t in tokens():
        sections[t.word][t.I] += 1
        totals[t.I] += 1
    lines = DICTIONARY.read_text().split("\n")
    header = lines[0].split("|")
    column = next((k for k, name in enumerate(header) if name.startswith(COLUMN_PREFIX)), len(header))
    header[column:column + 1] = [COLUMN]
    lines[0] = "|".join(header)
    filled, focus = 0, []
    for k, line in enumerate(lines[1:], 1):
        cells = line.split("|")
        word = cells[0]
        if not re.fullmatch("[a-z]+", word) or len(cells) < 4 or not cells[3].isdigit() or int(cells[3]) != sections[word].total():
            continue  # key and numeral rows: their count is a sign count, not a word count
        section = section_of(word, sections, totals)
        if is_foreign(word):
            text = "‹loan›"
        else:
            syllables = [s for e, s in syllable_split(word) if not (s == O_SOUND or s.startswith("("))] or [s for _, s in syllable_split(word)]
            if len(syllables) == 1:
                text = shown(candidates(syllables[0], section, chars, sounds, shares), BEST)
                if clean_coda(syllables[0]) and int(cells[3]) >= MIN_CLEAN_COUNT:
                    focus.append(f"{word}\t{cells[1]}\t{cells[2]}\t{cells[3]}\t{section and SECTION_NAMES.get(section, section)}\t{text}")
            else:
                text = " · ".join(f"{s}: {shown(candidates(s, section, chars, sounds, shares), PER_SYLLABLE) or '—'}" for s in syllables)
        cells += [""] * (column + 1 - len(cells))
        cells[column] = text or "—"
        lines[k] = "|".join(cells)
        filled += 1
    DICTIONARY.write_text("\n".join(lines))
    FOCUS.write_text("clean endings (-ng, -ian, -uan): ending the same in Mandarin, Old Mandarin 1324, Tang, Cantonese\n"
                     "EVA\tglyphs\treading\tcount\tsection\tcandidates\n" + "\n".join(focus) + "\n")
    print(f"{filled} words filled in {DICTIONARY.name}, column '{COLUMN}'")


if __name__ == "__main__":
    main()
