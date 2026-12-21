#!/usr/bin/env python3
"""Calendar names of any tradition against the Voynich calendar pages, by consonant skeleton in our sound classes
(beliefs.md → Current sound mapping). Vowels are ignored on both sides; one class covers k/g/h, t/d, p/b …
1  zodiac pages: does each page carry words closer to ITS sign's name than to the other signs' names?
   statistic = mean rank of the own page among all pages for each name; null = page↔sign shuffled
2  f67r1: the 12 radial labels (all their words) in order against 12-name sets, best of 24 rotations/directions;
   null = 12 random whole label lines from other pages
Non-Chinese names romanized from memory; Chinese names read through Unihan (Mandarin, Cantonese)."""
import itertools
import random
import re
from collections import defaultdict
from functools import cache

from entropy_languages import unihan
from sound_classes import strip_tones
from voynich_corpus import tokens

SEED = 1
PERMUTATIONS = 10_000
RANDOM_LABEL_SETS = 2_000
MIN_SKELETON = 2
F67R1_LABELS = ["otaldy", "otoky", "seeaiir", "ykees ary", "sosaiir", "oteey dar", "yto daiir", "sheosam", "ykeeody",
                "okeol sal", "okeey sar", "dalary"]  # ZL lines 8–19, whole labels; a name may sit in any word of its label
SIGNS = ["aries", "taurus", "gemini", "cancer", "leo", "virgo", "libra", "scorpio", "sagittarius", "capricorn",
         "aquarius", "pisces"]
ZODIAC_PAGES = {"f70v2": "pisces", "f70v1": "aries", "f71r": "aries", "f71v": "taurus", "f72r1": "taurus",
                "f72r2": "gemini", "f72r3": "cancer", "f72v3": "leo", "f72v2": "virgo", "f72v1": "libra",
                "f73r": "scorpio", "f73v": "sagittarius"}
# 12-name sets in zodiac order (Aries first); Chinese sets as characters
NAME_SETS = {
    "Arabic signs": "hamal thawr jawza saratan asad sunbula mizan aqrab qaws jady dalw hut",
    "Persian signs": "barra gav dopaykar kharchang shir khusha tarazu kazhdum kaman buz dol mahi",
    "Hebrew signs": "taleh shor teomim sartan aryeh betulah moznayim akrav keshet gedi deli dagim",
    "Latin signs": "aries taurus gemini cancer leo virgo libra scorpio sagittarius capricornus aquarius pisces",
    "Greek signs": "krios tauros didymoi karkinos leon parthenos zygos skorpios toxotes aigokeros hydrochoos ichthyes",
    "Persian months": "farvardin ordibehesht khordad tir mordad shahrivar mehr aban azar dey bahman esfand",
    "Syriac-Arabic months": "nisan ayyar haziran tammuz ab aylul tishrin tishrin kanun kanun shubat adhar",
    "Hebrew months": "nisan iyyar sivan tammuz av elul tishrei cheshvan kislev tevet shevat adar",
    "Chinese signs (Tang)": "白羊 金牛 陰陽 巨蟹 獅子 雙女 天秤 天蝎 人馬 磨羯 寶瓶 雙魚",
    "Chinese solar terms": "春分清明 穀雨立夏 小滿芒種 夏至小暑 大暑立秋 處暑白露 秋分寒露 霜降立冬 小雪大雪 冬至小寒 大寒立春 雨水驚蟄",
    "Chinese branches": "卯 辰 巳 午 未 申 酉 戌 亥 子 丑 寅",
    "Chinese animals": "兔 龍 蛇 馬 羊 猴 雞 狗 豬 鼠 牛 虎",
    "Chinese month numerals": "二 三 四 五 六 七 八 九 十 冬 臘 正",
    # Arabic lunar mansions (manazil, 12°51' each from 0° Aries) overlapping each sign; the article al- is left out,
    # since o- is tested as al-; '_' joins words of one name
    "Arabic lunar mansions": "sharatayn/butayn/thurayya thurayya/dabaran/haqa haqa/hana/dhira nathra/tarf/jabha "
                             "jabha/zubra/sarfa sarfa/awwa/simak ghafr/zubana/iklil iklil/qalb/shawla "
                             "shawla/naaim/balda sad_dhabih/sad_bula/sad_suud sad_suud/sad_akhbiya/fargh_muqaddam "
                             "fargh_muqaddam/fargh_muakhkhar/batn_hut/risha",
    "Turkic animals": "tavishqan luu yilan yunt qoy bichin taqighu it tonguz sichqan ud bars",
}
# 28 lunar mansions, each list in its own traditional order (rotation and direction are searched); from memory.
# Mongolian astrology took its mansion names from the Tibetan and Sanskrit lists, so Tibetan stands in for Mongolian.
MANSION_SETS = {
    "Arabic manazil": "sharatan butayn thurayya dabaran haqa hana dhira nathra tarf jabha zubra sarfa awwa simak ghafr "
                      "zubana iklil qalb shawla naaim balda sad_dhabih sad_bula sad_suud sad_akhbiya fargh_muqaddam "
                      "fargh_muakhkhar batn_hut",
    "Chinese xiu (Tang)": "角 亢 氐 房 心 尾 箕 斗 牛 女 虛 危 室 壁 奎 婁 胃 昴 畢 觜 參 井 鬼 柳 星 張 翼 軫",
    "Sanskrit nakshatra": "ashvini bharani krittika rohini mrigashira ardra punarvasu pushya ashlesha magha "
                          "purvaphalguni uttaraphalguni hasta chitra svati vishakha anuradha jyeshtha mula purvashadha "
                          "uttarashadha abhijit shravana dhanishtha shatabhisha purvabhadrapada uttarabhadrapada revati",
    "Persian (Bundahishn)": "padevar peshparviz parviz paha avesar besn rakhvad taraha avra nahn miyan avdem mashaha spur "
                            "husru srob nur gel garafsha varant gau goi muru bunda kahtsar vaht miyan kaht",
    "Tibetan rgyu skar": "tha_skar bra_nye smin_drug snar_ma mgo lag nabs_so rgyal skag mchu gre dbo me_bzhi nag_pa sa_ri "
                         "sa_ga lha_mtshams snron snrubs chu_stod chu_smad byi_bzhin gro_bzhin mon_gre mon_gru "
                         "khrums_stod khrums_smad nam_gru",
}
RING_SAMPLES = 1_000
# Arabic names of the bright stars on medieval European astrolabe retes, article al- left out (from memory)
ASTROLABE_STARS = ("surrat_faras mirach ras_ghul dabaran rijl ayyuq yad_jawza abur ghumaysa qalb_asad fard dhanab_asad "
                   "simak simak_ramih fakka qalb_aqrab waqi tair dhanab_dajaja fam_hut markab saq banat_nash jawn dubb "
                   "kawkab ras_hawwa ras_jathi minkar hanaa unuq_hayya sharatan").split()
STAR_PAGES = ("f68r1", "f68r2", "f68r3", "f67v1", "f67v2")  # star-label pages
# rings of about 28 items: page → which lines (None = all label lines) and whether each word is an item (else each line)
RINGS = {"f69v radial labels": ("f69v", "R", False), "f67r2 red ring words": ("f67r2", range(1, 13), True),
         "f68r1 star labels": ("f68r1", "L", False)}

# romanized letters → our classes; longest spelling first; vowels and glides dropped
LETTER_CLASSES = [("dh", "T"), ("kh", "K"), ("gh", "K"), ("sh", "S"), ("ch", "TS"), ("zh", "TS"), ("th", "T"), ("ph", "P"),
                  ("ng", "NG"), ("ts", "TS"), ("dz", "TS"), ("tz", "TS"), ("b", "P"), ("p", "P"), ("t", "T"),
                  ("d", "T"), ("k", "K"), ("g", "K"), ("q", "K"), ("c", "K"), ("h", "K"), ("x", "S"), ("s", "S"),
                  ("z", "S"), ("j", "TS"), ("f", "F"), ("v", "F"), ("m", "M"), ("n", "N"), ("l", "L"), ("r", "R")]
PINYIN_CLASSES = [("zh", "TS"), ("ch", "TS"), ("sh", "S"), ("ng", "NG"), ("j", "TS"), ("q", "TS"), ("x", "S"),
                  ("z", "TS"), ("c", "TS"), ("r", "R")]  # pinyin letters that differ from the general table
EVA_CLASSES = [("ckh", "K"), ("cth", "T"), ("cph", "P"), ("cfh", "P"), ("sh", "S"), ("iin", "N"),
               ("in", "N"), ("dy", "NG"), ("qo", ""), ("k", "K"), ("t", "T"), ("p", "P"), ("f", "F"),
               ("l", "L"), ("r", "R"), ("s", "S"), ("m", "M"), ("g", "NG")]
# signs with two readings under the current key (beliefs.md): every combination is tried, on both sides of the test
EVA_AMBIGUOUS = {"ch": ("TS", "K"),  # breathy key: ch alone = h/q (K) or ch/c (TS)
                 "d": ("N", "T")}  # d = nᵈ, the Late Tang post-stopped nasal: n or d


def skeleton(text, table):
    out, i = [], 0
    while i < len(text):
        spelling, cls = next(((sp, c) for sp, c in table if text.startswith(sp, i)), (text[i], None))
        if cls and (not out or out[-1] != cls):
            out.append(cls)
        i += len(spelling)
    return tuple(out)


@cache
def eva_skeletons(word):
    """the word's skeleton under every reading of its ambiguous signs; prefixes and onset ŋ- carry no consonant of the name"""
    word = re.sub(r"^y", "", re.sub(r"^q?o", "", word))
    signs = list(EVA_AMBIGUOUS)
    tables = [[(sign, choice[signs.index(sign)]) for sign in signs] + EVA_CLASSES
              for choice in itertools.product(*EVA_AMBIGUOUS.values())]
    return tuple({skeleton(word, table) for table in tables})


def label_skeletons(label):
    """all skeletons of all words of a label"""
    return tuple(s for word in label.split() for s in eva_skeletons(word))


def chinese_skeletons(characters):
    """one skeleton per variety (Mandarin, Cantonese) for a run of characters"""
    out = []
    for field, clean in (("kMandarin", strip_tones), ("kCantonese", lambda r: re.sub(r"\d", "", r))):
        readings = unihan(field)
        romanized = "".join(clean(readings[c]) for c in characters if c in readings)
        out.append(skeleton(romanized, PINYIN_CLASSES + LETTER_CLASSES if field == "kMandarin" else LETTER_CLASSES))
    return out


@cache
def name_skeletons(name):
    """skeletons of a name slot; '/' separates alternatives (several mansions fall into one sign)"""
    if "/" in name:
        return [s for alternative in name.split("/") for s in name_skeletons(alternative)]
    if re.search(r"[\u4e00-\u9fff]", name):
        return chinese_skeletons(name)
    return [skeleton(name, LETTER_CLASSES)]


def lcs(a, b):
    table = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            table[i + 1][j + 1] = table[i][j] + 1 if x == y else max(table[i][j + 1], table[i + 1][j])
    return table[-1][-1]


def similarity(name_variants, word_variants):
    """shared consonant classes in order, over the longer skeleton (0 … 1), best variety and best reading"""
    return max((lcs(n, w) / max(len(n), len(w)) for n in name_variants if n for w in word_variants if w), default=0.0)


def page_words():
    words = defaultdict(set)
    for t in tokens():
        if t.folio in ZODIAC_PAGES and len((s := eva_skeletons(t.word))[0]) >= MIN_SKELETON:
            words[t.folio].add(s)
    return words


def zodiac_test(name_set, words, rng):
    names = name_set.split()
    pages = list(ZODIAC_PAGES)
    score = {(p, n): max(similarity(name_skeletons(names[SIGNS.index(sign)]), w) for w in words[p])
             for p in pages for sign in SIGNS for n in [sign]}

    def mean_rank(assignment):
        ranks = []
        for sign in set(assignment.values()):
            ordered = sorted(pages, key=lambda p: -score[(p, sign)])
            ranks += [ordered.index(p) + 1 for p in pages if assignment[p] == sign]
        return sum(ranks) / len(ranks)

    observed = mean_rank(ZODIAC_PAGES)
    signs = list(ZODIAC_PAGES.values())
    null = []
    for _ in range(PERMUTATIONS):
        rng.shuffle(signs)
        null.append(mean_rank(dict(zip(pages, signs))))
    p = sum(n <= observed for n in null) / len(null)
    return observed, sum(null) / len(null), p


def ordered_score(name_variants, labels):
    best = 0.0
    for direction in (labels, labels[::-1]):
        for shift in range(len(direction)):
            rotated = direction[shift:] + direction[:shift]
            best = max(best, sum(similarity(n, w) for n, w in zip(name_variants, rotated)))
    return best


def f67r1_test(name_set, label_pool, rng):
    names = [name_skeletons(n) for n in name_set.split()]
    observed = ordered_score(names, [label_skeletons(label) for label in F67R1_LABELS])
    null = [ordered_score(names, rng.sample(label_pool, len(F67R1_LABELS))) for _ in range(RANDOM_LABEL_SETS)]
    return observed, sum(null) / len(null), sum(n >= observed for n in null) / len(null)


def ring_items(folio, which, by_word):
    """the ring's items in transcription order, each item a label string"""
    lines = defaultdict(list)
    for t in tokens():
        if t.folio == folio and (t.line in which if isinstance(which, range) else t.locus.startswith(which)):
            lines[t.line].append(t.word)
    ordered = [lines[n] for n in sorted(lines)]
    return [w for line in ordered for w in line] if by_word else [" ".join(line) for line in ordered]


def ring_score(names, items):
    """best summed similarity over all rotations and both directions, names and items of any lengths (wraps around)"""
    matrix = [[similarity(n, item) for item in items] for n in names]
    size = len(items)
    return max(sum(matrix[i][(start + step * i) % size] for i in range(min(len(names), size)))
               for start in range(size) for step in (1, -1))


def ring_test(name_set, items, label_pool, rng):
    names = [name_skeletons(n) for n in name_set.split()]
    observed = ring_score(names, [label_skeletons(item) for item in items])
    null = [ring_score(names, rng.sample(label_pool, len(items))) for _ in range(RING_SAMPLES)]
    return observed, sum(null) / len(null), (sum(n >= observed for n in null) + 1) / (len(null) + 1)


def best_ring_alignment(name_set, items):
    """(name, item, similarity) rows of the best alignment, for printing"""
    names, labels = name_set.split(), [label_skeletons(item) for item in items]
    size, best = len(items), None
    for start in range(size):
        for step in (1, -1):
            rows = [(names[i], items[(start + step * i) % size], similarity(name_skeletons(names[i]),
                     labels[(start + step * i) % size])) for i in range(min(len(names), size))]
            if best is None or sum(r[2] for r in rows) > sum(r[2] for r in best):
                best = rows
    return best


def stars_main():
    """each astrolabe star's best label on the star pages (summed), against the same number of labels from other pages"""
    rng = random.Random(SEED)
    labels = defaultdict(list)
    for t in tokens():
        if t.locus.startswith(("L", "R")):
            labels[t.folio in STAR_PAGES].append((t.word, label_skeletons(t.word)))
    names = [(n, name_skeletons(n)) for n in ASTROLABE_STARS]
    score = lambda pool: sum(max(similarity(sk, w) for _, w in pool) for _, sk in names)
    observed = score(labels[True])
    null = [score(rng.sample(labels[False], len(labels[True]))) for _ in range(RING_SAMPLES)]
    p = (sum(n >= observed for n in null) + 1) / (len(null) + 1)
    print(f"## 4  {len(names)} astrolabe stars against {len(labels[True])} star-page labels: {observed:.2f}, "
          f"null {sum(null) / len(null):.2f}, p {p:.3f}")
    for name, sk in names:
        word, best = max(((w, similarity(sk, w_sk)) for w, w_sk in labels[True]), key=lambda x: x[1])
        print(f"  {name:14} {word:12} {best:.2f}")


def mansions_main():
    rng = random.Random(SEED)
    print(f"## 3  28 lunar mansions against rings of ~28 items (null: {RING_SAMPLES} random sets of the same kind of"
          " item — label words, or whole label lines — from other pages)")
    for ring, (folio, which, by_word) in RINGS.items():
        items = ring_items(folio, which, by_word)
        label_lines = defaultdict(list)
        for t in tokens():
            if t.locus.startswith(("L", "R")) and t.folio != folio:
                label_lines[(t.folio, t.line)].append(t.word)
        label_pool = [label_skeletons(w) for line in label_lines.values() for w in line] if by_word else \
            [label_skeletons(" ".join(line)) for line in label_lines.values()]
        print(f"\n{ring}: {len(items)} items")
        for name, names in MANSION_SETS.items():
            observed, null_mean, p = ring_test(names, items, label_pool, rng)
            print(f"  {name:22} {observed:5.2f}   null {null_mean:5.2f}   p {p:.3f}")
            if p < 0.05:
                print("    " + " · ".join(f"{n} {i} {s:.2f}" for n, i, s in best_ring_alignment(names, items) if s >= 0.5))


def main():
    rng = random.Random(SEED)
    words = page_words()
    label_lines = defaultdict(list)  # every label line elsewhere, as whole labels like F67R1_LABELS
    for t in tokens():
        if t.locus.startswith(("L", "R")) and t.folio != "f67r1":
            label_lines[(t.folio, t.line)].append(t.word)
    label_pool = [label_skeletons(" ".join(words)) for words in label_lines.values()]
    tests = len(NAME_SETS)
    print(f"Bonferroni threshold for {tests} name sets: p < {0.05 / tests:.4f}")
    print("\n## 1  zodiac pages: mean rank of the own page (1 = best of 12 pages; lower is better)")
    for name, names in NAME_SETS.items():
        observed, null_mean, p = zodiac_test(names, words, rng)
        print(f"  {name:24} own page rank {observed:5.2f}   null {null_mean:5.2f}   p {p:.3f}")
    print("\n## 2  f67r1 labels in order: summed similarity, best of 24 alignments (higher is better)")
    for name, names in NAME_SETS.items():
        observed, null_mean, p = f67r1_test(names, label_pool, rng)
        print(f"  {name:24} {observed:5.2f}   null {null_mean:5.2f}   p {p:.3f}")


if __name__ == "__main__":
    import sys
    stars_main() if "--stars" in sys.argv else mansions_main() if "--mansions" in sys.argv else main()
