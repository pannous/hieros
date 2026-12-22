#!/usr/bin/env python3
"""Homonyms of the sky and zodiac words 天 東 宮 度 土 木 星 (user 2026-12-22): which of them live among stars in Chinese texts, and the company of the Voynich words.
1  every homonym (same sound in at least one of six dialects): dialects, frequency, how many times more frequent within WINDOW characters of a sky word
2  pairs of homonyms among sky words: real neighbours in the Chinese texts
3  Voynich neighbours of each word on the zodiac and star pages against the words' own frequency there
usage: PYTHONPATH=. python3 sky_homonyms.py"""
import re
from collections import Counter, defaultdict

from bath_homophones import TEXTS
from entropy_languages import HAN, body
from bath_fuzzy import classes
from dunhuang_labels import label_classes
from homonyms import WORDS, dialects, glosses, glyphs, heard
from voynich_corpus import tokens

SPOKEN = "天東宮度土木星"
SKY = "星宿辰曜斗躔"  # words that make a passage astronomical
WINDOW, MIN_COUNT, MIN_NEAR, TOP, MIN_PAIR, MIN_CHINESE = 12, 15, 3, 14, 3, 3
SPELLINGS = {c: set(WORDS[c][0]) for c in SPOKEN} | {"天": {"oteey", "qoteey", "otey"}, "天 with nasal": {"otaiin", "qotaiin", "otain", "qotain"}}


def chinese():
    text = ["".join(HAN.findall(body(f))) for f in TEXTS.values()]
    everywhere, near, double = Counter("".join(text)), Counter(), Counter()
    for t in text:
        double.update(t[i:i + 2] for i in range(len(t) - 1))
        near.update(t[j] for j in {j for m in re.finditer(f"[{SKY}]", t) for j in range(m.start() - WINDOW, m.end() + WINDOW) if 0 <= j < len(t)})
    scale, total, meaning, varieties = near.total() / everywhere.total(), everywhere.total(), glosses(), dialects()
    same = {c: Counter(x for sounds in varieties.values() if c in sounds for x, s in sounds.items() if heard(s) == heard(sounds[c])) for c in SPOKEN}
    print("1  homonyms by nearness to star words: × = times more frequent there (seen there); d = dialects where it sounds the same")
    for c in SPOKEN:
        rows = sorted(((near[x] / (everywhere[x] * scale), x) for x in same[c] if everywhere[x] >= MIN_COUNT and near[x] >= MIN_NEAR or x == c), reverse=True)
        print(f"   {c} {' '.join(glyphs(w) for w in sorted(SPELLINGS[c]))}: " + "  ".join(f"{x} {meaning.get(x, '?')} ×{r:.1f} ({near[x]}) d{same[c][x]}" for r, x in rows[:TOP]))
    print("2  neighbouring pairs of homonyms, more than twice as often as chance")
    for a in SPOKEN:
        for b in SPOKEN:
            pairs = Counter({x + y: double[x + y] for x in same[a] for y in same[b] if double[x + y] >= MIN_CHINESE and double[x + y] * total > 2 * everywhere[x] * everywhere[y] and same[a][x] >= 2 and same[b][y] >= 2})
            if pairs:
                print(f"   {a}{b}: " + " ".join(f"{p}{n}" for p, n in pairs.most_common(8)))


def voynich():
    lines = defaultdict(list)
    for t in tokens():
        if t.I in "ZAC" and re.fullmatch("[a-z]+", t.word):
            lines[t.folio, t.line].append(t.word)
    chosen = [l for l in lines.values() if len(l) > 1]
    count = Counter(w for l in chosen for w in l)
    pairs = Counter(p for l in chosen for p in zip(l, l[1:]))
    n = count.total()
    print(f"3  sky, zodiac and cosmological pages ({n} words in running lines): seen/expected")
    for c, spelled in SPELLINGS.items():
        own = sum(count[w] for w in spelled)
        for side in (0, 1):
            found = Counter()
            for p, k in pairs.items():
                if p[1 - side] in spelled:
                    found[p[side]] += k
            print(f"   {c} ({own}) {'before' if side == 0 else 'after '}: " + "  ".join(f"{w} {glyphs(w)} {k}/{own * count[w] / n:.1f}" for w, k in sorted(found.items(), key=lambda x: -x[1] / count[x[0]]) if k >= MIN_PAIR))
    print("   pairs among the words themselves:")
    for a, b in ((a, b) for a in SPELLINGS for b in SPELLINGS):
        k = sum(pairs[x, y] for x in SPELLINGS[a] for y in SPELLINGS[b])
        e = sum(count[x] for x in SPELLINGS[a]) * sum(count[y] for y in SPELLINGS[b]) / n
        if k:
            print(f"     {a}{b} {k}/{e:.1f}", end="")
    print()


def fixed_company():
    """most frequent neighbour of a word, in samples of as many uses as the Voynich word has; Voynich words and Chinese characters, and the rest of the sky vocabulary for comparison"""
    voynich, lines = {}, defaultdict(list)
    for t in tokens():
        if t.I in "ZAC":
            lines[t.folio, t.line].append(t.word)
    top = lambda found: found.most_common(1)[0][1] if found else 0
    print("4  most frequent single neighbour (before / after); Chinese: mean over samples of equally many uses in a row")
    texts = ["".join(HAN.findall(body(f))) for f in TEXTS.values()]
    for c, spelled in SPELLINGS.items():
        before, after, uses = Counter(), Counter(), 0
        for l in lines.values():
            for i, w in enumerate(l):
                if w in spelled:
                    uses += 1
                    before.update(l[i - 1:i] if i else [])
                    after.update(l[i + 1:i + 2])
        samples = []
        for t in texts:
            at = [m.start() for m in re.finditer(c[0], t) if 0 < m.start() < len(t) - 1]
            samples += [(top(Counter(t[i - 1] for i in at[k:k + uses])), top(Counter(t[i + 1] for i in at[k:k + uses]))) for k in range(0, len(at) - uses, uses)]
        mean = [sum(x) / len(samples) for x in zip(*samples)] if samples else [0, 0]
        print(f"   {c}: {uses} uses, Voynich {top(before)} / {top(after)}, Chinese {mean[0]:.1f} / {mean[1]:.1f} ({len(samples)} samples)")
    varieties = dialects()
    print("   the same by sound (nearest syllable of the neighbour in coarse classes, Tang): Voynich, Chinese")
    tang = {c: classes(x) for c, x in varieties["Tang"].items()}
    for c, spelled in SPELLINGS.items():
        before, after, uses = Counter(), Counter(), 0
        for l in lines.values():
            for i, w in enumerate(l):
                if w in spelled:
                    uses += 1
                    before.update(label_classes(x, "ours")[-1][-2:] for x in (l[i - 1:i] if i else []))
                    after.update(label_classes(x, "ours")[-1][:2] for x in l[i + 1:i + 2])
        samples = []
        for t in texts:
            at = [m.start() for m in re.finditer(c[0], t) if 0 < m.start() < len(t) - 1]
            samples += [(top(Counter(tang.get(t[i - 1], "?")[-2:] for i in at[k:k + uses])), top(Counter(tang.get(t[i + 1], "?")[:2] for i in at[k:k + uses]))) for k in range(0, len(at) - uses, uses)]
        mean = [sum(x) / len(samples) for x in zip(*samples)] if samples else [0, 0]
        print(f"   {c}: {uses} uses, Voynich {top(before)} / {top(after)}, Chinese {mean[0]:.1f} / {mean[1]:.1f}")
    for c in "東冬動同洞重童宮公功度道星天":
        print("  ", c, " ".join(f"{name.split()[0]} {sounds.get(c, '-')}" for name, sounds in varieties.items()))


if __name__ == "__main__":
    chinese()
    voynich()
    fixed_company()
