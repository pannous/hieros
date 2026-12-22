#!/usr/bin/env python3
"""Do Voynich labels spell Chinese names in the Dunhuang pronunciation? (user 2026-12-22: "try to find a word in the labels")
Pronunciation: the attested Tibetan spelling, else built from the Tang reading by the majority spelling of its initial and
final. Both sides are reduced to coarse sound classes and compared by a tolerant edit distance.
Control: every name against RANDOM_NAMES names of the same length, built from the characters of all lists; the share
of them that fits the same labels at least as well is the name's p. Without real names the p are spread evenly.
Second control: each list against the labels of the other sections.
Two keys: 'ours' (beliefs.md) and 'achung' (y before k t p = the Tibetan letter ɦ, a nasal mark: ɦg = ŋ, ɦd = n, ɦb = m).
usage: PYTHONPATH=. python3 dunhuang_labels.py"""
import random
import re
from collections import Counter, defaultdict
from functools import cache

import numpy as np

import key_fit as k
from chinese_varieties import CORE, FOLDER, HAN, ZERO, readings
from silk_road_scripts import FILES, TIBETAN
from voynich_corpus import tokens

RANDOM_NAMES = 1_000
SHOWN = 14
LISTS = {
    "stars": "角 亢 氐 房 心 尾 箕 斗 牛 女 虛 危 室 壁 奎 婁 胃 昴 畢 觜 參 井 鬼 柳 星 張 翼 軫 北斗 北極 織女 牽牛 天狼 老人 五車 "
             "紫微 太微 天市 大角 軒轅 河鼓 南斗 天河 日 月 金星 木星 水星 火星 土星 太白 歲星 熒惑 辰星 鎮星 羅睺 計都 天關 文昌",
    "calendar": "子 丑 寅 卯 辰 巳 午 未 申 酉 戌 亥 甲 乙 丙 丁 戊 己 庚 辛 壬 癸 鼠 牛 虎 兔 龍 蛇 馬 羊 猴 雞 狗 豬 立春 雨水 驚蟄 春分 "
                "清明 穀雨 立夏 小滿 芒種 夏至 小暑 大暑 立秋 處暑 白露 秋分 寒露 霜降 立冬 小雪 大雪 冬至 小寒 大寒 正月 二月 三月 四月 五月 "
                "六月 七月 八月 九月 十月 白羊 金牛 陰陽 巨蟹 獅子 雙女 天秤 天蝎 人馬 磨羯 寶瓶 雙魚",
    "plants": "人參 甘草 黃連 黃芩 大黃 當歸 附子 半夏 細辛 麻黃 桂枝 芍藥 茯苓 白朮 防風 柴胡 升麻 葛根 桔梗 知母 貝母 地黃 牛膝 遠志 "
              "菖蒲 菊花 薄荷 荊芥 杏仁 桃仁 紅花 丹參 玄參 沙參 牡丹 蒼朮 厚朴 枳實 陳皮 乾薑 生薑 大棗 五味 天麻 川芎 艾 蓮花 木香 沉香 "
              "乳香 沒藥 胡椒 丁香 豆蔻 檳榔 車前 茵陳 續斷 狼毒 烏頭",
    "body, baths": "頭 目 耳 鼻 口 舌 手 足 心 肝 脾 肺 腎 膽 胃 大腸 小腸 膀胱 三焦 血 氣 骨 髓 腦 女子 婦人 任脈 督脈 衝脈 帶脈 湧泉 "
                   "曲池 尺澤 陽池 天池 風池 溫泉 湯 水 井 海 氣海 血海 關元 命門 丹田 百會 太衝 胎 子宮 月水 經脈 足三里",
}
LABELS = {"stars": {"Ls"}, "calendar": {"Lz"}, "plants": {"Lf", "Lp"}, "body, baths": {"Ln", "Lt"}}
INITIAL = [("ɦdʑ", "N"), ("ɦg", "G"), ("ɦd", "N"), ("ɦb", "M"), ("ts", "C"), ("dz", "C"), ("tɕ", "C"), ("dʑ", "C"), ("m", "M"), ("n", "N"),
           ("ŋ", "G"), ("kʰ", "K"), ("k", "K"), ("g", "K"), ("h", "H"), ("ɦ", ""), ("p", "P"), ("b", "P"), ("t", "T"), ("d", "T"),
           ("s", "S"), ("ɕ", "S"), ("z", "S"), ("ʑ", "S"), ("l", "L"), ("r", "L"), ("j", ""), ("w", ""), ("ʔ", "")]
FINAL = {"b": "p", "d": "r", "g": "k", "m": "m", "n": "n", "ŋ": "g", "r": "r", "l": "l"}
VOWEL = {"a": "a", "e": "i", "i": "i", "o": "o", "u": "o"}
SIGNS = {"k": "K", "ckh": "K", "t": "T", "cth": "T", "p": "P", "f": "P", "cph": "P", "cfh": "P", "d": "N", "ch": "C", "sh": "S", "s": "S",
         "l": "L", "r": "L", "a": "a", "o": "o", "e": "i", "ee": "i", "eee": "i", "eo": "o"}
ENDS = {"dy": "ag", "iin": "n", "in": "n", "m": "m", "y": "i", "l": "l", "r": "r", "d": "n", "g": "g", "s": "k"}
NASAL_MARK = {"K": "G", "T": "N", "P": "M"}
NEAR = [set("KGHC"), set("CS"), set("NM"), set("nmg"), set("rlkp"), set("aio"), set("NT"), set("MP"), set("nN"), set("mM"), set("rlL")]
KEYS = "ours", "achung"


def dunhuang():
    """character → (initial, final) as spelled most often in Tibetan letters, and a rule for all other characters"""
    seen = defaultdict(Counter)
    for line in (FOLDER / FILES[TIBETAN]).read_text().splitlines():
        cells = line.split("\t")
        if len(cells) > 3 and line[0] not in "/@":
            for character, note in re.findall(rf"([{HAN}])\{{([^}}]*)\}}", cells[3]):
                seen[character][("" if cells[0] in ZERO else cells[0], cells[1])] += 1 + len(re.findall("[、；]", note))
    known = {c: n.most_common(1)[0][0] for c, n in seen.items()}
    split = lambda s: re.match(r"([^aɑɐæeɛəiɨoɔuʊyøœɤɯʌ]*)(.*)", s).groups()
    tang = {c: split(s) for c, s in readings(CORE["Tang"]).items()}
    rules = [defaultdict(Counter), defaultdict(Counter)]
    for c, parts in known.items():
        for rule, old, new in zip(rules, tang.get(c, ()), parts):
            rule[old][new] += 1
    for c, parts in tang.items():
        if c not in known and all(old in rule for rule, old in zip(rules, parts)):
            known[c] = tuple(rule[old].most_common(1)[0][0] for rule, old in zip(rules, parts))
    return known, set(seen)


def name_classes(initial, final):
    onset = next((v for start, v in INITIAL if initial.startswith(start)), "")
    vowel = next((VOWEL[c] for c in final if c in VOWEL), "")
    return onset + vowel + FINAL.get(final[-1], "")


def label_classes(word, key):
    """every reading of a label: with and without its o-/qo- in front"""
    units = k.UNITS.findall(word.translate(k.VARIANT_SIGNS))
    out = []
    for start in {0, int(len(units) > 2 and units[0] in ("o", "qo"))}:
        rest, classes = units[start:], ""
        for i, unit in enumerate(rest):
            last = i == len(rest) - 1
            if unit == "y" and i == 0 and len(rest) > 1:
                classes += "y" if key == "achung" and SIGNS.get(rest[1]) in NASAL_MARK else "G"
            elif unit == "dy" and i and SIGNS.get(rest[i - 1], "") in tuple("aio"):
                classes += "g"
            elif last or unit in ("iin", "in", "dy", "m", "y", "g"):
                classes += ENDS.get(unit, SIGNS.get(unit, ""))
            else:
                classes += SIGNS.get(unit, "")
        out.append(re.sub("y(.)", lambda m: NASAL_MARK[m[1]], classes))
    return out


def cost(a, b):
    return 0 if a == b else 0.4 if any(a in near and b in near for near in NEAR) else 1


@cache
def distance(a, b):
    row = np.arange(len(b) + 1) * 0.8
    for i, x in enumerate(a, 1):
        previous, row = row, [0.8 * i]
        for j, y in enumerate(b, 1):
            row.append(min(previous[j] + 0.8, row[j - 1] + 0.8, previous[j - 1] + cost(x, y)))
    return row[-1] / max(len(a), len(b), 1)


def best(classes, labels):
    return min((distance(classes, read), word) for word, reads in labels.items() for read in reads)


def main():
    spelled, attested = dunhuang()
    sounds = lambda name: "".join(name_classes(*spelled[c]) for c in name)
    names = {group: [n for n in dict.fromkeys(text.split()) if all(c in spelled for c in n)] for group, text in LISTS.items()}
    pool = [c for group in names.values() for n in group for c in n]
    rng = random.Random(1)
    randoms = {size: [sounds(rng.choices(pool, k=size)) for _ in range(RANDOM_NAMES)] for size in (1, 2, 3)}
    print({g: f"{len(n)} of {len(LISTS[g].split())} names" for g, n in names.items()},
          f"characters attested at Dunhuang: {np.mean([c in attested for c in pool]):.0%}")
    words = defaultdict(set)
    for t in tokens():
        if t.locus == "L" and re.fullmatch("[a-z]{3,}", t.word):
            for group, kinds in LABELS.items():
                if t.locus_type in kinds:
                    words[group].add(t.word)
    for key in KEYS:
        labels = {g: {w: label_classes(w, key) for w in sorted(ws)} for g, ws in words.items()}
        null = {(g, size): np.array([best(r, labels[g])[0] for r in randoms[size]]) for g in labels for size in randoms}
        print(f"\nkey {key}: median p of a list (row) against the labels of a section (column); 0.50 = chance; share with p < 0.05")
        print(" " * 14 + "".join(f"{g} ({len(labels[g])})".rjust(20) for g in labels))
        rows = {}
        for group in names:
            cells = []
            for section in labels:
                found = []
                for name in names[group]:
                    d, word = best(sounds(name), labels[section])
                    reference = null[section, len(name)]
                    found.append(((reference < d - 1e-9).mean() + (abs(reference - d) < 1e-9).mean() / 2, name, word, d))
                rows[group, section] = sorted(found)
                p = np.array([f[0] for f in found])
                cells.append(f"{np.median(p):.2f}  {(p < 0.05).mean():.0%}".rjust(20))
            print(f"{group:14}" + "".join(cells))
        for group in names:
            print(f"  best {group}: " + "  ".join(f"{n} {'+'.join(''.join(spelled[c]) for c in n)} ~ {w} ({p:.2f})" for p, n, w, _ in rows[group, group][:SHOWN]))


if __name__ == "__main__":
    main()
