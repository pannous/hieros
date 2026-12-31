#!/usr/bin/env python3
"""Which languages, written alphabetically, give the Voynich text's low second-order character entropy
(h2 = H(next char | char), about 2.2 bits against 3–4 for European languages)? Tonal ones with and without tones.
Same method and sample size for every text: characters plus the word space, first SAMPLE characters.
Chinese is romanized syllable by syllable: Mandarin pinyin (also with its digraphs zh ch sh ng as one letter),
Cantonese jyutping, Tang-era Middle Chinese and Sino-Vietnamese readings from Unihan (kTang, kVietnamese).
Tibetan (classical: Blue Annals, Milarepa) in Wylie, Mongolian (modern Khalkha) in its Cyrillic alphabet.
--controls: other languages with strict syllables (Japanese, Hawaiian, Māori, native Vietnamese, Thai, Burmese; user 2026-12-31),
with the link between neighbouring units and the number of different units beside the entropy.
Texts go to data/ (not committed): Project Gutenberg, Unihan_Readings.txt from unicode.org, Wikipedia extracts."""
import bz2
import codecs
import html
import math
import random
import re
import subprocess
import sys
import unicodedata
import urllib.error
import urllib.parse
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

DUMP = "https://dumps.wikimedia.org/{code}wiki/latest/{code}wiki-latest-pages-articles.xml.bz2"  # the live site refuses many requests
DUMP_PIECE, ARTICLE_LETTERS = 1 << 18, 6_000
USER_AGENT = {"User-Agent": "text-statistics-script/1.0"}
SUBJECTS = ("Water", "Medicine", "Plant", "Human", "Sun", "Moon", "Star", "Blood", "Heart", "Disease", "Fire", "Earth", "Food", "Tree", "Flower", "Root", "Animal", "Fish", "Bird", "Woman",
            "Child", "Human body", "Skin", "Bone", "Salt", "Rice", "Tea", "River", "Sea", "Mountain", "Rain", "Wind", "Year", "Calendar", "Astronomy", "Planet", "Mars", "Venus", "Jupiter", "Saturn",
            "History", "Language", "Religion", "Buddhism", "Christianity", "Music", "House", "City", "King", "War", "China", "Japan", "India", "Thailand", "Myanmar", "Vietnam", "Hawaii", "New Zealand")
CONTROL_LETTERS = 400_000   # characters of running text wanted for each control language
RANDOM_PAGES = 600          # at most so many random articles when the subjects are not enough
LEAST_SENTENCES = 60        # shorter lines are headings and list entries
UNITS_COMPARED = 37_000     # as many units as the Voynich has words
CONTROLS_OUT = Path(__file__).with_name("entropy_controls.out")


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


def dump_pages(code):
    """wiki text of the articles in the newest dump, read as it arrives, so the big ones are never loaded whole"""
    unpack, rest = bz2.BZ2Decompressor(), ""
    decode = codecs.getincrementaldecoder("utf8")().decode
    with urllib.request.urlopen(urllib.request.Request(DUMP.format(code=code), headers=USER_AGENT), timeout=60) as answer:
        while packed := answer.read(DUMP_PIECE):
            while packed:
                rest += decode(unpack.decompress(packed))
                packed = unpack.unused_data
                if unpack.eof:
                    unpack = bz2.BZ2Decompressor()
            *pages, rest = rest.split("</page>")
            for page in pages:
                if "<ns>0</ns>" in page and "<redirect" not in page and (text := re.search(r"<text[^>]*>(.*?)</text>", page, re.S)):
                    yield html.unescape(html.unescape(text.group(1)))


def running_text(code):
    """whole sentences of Wikipedia articles in the order of the dump, at most ARTICLE_LETTERS from each; kept in data/"""
    path = DATA / f"wikipedia_{code}.txt"
    if path.exists():
        return path.read_text()
    kept, size, articles = {}, 0, 0
    for text in dump_pages(code):
        text = re.sub(r"<ref[^>]*/>|<ref.*?</ref>|<!--.*?-->|<[^>]+>", "", text, flags=re.S)
        for nested in (r"\{\{[^{}]*\}\}", r"\{\|[^{}]*\|\}"):
            while re.search(nested, text):
                text = re.sub(nested, "", text)
        text = re.sub(r"\[https?:\S+ ?([^\]]*)\]", r"\1", re.sub(r"\[\[(?:[^\[\]|:]*\|)?([^\[\]|:]*)\]\]", r"\1", text)).replace("\'\'", "")
        lines = [line.strip() for line in text.splitlines() if len(line) >= LEAST_SENTENCES and not re.search(r"^[*#|!:;={]|\[\[|\{\{|\|\|", line)]
        taken = 0
        for line in lines:
            if line not in kept and taken < ARTICLE_LETTERS:
                kept[line] = None
                taken += len(line)
        size, articles = size + taken, articles + bool(taken)
        if size >= CONTROL_LETTERS:
            break
    print(f"  {code}: {articles} articles, {size} characters", file=sys.stderr, flush=True)
    path.write_text("\n".join(kept))
    return path.read_text()


def split_words(code, text):
    """Thai and Burmese write no spaces between words: the splitter of the Unicode library in node"""
    script = f"const t=require('fs').readFileSync(0,'utf8');const s=new Intl.Segmenter('{code}',{{granularity:'word'}});console.log(t.split('\\n').map(l=>[...s.segment(l)].filter(x=>x.isWordLike).map(x=>x.segment).join(' ')).join('\\n'))"
    return subprocess.run(["node", "-e", script], input=text, capture_output=True, text=True, check=True).stdout.split()


def without_tones(word):
    return unicodedata.normalize("NFC", "".join(c for c in unicodedata.normalize("NFD", word) if c not in TONE_MARKS))


def only(letters, words):
    return [w for w in words if re.fullmatch(f"[{letters}]+", w)]


def japanese_words():
    import pykakasi
    converter = pykakasi.kakasi()
    return only("a-z", [piece["hepburn"].lower() for line in running_text("ja").splitlines() for piece in converter.convert(line)])


def control_units():
    """name → units of each control language, as words and as syllables"""
    plain_words = {code: re.findall(r"[^\W\d_ʻ‘’']+(?:[ʻ‘’'][^\W\d_]+)*|[ʻ‘’'][^\W\d_]+", re.sub("[‘’']", "ʻ", running_text(code).lower())) for code in ("haw", "mi")}
    hawaiian, maori = only("aeiouāēīōūhklmnpwʻ", plain_words["haw"]), only("aeiouāēīōūhkmnprtwg", plain_words["mi"])
    vietnamese = only("a-zăâêôơưđ", [without_tones(w) for w in re.findall(r"[^\W\d_]+", running_text("vi").lower())])
    japanese = japanese_words()
    thai = only("\u0e01-\u0e3a\u0e40-\u0e4e", split_words("th", running_text("th")))
    burmese = only("\u1000-\u103f", split_words("my", running_text("my")))
    burmese_syllable = "[\u1000-\u102a\u103f](?:\u1039[\u1000-\u1021])?[\u102b-\u1038\u103b-\u103e]*(?:[\u1000-\u1021]\u103a[\u102b-\u1038]*)*"

    def pieces(pattern, words):
        return [x for w in words for x in re.findall(pattern, w)]
    open_syllable = "[^aeiouāēīōū]*[aeiouāēīōū]"
    return {"Hawaiian, words": hawaiian, "Hawaiian, syllables": pieces(open_syllable, hawaiian), "Māori, words": maori, "Māori, syllables": pieces(open_syllable, maori),
            "Japanese in Latin letters, words": japanese, "Japanese in Latin letters, syllables": pieces("[^aeiou]*[aeiou](?:n(?![aeiouy]))?", japanese),
            "Vietnamese without tones, syllables": vietnamese,
            "Vietnamese with tone marks, syllables": only("[^\\W\\d_]", re.findall(r"[^\W\d_]+", unicodedata.normalize("NFC", running_text("vi").lower()))),
            "Thai script, words": thai, "Burmese script, words": burmese, "Burmese script, syllables": pieces(burmese_syllable, burmese)}


def controls():
    from syllable_contact import entropy
    from vc_units import boundary
    rng = random.Random(1)
    text = han(CHINESE["西遊記"])
    rows = {"Voynich EVA": [glyphs(t.word) for t in tokens() if t.locus_type[0] == "P"], "Mandarin pinyin, toneless": lazy_pinyin(text, style=Style.NORMAL),
            "Cantonese jyutping, toneless": "".join(jyutping(text, False)).split(), "Tang": "".join(unihan_reading(text, "kTang")).split(), "Latin, words": "".join(latin()).split(), **control_units()}
    out = [f"h1, h2 over letters and spaces; link = how much the last letter of a unit tells about the first of the next, % of the possible; different units among the first {UNITS_COMPARED}",
           f"{'':40}{'h1':>6}{'h2':>6}{'link %':>8}{'different':>11}{'units':>8}{'letters a unit':>16}"]
    for name, units in rows.items():
        units = [u for u in units if u]
        stream = [c for u in units for c in (*u, " ")]
        h1, h2, _ = entropies(stream)
        first = units[:UNITS_COMPARED]
        link = boundary(first, rng) / min(entropy([u[-1] for u in first]), entropy([u[0] for u in first]))
        out.append(f"{name:40}{h1:6.2f}{h2:6.2f}{100 * link:8.1f}{len({tuple(u) for u in first}):11}{len(first):8}{sum(map(len, first)) / len(first):16.1f}")
    CONTROLS_OUT.write_text("\n".join(out) + "\n", encoding="utf8")
    print("\n".join(out))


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
    if "--controls" in sys.argv:
        controls()
    else:
        main()
        vocabulary_growth()
        repeats()
