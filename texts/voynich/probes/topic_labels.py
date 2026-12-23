"""Copy-free tests by meaning (user 2026-12-23: "lining up passages would assume one has an identical copy … other ways forward?").
A  section topic words: do the words typical of a Voynich section sound like the characters typical of the matching Chinese
   subject more than like those of the other subjects? Voynich words by log-odds within one Currier language
   (section_keywords.log_odds); Chinese characters by log-odds of 本草 (herbal) and 傷寒論 (recipes) against the other
   medical texts, plus fixed hand lists for the sky and the bath (no corpus). Statistic per section: similarity to its own
   subject minus the mean similarity to the other subjects, so a section whose words are easy to match cancels out.
   Null: the section's pages drawn at random from its pool (same language), the enrichment recomputed.
B  labels against pictures: zodiac nymph labels against month names, 二十八宿, 十二辰, 二十四節氣; plant, root and jar
   labels against the 本草 herb names. Score = mean over the names of the best-fitting label. Nulls: labels of other
   kinds matched in syllable count, and invented names of the same lengths (a character shared by half the names kept).
Similarity: each Voynich syllable against each character, best of six varieties (graded, sound_similarity), a word or
label aligned with a name at the best offset (isomorph_cribs.units: prefixes and unreadable pieces dropped).
usage: PYTHONPATH=. python3 topic_labels.py   (writes topic_labels.out)"""
import random
import statistics
from collections import Counter, defaultdict
from functools import cache
from pathlib import Path

from bath_homophones import TEXTS
from entropy_languages import HAN, body
from expected_pairs import herb_names
from freq_candidates import VARIETIES, plain
from isomorph_cribs import FUZZY_VARIETIES, units
from labels import label_lines, triple
from read_aloud import eva_to_unicode
from section_keywords import MIN_COUNT, MIN_PAGES, log_odds
from chinese_varieties import readings
from sound_similarity import similarity
from voynich_corpus import tokens

import numpy as np

SEED = 1
TOP_WORDS = 25  # enriched Voynich words per section
TOP_CHARACTERS = 40  # characters per Chinese subject
NULL_DRAWS = 200
LABEL_NULL_DRAWS = 200
INVENTED_DRAWS = 30
SHOWN_PAIRS = 10
OUT = Path(__file__).with_suffix(".out")

HERBAL_TEXTS, RECIPE_TEXTS, OTHER_MEDICAL = ["本草"], ["傷寒論"], ["黃帝內經"]
# fixed before looking at any result: 40 characters each
SKY = list("天日月星辰宿斗年歲春夏秋冬時晦朔望昏旦夜角亢氐房心尾箕牛女虛危室壁奎婁胃昴畢參井鬼柳")
BATH = list("水浴湯洗沐浸漬淋溫熱寒冷泉池身體骨肉皮膚血氣汗經脈腹胞胎產乳腰足手頭面目口陰子")
SUBJECTS = {"herbal": None, "recipes": None, "sky": SKY, "bath": BATH}
# Voynich section rows: (name, illustration codes, Currier language or None for any, Chinese subject)
ROWS = [("herbal A", "H", "A", "herbal"), ("herbal B", "H", "B", "herbal"), ("pharma A", "P", "A", "herbal"),
        ("recipes B", "S", "B", "recipes"), ("bath B", "B", "B", "bath"), ("sky (zodiac, astro, cosmo)", "ZAC", None, "sky")]

MONTHS = ["正月", "二月", "三月", "四月", "五月", "六月", "七月", "八月", "九月", "十月", "十一月", "十二月"]
MANSIONS = list("角亢氐房心尾箕斗牛女虛危室壁奎婁胃昴畢觜參井鬼柳星張翼軫")
BRANCHES = list("子丑寅卯辰巳午未申酉戌亥")
SOLAR_TERMS = ["立春", "雨水", "驚蟄", "春分", "清明", "穀雨", "立夏", "小滿", "芒種", "夏至", "小暑", "大暑",
               "立秋", "處暑", "白露", "秋分", "寒露", "霜降", "立冬", "小雪", "大雪", "冬至", "小寒", "大寒"]
CALENDAR = {"months": MONTHS, "二十八宿": MANSIONS, "十二辰": BRANCHES, "二十四節氣": SOLAR_TERMS}
ZODIAC_KINDS, PLANT_KINDS = {"Lz"}, {"Lp", "Lf", "Lc"}

TABLES = {v: readings(VARIETIES[v]) for v in FUZZY_VARIETIES}
GLYPH = eva_to_unicode()


@cache
def syllable_fit(syllable, character):
    """best similarity over the six varieties; 0 when no variety reads the character"""
    return max((similarity(syllable, v, *plain(table[character], v)) for v, table in TABLES.items() if table.get(character)), default=0)


@cache
def syllables(words):
    return tuple(s for s, _ in units(list(words), "syllable"))


def fit(sounds, name):
    """a word's syllables against a name's characters at the best offset; the shorter side is spread over the longer"""
    k, m = len(sounds), len(name)
    if not k or not m:
        return 0
    if k >= m:
        return max(sum(syllable_fit(sounds[o + i], name[i]) for i in range(m)) / m for o in range(k - m + 1))
    return max(sum(syllable_fit(sounds[i], name[o + i]) for i in range(k)) / m for o in range(m - k + 1))


def readings_of(character):
    return " ".join(f"{FUZZY_VARIETIES[v].split()[0]} {table[character]}" for v, table in TABLES.items() if table.get(character))


def medical_counts(names):
    return Counter(c for n in names for run in HAN.findall(body(TEXTS[n])) for c in run)


def subjects():
    herbal, recipes, other = (medical_counts(n) for n in (HERBAL_TEXTS, RECIPE_TEXTS, OTHER_MEDICAL))
    for name, own, rest in (("herbal", herbal, recipes + other), ("recipes", recipes, herbal + other)):
        scores = log_odds(own, rest)
        SUBJECTS[name] = sorted((c for c in scores if c in TABLES["T"] or c in TABLES["K"]), key=scores.get, reverse=True)[:TOP_CHARACTERS]
    return SUBJECTS


# ---------------------------------------------------------------- A: section topic words

def pages():
    """folio → (illustration, language, word counts)"""
    found = {}
    for t in tokens():
        if t.locus == "P":
            found.setdefault(t.folio, (t.I, t.L, Counter()))[2][t.word] += 1
    return found


def pool(row, by_page):
    _, sections, language, _ = row
    return [f for f, (i, lang, _) in by_page.items() if language is None or lang == language], \
           [f for f, (i, lang, _) in by_page.items() if i in sections and (language is None or lang == language)]


def enriched(own_pages, rest_pages, by_page):
    own, rest = Counter(), Counter()
    spread = Counter()
    for f in own_pages:
        own.update(by_page[f][2])
        spread.update(by_page[f][2].keys())
    for f in rest_pages:
        rest.update(by_page[f][2])
    scores = log_odds(own, rest)
    keep = [w for w in scores if own[w] >= MIN_COUNT and spread[w] >= MIN_PAGES and syllables((w,))]
    return sorted(keep, key=scores.get, reverse=True)[:TOP_WORDS]


@cache
def best_in_subject(word, subject):
    return max(fit(syllables((word,)), c) for c in SUBJECTS[subject])


def excess(words, subject):
    fits = {s: statistics.mean(best_in_subject(w, s) for w in words) for s in SUBJECTS}
    return fits[subject] - statistics.mean(v for s, v in fits.items() if s != subject), fits


def topic_words(rng):
    by_page = pages()
    out = ["## A  section topic words against Chinese subject characters", "",
           "Chinese subjects (40 characters each): " + "; ".join(f"{s}: {''.join(c)}" for s, c in SUBJECTS.items()), "",
           "| section | pages | own subject | " + " | ".join(SUBJECTS) + " | excess | null mean ± sd | z |", "|---|---|---|" + "---|" * (len(SUBJECTS) + 3)]
    zs, details = [], []
    for row in ROWS:
        everyone, own_pages = pool(row, by_page)
        rest = [f for f in everyone if f not in own_pages]
        words = enriched(own_pages, rest, by_page)
        real, fits = excess(words, row[3])
        nulls = []
        for _ in range(NULL_DRAWS):
            drawn = rng.sample(everyone, len(own_pages))
            nulls.append(excess(enriched(drawn, [f for f in everyone if f not in drawn], by_page), row[3])[0])
        mean, sd = statistics.mean(nulls), statistics.stdev(nulls)
        z = (real - mean) / sd
        zs.append(z)
        out.append(f"| {row[0]} | {len(own_pages)} | {row[3]} | " + " | ".join(f"{fits[s]:.3f}" for s in SUBJECTS)
                   + f" | {real:+.3f} | {mean:+.3f} ± {sd:.3f} | {z:+.1f} |")
        details.append((row, words))
    out += ["", f"Mean z over the {len(ROWS)} sections: {statistics.mean(zs):+.2f} (rows share pages and words, so not independent)", ""]
    out += ["### Best pairs: each section's enriched words with their best character of the own subject", ""]
    for row, words in details:
        best = sorted(((max((fit(syllables((w,)), c), c) for c in SUBJECTS[row[3]]), w) for w in words), reverse=True)[:SHOWN_PAIRS]
        out += [f"**{row[0]}** → {row[3]}", "", "| EVA | glyphs | reading | character | fit | readings |", "|---|---|---|---|---|---|"]
        for (score, c), w in best:
            eva, glyphs, reading = triple([w], GLYPH)
            out.append(f"| {eva} | {glyphs} | {reading} | {c} | {score:.2f} | {readings_of(c)} |")
        out.append("")
    return out


# ---------------------------------------------------------------- B: labels against pictures

def label_groups():
    groups = defaultdict(list)
    for (folio, number), (kind, _, words) in label_lines().items():
        if syllables(tuple(words)):
            groups[kind].append((folio, number, tuple(words)))
    return groups


def fits(labels, names):
    """labels x names matrix of fits"""
    return np.array([[fit(syllables(words), n) for n in names] for *_, words in labels], np.float32)


def names_fit(matrix):
    return float(matrix.max(axis=0).mean())


def random_names(names, characters, weights, rng):
    """invented names of the same lengths; a character in at least half of the names (月 of the months) stays in place"""
    shared = {c for c, n in Counter(c for name in names for c in set(name)).items() if n >= len(names) / 2}
    return ["".join(c if c in shared else rng.choices(characters, weights)[0] for c in n) for n in names]


def length_matched(labels, others, rng):
    """for each label a random other label with the same number of syllables (the nearest count when none has it)"""
    by_length = defaultdict(list)
    for k, (*_, words) in enumerate(others):
        by_length[len(syllables(words))].append(k)
    picked = []
    for *_, words in labels:
        n = len(syllables(words))
        nearest = min(by_length, key=lambda m: (abs(m - n), m))
        picked.append(rng.choice(by_length[nearest]))
    return picked


def label_test(title, labels, others, names, characters, weights, rng):
    own, other = fits(labels, names), fits(others, names)
    real = names_fit(own)
    shuffled = [names_fit(other[length_matched(labels, others, rng)]) for _ in range(LABEL_NULL_DRAWS)]
    invented = [names_fit(fits(labels, random_names(names, characters, weights, rng))) for _ in range(INVENTED_DRAWS)]
    z_labels = (real - statistics.mean(shuffled)) / statistics.stdev(shuffled)
    z_names = (real - statistics.mean(invented)) / statistics.stdev(invented)
    row = f"| {title} | {len(labels)} | {len(names)} | {real:.3f} | {statistics.mean(shuffled):.3f} | {z_labels:+.1f} | {statistics.mean(invented):.3f} | {z_names:+.1f} |"
    return row, z_labels, z_names


def best_label_pairs(labels, names):
    pairs = []
    for n in names:
        score, words = max((fit(syllables(words), n), words) for *_, words in labels)
        pairs.append((score, n, words))
    return sorted(pairs, reverse=True)[:SHOWN_PAIRS]


def labels_section(rng):
    groups = label_groups()
    zodiac = [x for k in ZODIAC_KINDS for x in groups[k]]
    plants = [x for k in PLANT_KINDS for x in groups[k]]
    not_zodiac = [x for k, xs in groups.items() if k not in ZODIAC_KINDS for x in xs]
    not_plants = [x for k, xs in groups.items() if k not in PLANT_KINDS for x in xs]
    counts = medical_counts([*HERBAL_TEXTS, *RECIPE_TEXTS, *OTHER_MEDICAL])
    characters = [c for c in counts if c in TABLES["T"] or c in TABLES["K"]]
    weights = [counts[c] for c in characters]
    herbs = herb_names()
    tests = [(f"zodiac labels × {name}", zodiac, not_zodiac, names) for name, names in CALENDAR.items()]
    tests.append(("plant, root and jar labels × 本草 herb names", plants, not_plants, herbs))
    out = ["## B  labels against the names their pictures suggest", "",
           f"Label lines with a readable syllable: zodiac {len(zodiac)}, plant/root/jar {len(plants)}, all others {len(not_plants)}.",
           "Score = mean over the names of the best-fitting label. Null 1: labels of other kinds, one per label with the same syllable count; null 2: invented names of the same lengths from the medical text's characters (by frequency), a character shared by half the names (月) kept.", "",
           "| test | labels | names | score | other labels | z | invented names | z |", "|---|---|---|---|---|---|---|---|"]
    shown = []
    for title, labels, others, names in tests:
        row, *_ = label_test(title, labels, others, names, characters, weights, rng)
        out.append(row)
        shown.append((title, best_label_pairs(labels, names)))
    out += [""]
    for title, pairs in shown:
        out += [f"### Best pairs: {title}", "", "| label EVA | glyphs | reading | name | fit | readings |", "|---|---|---|---|---|---|"]
        for score, name, words in pairs:
            eva, glyphs, reading = triple(list(words), GLYPH)
            out.append(f"| {eva} | {glyphs} | {reading} | {name} | {score:.2f} | {' · '.join(readings_of(c) for c in name)} |")
        out.append("")
    return out


def main():
    rng = random.Random(SEED)
    subjects()
    out = [f"# {__doc__.splitlines()[0]}", "", *topic_words(rng), *labels_section(rng)]
    OUT.write_text("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
