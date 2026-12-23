"""The 12-item lists (f67r1 sector labels, f67r2 red ring) against Chinese 12-name sets: branches, animals,
month numbers, seasonal months, pitch pipes, Jupiter stations, Tang zodiac signs.
Each character is spelled with our current key from its CORE + Dunhuang sounds (year_spellings.spellings);
similarity = 1 − edit distance / length between bare forms (prefixes o-, qo-, y- dropped on both sides).
A name scores the mean of its characters' best matches among the label's words. Best of 24 alignments
(12 starts × 2 directions) against random sets of 12 label lines from other pages.
usage: PYTHONPATH=. python3 branch_labels.py > branch_labels.out"""
import random
from collections import defaultdict
from functools import cache

from collections import Counter

from bath_homophones import TEXTS
from calendar_names import F67R1_LABELS, ring_items
from entropy_languages import body
from homonyms import dialects
from voynich_corpus import tokens
from year_spellings import spellings

SEED, RANDOM_SETS, RANDOM_NAME_SETS = 1, 2000, 300
COMMON_CHARACTERS = 600
PREFIXES = ("qo", "o", "y")
NAME_SETS = {
    "earthly branches": "子 丑 寅 卯 辰 巳 午 未 申 酉 戌 亥",
    "12 animals": "鼠 牛 虎 兔 龍 蛇 馬 羊 猴 雞 狗 豬",
    "month numbers": "正 二 三 四 五 六 七 八 九 十 冬 臘",
    "month numbers + 月": "正月 二月 三月 四月 五月 六月 七月 八月 九月 十月 冬月 臘月",
    "seasonal months": "孟春 仲春 季春 孟夏 仲夏 季夏 孟秋 仲秋 季秋 孟冬 仲冬 季冬",
    "pitch pipes": "太簇 夾鐘 姑洗 仲呂 蕤賓 林鐘 夷則 南呂 無射 應鐘 黃鐘 大呂",
    "Jupiter stations": "星紀 玄枵 娵訾 降婁 大梁 實沈 鶉首 鶉火 鶉尾 壽星 大火 析木",
    "Tang zodiac signs": "白羊 金牛 陰陽 巨蟹 獅子 雙女 天秤 天蝎 人馬 磨羯 寶瓶 雙魚",
}
SOUNDS = dialects()


def bare(word):
    return next((word[len(p):] for p in PREFIXES if word.startswith(p) and len(word) > len(p)), word)


@cache
def character_forms(character):
    forms = set()
    for table in SOUNDS.values():
        if table.get(character):
            forms |= {bare(s) for s in spellings(table[character], {})}
    return frozenset(forms)


@cache
def edit_similarity(a, b):
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        previous, row[0] = row[0], i
        for j, y in enumerate(b, 1):
            previous, row[j] = row[j], min(row[j] + 1, row[j - 1] + 1, previous + (x != y))
    return 1 - row[-1] / max(len(a), len(b), 1)


def name_score(name, label_words):
    scores = [max((edit_similarity(f, w) for f in character_forms(c) for w in label_words), default=0) for c in name]
    return sum(scores) / len(scores)


def best_alignment(names, labels):
    matrix = [[name_score(n, label) for label in labels] for n in names]
    size = len(labels)
    return max((sum(matrix[i][(start + step * i) % size] for i in range(size)), start, step)
               for start in range(size) for step in (1, -1))


def label_pool(excluded):
    lines = defaultdict(list)
    for t in tokens():
        if t.locus.startswith(("L", "R")) and t.folio not in excluded:
            lines[t.folio, t.line].append(bare(t.word))
    return list(lines.values())


def random_name_sets(rng, length):
    """second control: 12 random common characters (or pairs) on the SAME labels; a Chinese-looking list gains from them too"""
    text = "".join(body(f) for f in TEXTS.values())
    common = [c for c, _ in Counter(c for c in text if "\u4e00" <= c <= "\u9fff").most_common(COMMON_CHARACTERS)]
    common = [c for c in common if character_forms(c)]
    return [["".join(rng.sample(common, length)) for _ in range(12)] for _ in range(RANDOM_NAME_SETS)]


def test(title, labels, pool, rng):
    labels = [[bare(w) for w in label.split()] for label in labels]
    print(f"\n## {title}: summed similarity, best of 24 alignments (Bonferroni p < {0.05 / len(NAME_SETS):.4f})")
    print("   p = against random label lines; rank = against random common-character sets on these labels")
    chinese_null = {k: [best_alignment(s, labels)[0] for s in random_name_sets(rng, k)] for k in (1, 2)}
    nulls = [rng.sample(pool, len(labels)) for _ in range(RANDOM_SETS)]
    for name, names in NAME_SETS.items():
        names = names.split()
        observed, start, step = best_alignment(names, labels)
        null = [best_alignment(names, sample)[0] for sample in nulls]
        p = (sum(n >= observed for n in null) + 1) / (len(null) + 1)
        same_length = chinese_null[len(names[0])]
        rank = (sum(n >= observed for n in same_length) + 1) / (len(same_length) + 1)
        print(f"  {name:20} {observed:5.2f}   null {sum(null) / len(null):5.2f}   p {p:.3f}   random characters {sum(same_length) / len(same_length):5.2f}  rank {rank:.3f}")
        if rank < 0.1:
            print("     " + "  ".join(f"{n}={' '.join(labels[(start + step * i) % len(labels)])}"
                                     for i, n in enumerate(names)))


def main():
    rng = random.Random(SEED)
    pool = label_pool({"f67r1", "f67r2"})
    test("f67r1 sector labels", F67R1_LABELS, pool, rng)
    test("f67r2 red ring", ring_items("f67r2", range(1, 13), False), pool, rng)


if __name__ == "__main__":
    main()
