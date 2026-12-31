#!/usr/bin/env python3
"""ol / qol = 浴 "bathe" (juk)? (2026-12-22) Combinations of 浴 in Chinese texts, its homophones by dialect, and the partners of ol / qol in Voynich.
usage: PYTHONPATH=. python3 bath_homophones.py"""
import re
from collections import Counter, defaultdict

from chinese_varieties import CORE, readings
from dialect_statistics import MEDICAL
from dunhuang_labels import dunhuang
from entropy_languages import han, CHINESE, HAN, body
from voynich_corpus import tokens

TEXTS = {"黃帝內經": MEDICAL, "傷寒論": "shanghan.txt", "本草": "bencao.txt", "西遊記": CHINESE["西遊記"], "紅樓夢": CHINESE["紅樓夢"]}
MEDICAL_BOOKS = ("黃帝內經", "傷寒論", "本草")


def medical_characters():
    """the characters of the three medical books, for every count of Chinese sounds: the novel 西遊記 bends them with its names (行者)"""
    return "".join(han(TEXTS[name]) for name in MEDICAL_BOOKS)


BATH = "浴"
WITH_GLIDE = r"[jiy][iyɨʉ]?[uoɔ]w?[kgh]|[jiy]ɨw[kg]"  # juk, iuk, yoh
BARE = r"[ʔv]?[ɨ]?[uoɔw]+[kgh]"  # ok, uk, ʔɨwk, vuk
NOT_ATTESTED = {"Dunhuang": "jog"}  # 浴 is not in the Dunhuang spellings; its Tang homophone 欲 is written jog
TOP = 14


def main():
    texts = {name: "".join(HAN.findall(body(file))) for name, file in TEXTS.items()}
    everything = Counter(c for t in texts.values() for c in t)
    total = everything.total()
    print("1  combinations with 浴 (count over all texts)")
    before, after = Counter(), Counter()
    for name, text in texts.items():
        text = "".join(text)
        found = Counter(text[i - 1:i + 1] for i, c in enumerate(text) if c == BATH and i) + Counter(text[i:i + 2] for i, c in enumerate(text) if c == BATH)
        print(f"   {name:6} 浴 {text.count(BATH)} of {len(text)} ({1000 * text.count(BATH) / len(text):.2f} per 1000):", " ".join(f"{w}{n}" for w, n in found.most_common(TOP)))
        print("      in context:", "  ".join(text[max(0, m.start() - 4):m.start() + 5] for m in list(re.finditer(BATH, text))[:20]))
        before.update(text[i - 1] for i, c in enumerate(text) if c == BATH and i)
        after.update(text[i + 1] for i, c in enumerate(text[:-1]) if c == BATH)
    print("   before 浴:", before.most_common(TOP), "\n   after 浴:", after.most_common(TOP))

    print("2  homophones of 浴 and all ok / uk syllables, by share of the texts (per 1000 characters)")
    for name, columns in {**CORE, "Dunhuang": None}.items():
        sounds = readings(columns) if columns else {c: f"{a}{b}" for c, (a, b) in dunhuang()[0].items()}
        bath = NOT_ATTESTED.get(name) or sounds.get(BATH)
        for label, test in (("same", lambda s: s == bath), ("juk …", lambda s: re.match(WITH_GLIDE, s)), ("ok, uk …", lambda s: re.match(BARE, s))):
            hits = sorted((c for c in everything if c in sounds and test(sounds[c])), key=lambda c: -everything[c])
            share = 1000 * sum(everything[c] for c in hits) / total
            print(f"   {name:22} {label:10} {bath}: {share:5.1f}  " + " ".join(f"{c}{1000 * everything[c] / total:.1f}" for c in hits[:TOP]))

    lines = defaultdict(list)
    for t in tokens():
        if t.locus == "P" and re.fullmatch("[a-z]+", t.word):
            lines[t.folio, t.line].append(t)
    print("3  Voynich: partners in the bath pages, observed / expected from the words' own frequency there")
    bath = [line for line in lines.values() if line[0].I == "B"]
    count = Counter(t.word for line in bath for t in line)
    pairs = Counter((a.word, b.word) for line in bath for a, b in zip(line, line[1:]))
    n = pairs.total()
    for w in ("ol", "qol", "sol", "dol", "lol"):
        for side, key in (("before", lambda p, w=w: p[1] == w), ("after", lambda p, w=w: p[0] == w)):
            own = sum(c for p, c in pairs.items() if key(p))
            cells = [(p[0] if side == "before" else p[1], c) for p, c in pairs.items() if key(p) and c >= 3]
            print(f"   {side:6} {w:4} ({own}):", "  ".join(f"{x} {c}/{own * count[x] / n:.1f}" for x, c in sorted(cells, key=lambda x: -x[1])[:TOP]))
    print("   written together (whole book: bath / elsewhere):")
    joined = Counter((t.word, t.I == "B") for line in lines.values() for t in line if re.fullmatch("q?ol.+|.+[^e]ol", t.word))
    words = Counter()
    for (w, _), c in joined.items():
        words[w] += c
    for label, pattern in (("ol + …", "ol.+"), ("qol + …", "qol.+"), ("… + ol", ".+ol")):
        chosen = [w for w, _ in words.most_common() if re.fullmatch(pattern, w)][:TOP]
        print(f"     {label:8}", "  ".join(f"{w} {joined[w, True]}/{joined[w, False]}" for w in chosen))


if __name__ == "__main__":
    main()
