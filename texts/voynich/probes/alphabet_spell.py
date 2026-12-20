#!/usr/bin/env python3
"""Search the EVA corpus for words spelled with the tentative 17-sign f57v alphabet
(number_abc_mapping.txt: 󿐔=0 󿐚=a 󿐉=b 󿐃=c ...) and decode every hit back into Latin letters.

usage: alphabet_spell.py [regex-over-latin ...]   e.g.  'a..ab'  'a.?ab.?'  'alpha'
The regex is written in decoded Latin letters; '.' stands for any one EVA glyph."""
import re
import sys
from collections import Counter
from pathlib import Path

CORPUS = Path(__file__).resolve().parent.parent / "voynich.eva.pure.txt"
DEFAULT_PATTERNS = [r"a.ab", r"a..ab", r"a.?.?ab.?.?", r"0a.?.?ab"]

# tentative latin letter for each EVA glyph (f57v ring order), see number_abc_mapping.txt
EVA_TO_LETTER = {
    "o": "0",  # 󿐔 cross / ain
    "l": "a",  # 󿐚
    "d": "b",  # 󿐉
    "r": "l",  # 󿐃 ring positions 3 (c) and 11 (l, ≈ 󿑏); decoded as l, so c is spelled l
    "v": "d",  # 󿐛
    "x": "e",  # 󿐜
    "k": "f",  # 󿐢
    "m": "g",  # 󿐄
    "f": "h", "p": "h",  # 󿐠 󿐡
    "@169;": "i",  # 󿑩
    "t": "j",  # 󿐣
    "@170;": "m",  # 󿑪
    "@171;": "n",  # 󿑫
    "y": "x",  # 󿐗
    "c": "?",  # 󿐌 (ring position 15)
    "@172;": "χ", "q": "χ",  # 󿑬/󿑀 ≈ 󿐝
}
# glyphs outside the ring stay visible in uppercase EVA so the decoding is honest
OFF_RING = {"a": "A", "e": "E", "h": "H", "i": "I", "n": "N", "s": "S", "g": "G", "z": "Z"}
GLYPH = re.compile(r"@\d+;|.")
WORD_SPLIT = re.compile(r"[.,\s]+")


def decode(eva_word):
    return "".join(EVA_TO_LETTER.get(g, OFF_RING.get(g, g)) for g in GLYPH.findall(eva_word))


def corpus_words():
    for line in CORPUS.read_text().splitlines():
        locus, _, text = line.partition("\t")
        text = re.sub(r"<[^>]*>|\[([^:\]]*):[^\]]*\]|[{}]", lambda m: m.group(1) or "", text)
        for word in WORD_SPLIT.split(text):
            if word:
                yield locus, word


def search(pattern):
    regex = re.compile(pattern)
    hits, loci = Counter(), {}
    for locus, word in corpus_words():
        decoded = decode(word)
        if regex.search(decoded):
            hits[(word, decoded)] += 1
            loci.setdefault((word, decoded), locus)
    print(f"\n## /{pattern}/  {sum(hits.values())} tokens, {len(hits)} types")
    for (word, decoded), n in hits.most_common(40):
        print(f"{n:4}  {decoded:16} EVA {word:16} first: {loci[(word, decoded)]}")


if __name__ == "__main__":
    for p in sys.argv[1:] or DEFAULT_PATTERNS:
        search(p)
