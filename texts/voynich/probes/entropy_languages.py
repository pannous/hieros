#!/usr/bin/env python3
"""Which languages, written alphabetically, give the Voynich text's low second-order character entropy
(h2 = H(next char | char), about 2.2 bits against 3–4 for European languages)? Tonal ones with and without tones.
Same method and sample size for every text: characters plus the word space, first SAMPLE characters.
Chinese is romanized syllable by syllable: Mandarin pinyin (also with its digraphs zh ch sh ng as one letter),
Cantonese jyutping, Tang-era Middle Chinese and Sino-Vietnamese readings from Unihan (kTang, kVietnamese).
Tibetan (classical: Blue Annals, Milarepa) in Wylie, Mongolian (modern Khalkha) in its Cyrillic alphabet.
Texts go to data/ (not committed): Project Gutenberg, Unihan_Readings.txt from unicode.org, Wikipedia extracts."""
import unicodedata
import math
import re
import urllib.request
from collections import Counter
from functools import cache
from pathlib import Path
from pypinyin import Style, lazy_pinyin
import pyewts
import ToJyutping
from voynich_corpus import glyphs, tokens

DATA = Path(__file__).resolve().parent / "data"
CHINESE = {"西遊記": "pg23962.txt", "紅樓夢": "pg24264.txt"}
LATIN = "pg18837.txt"
SAMPLE = 150_000
TIBETAN_TEXT, MONGOLIAN_TEXT = "tibetan.txt", "mongolian.txt"
UNIHAN = "Unihan_Readings.txt"
TONE_MARKS = {"\u0300", "\u0301", "\u0303", "\u0309", "\u0323"}  # Vietnamese tone diacritics
PINYIN_DIGRAPHS = {"zh": "Z", "ch": "C", "sh": "S", "ng": "N"}
HAN = re.compile(r"[\u4e00-\u9fff]+")
GUTENBERG_URL = "https://www.gutenberg.org/cache/epub/{id}/pg{id}.txt"
GUTENBERG_BODY = re.compile(r"\*\*\* START OF.*?\*\*\*(.*)\*\*\* END OF", re.S)


def entropies(units):
    """h1 and h2 in bits over a sequence of characters (a glyph may be several letters, e.g. @140;)."""
    units = units[:SAMPLE]
    single, pairs = Counter(units), Counter(zip(units, units[1:]))
    n, m = sum(single.values()), sum(pairs.values())
    h1 = -sum(c / n * math.log2(c / n) for c in single.values())
    h12 = -sum(c / m * math.log2(c / m) for c in pairs.values())
    return h1, h12 - h1, len(single)


def body(name):
    path = DATA / name
    if not path.exists():
        DATA.mkdir(exist_ok=True)
        urllib.request.urlretrieve(GUTENBERG_URL.format(id=name[2:-4]), path)
    text = path.read_text(encoding="utf-8", errors="ignore")
    found = GUTENBERG_BODY.search(text)
    return found.group(1) if found else text


def han(name):
    return "".join(HAN.findall(body(name)))[: SAMPLE // 3]


def romanized(syllables):
    return list(" ".join(s for s in syllables if s))


def one_letter_per_sound(syllables):
    return romanized([re.sub("|".join(PINYIN_DIGRAPHS), lambda m: PINYIN_DIGRAPHS[m.group()], s) for s in syllables])


@cache  # the Unihan file is large: read each field once
def unihan(field):
    readings = {}
    for line in (DATA / UNIHAN).read_text().splitlines():
        if line.startswith("U+") and (parts := line.split("\t"))[1] == field:
            code, _, *value = parts
            readings[chr(int(code[2:], 16))] = value[0].split()[-1].lstrip("*").lower()
    return readings


def unihan_reading(text, field, strip_tones=False):
    readings = unihan(field)
    covered = [readings[c] for c in text if c in readings]
    if strip_tones:
        covered = [unicodedata.normalize("NFC", "".join(ch for ch in unicodedata.normalize("NFD", r)
                                                        if ch not in TONE_MARKS)) for r in covered]
    print(f"  {field}: {100 * len(covered) / len(text):.0f}% of characters covered")
    return romanized(covered)


def wikipedia_text(name, keep):
    return " ".join(re.sub(f"[^{keep}]+", " ", (DATA / name).read_text().lower()).split())


def tibetan():
    return list(" ".join(pyewts.pyewts().toWylie(wikipedia_text(TIBETAN_TEXT, "\u0f40-\u0fbc\u0f0b"))
                         .replace("/", " ").split())[:SAMPLE])


def mongolian():
    return list(wikipedia_text(MONGOLIAN_TEXT, "а-яёөү"))


def jyutping(text, tones):
    syllables = [j for _, j in ToJyutping.get_jyutping_list(text) if j]
    return romanized(syllables if tones else [re.sub(r"\d", "", s) for s in syllables])


def voynich():
    units = []
    for token in tokens():
        units += glyphs(token.word) + [" "]
    return units


def latin():
    return list(re.sub(r"[^a-z ]+", " ", body(LATIN).lower()).replace("  ", " "))


def main():
    rows = [("Voynich EVA", voynich()), ("Latin, Caesar", latin())]
    for title, name in CHINESE.items():
        text = han(name)
        rows += [(f"{title} pinyin, tones", romanized(lazy_pinyin(text, style=Style.TONE3))),
                 (f"{title} pinyin, toneless", romanized(lazy_pinyin(text, style=Style.NORMAL))),
                 (f"{title} jyutping, tones", jyutping(text, True)),
                 (f"{title} jyutping, toneless", jyutping(text, False))]
    text = han(CHINESE["西遊記"])
    rows += [("西遊記 pinyin, toneless, 1 letter/sound", one_letter_per_sound(lazy_pinyin(text, style=Style.NORMAL))),
             ("西遊記 Tang Middle Chinese", unihan_reading(text, "kTang")),
             ("西遊記 Sino-Vietnamese, tones", unihan_reading(text, "kVietnamese")),
             ("西遊記 Sino-Vietnamese, toneless", unihan_reading(text, "kVietnamese", strip_tones=True)),
             ("Tibetan, Wylie", tibetan()), ("Mongolian, Cyrillic", mongolian()),
             ("Arabic, abjad (Wikipedia)", list(wikipedia_text("arabic.txt", "\u0621-\u064a"))),
             ("Hebrew, abjad (Wikipedia)", list(wikipedia_text("hebrew.txt", "\u05d0-\u05ea")))]  # user 2026-12-22
    print(f"{'text':40} {'h1':>5} {'h2':>5} {'chars':>5}")
    for name, units in rows:
        h1, h2, size = entropies(units)
        print(f"{name:40} {h1:5.2f} {h2:5.2f} {size:5}")


def growth(units, checkpoints=(5_000, 10_000, 20_000, 37_000)):
    seen, out = set(), []
    for i, unit in enumerate(units, 1):
        seen.add(unit)
        if i in checkpoints:
            out.append(len(seen))
    return out


def vocabulary_growth():
    """Is a Voynich word one syllable? Distinct types after 5k–37k tokens: Voynich words (raw, and as skeletons
    without the strokes e a i), toneless pinyin syllables, and syllable pairs (two-syllable words)."""
    words = [t.word for t in tokens()]
    skeleton = [re.sub("[eai]", "", w) or "-" for w in words]
    syllables = lazy_pinyin(han(CHINESE["西遊記"]), style=Style.NORMAL)
    toned = lazy_pinyin(han(CHINESE["西遊記"]), style=Style.TONE3)
    rows = [("Voynich words", words), ("Voynich skeletons (no e a i)", skeleton),
            ("pinyin syllables, toneless", syllables), ("pinyin syllables, tones", toned),
            ("Tang Middle Chinese syllables", "".join(unihan_reading(han(CHINESE["西遊記"]), "kTang")).split()),
            ("pinyin syllable pairs, toneless", [a + b for a, b in zip(syllables[::2], syllables[1::2])])]
    print("\ndistinct types after 5k / 10k / 20k / 37k tokens")
    for name, units in rows:
        print(f"  {name:34}", " ".join(f"{n:6}" for n in growth(units)))


def repeats():
    """Identical neighbours: Voynich words in a line vs toneless pinyin syllables (homophones, reduplication)."""
    words = [t.word for t in tokens()]
    syllables = lazy_pinyin(han(CHINESE["西遊記"]), style=Style.NORMAL)
    toned = lazy_pinyin(han(CHINESE["西遊記"]), style=Style.TONE3)
    print("\nidentical neighbours per 1000 pairs (observed / expected from frequencies)")
    for name, units in (("Voynich words", words), ("pinyin syllables, toneless", syllables),
                        ("pinyin syllables, tones", toned)):
        n = len(units) - 1
        same = sum(a == b for a, b in zip(units, units[1:]))
        freq = Counter(units)
        expected = sum((c / len(units)) ** 2 for c in freq.values()) * n
        print(f"  {name:28} {1000 * same / n:5.1f}  O/E {same / expected:.2f}")


if __name__ == "__main__":
    main()
    vocabulary_growth()
    repeats()
