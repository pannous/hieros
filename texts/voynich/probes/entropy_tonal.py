#!/usr/bin/env python3
"""Does a tonal language written alphabetically without its tones give the Voynich text's low second-order
character entropy (h2 = H(next char | char), about 2 bits against 3–4 for European languages)?
Same method and sample size for every text: characters plus the word space, first SAMPLE characters.
Chinese is romanized syllable by syllable (Mandarin pinyin, Cantonese jyutping), with and without tones. Texts are fetched from Project Gutenberg into data/ (not committed)."""
import math
import re
import urllib.request
from collections import Counter
from pathlib import Path
from pypinyin import Style, lazy_pinyin
import ToJyutping
from voynich_corpus import glyphs, tokens

DATA = Path(__file__).resolve().parent / "data"
CHINESE = {"西遊記": "pg23962.txt", "紅樓夢": "pg24264.txt"}
LATIN = "pg18837.txt"
SAMPLE = 150_000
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
    return list(" ".join(s for s in syllables if s and s.isascii()))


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
    print(f"{'text':32} {'h1':>5} {'h2':>5} {'chars':>5}")
    for name, units in rows:
        h1, h2, size = entropies(units)
        print(f"{name:32} {h1:5.2f} {h2:5.2f} {size:5}")


if __name__ == "__main__":
    main()
