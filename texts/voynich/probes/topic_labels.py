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
--strict (coordinator 2026-12-23, after the power problem): each variety on its own, and ranks instead of raw similarity
(a word's rank among all characters; a name's best label fit ranked among all names of its length), with planted matches
written through our key at 30 % noise to show the score has power. Appends its section to topic_labels.out.
--inventory (coordinator 2026-12-23): is the pharma labels' syllable inventory that of the herb names, against other labels, running text
of the same pages and random medical words, per variety, with manuscript frequency and generic Chinese as baselines. Appends its section.
usage: PYTHONPATH=. python3 topic_labels.py [--strict | --inventory]   (writes topic_labels.out)"""
import random
import statistics
import sys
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
from voynich_corpus import stem_tokens, tokens

import numpy as np

SEED = 1
TOP_WORDS = 25  # enriched Voynich words per section
TOP_CHARACTERS = 40  # characters per Chinese subject
NULL_DRAWS = 200
LABEL_NULL_DRAWS = 200
SCRAMBLES = 20
INVENTED_DRAWS = 30
SHOWN_PAIRS = 10
OUT = Path(__file__).with_suffix(".out")
STRICT_FLAG, STRICT_HEADER = "--strict", "# strict: one variety at a time, ranks instead of raw similarity"
INVENTORY_FLAG, INVENTORY_HEADER = "--inventory", "# inventory: pharma label syllables against herb-name syllables"
SMOOTHING = .5
MIN_SYLLABLE = 30
INVENTORY_DRAWS = 200
RANDOM_SETS = 50
RANDOM_POOL = 6000  # most frequent medical bigrams the random word sets are drawn from
MIN_DRIVER_COUNT, SHOWN_DRIVERS, SHOWN_CHARACTERS = 3, 8, 8
POOL_CHARACTERS = 1500  # rank pool for single characters: the most frequent medical characters
POOL_NAMES = {2: 3000, 3: 1000}  # rank pools for longer names: the most frequent medical n-grams
PLANT_NOISE = .3
PLANTED_WORDS, PLANTED_LABELS = 8, 40
TOP_CHARACTERS_PER_WORD = 15  # 1 % of the character pool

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
    for t in stem_tokens():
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


# ---------------------------------------------------------------- strict: one variety at a time, ranks instead of raw similarity

class Variety:
    """similarity of every Voynich syllable to every character in one variety, and fits of syllable runs to names"""

    def __init__(self, v, inventory, characters):
        self.v, self.table = v, TABLES[v]
        self.syllables = list(inventory)
        self.weights = np.array([inventory[s] for s in self.syllables], float)
        self.syllable_id = {s: i for i, s in enumerate(self.syllables)}
        self.characters = [c for c in characters if self.table.get(c)]
        self.character_id = {c: i for i, c in enumerate(self.characters)}
        self.similar = np.array([[similarity(s, v, *plain(self.table[c], v)) for c in self.characters] for s in self.syllables], np.float32)

    def readable(self, name):
        return all(c in self.character_id for c in name)

    def ids(self, names):
        return np.array([[self.character_id[c] for c in n] for n in names], np.int32).reshape(len(names), -1)

    def fits(self, sounds, names):
        """a syllable run against equally long names (character id rows) at the best offset, as in fit()"""
        rows = self.similar[[self.syllable_id[s] for s in sounds if s in self.syllable_id]]
        k, m = len(rows), names.shape[1]
        if not k:
            return np.zeros(len(names), np.float32)
        if k >= m:
            return np.max([sum(rows[o + i, names[:, i]] for i in range(m)) / m for o in range(k - m + 1)], axis=0)
        return np.max([sum(rows[i, names[:, o + i]] for i in range(k)) / m for o in range(m - k + 1)], axis=0)

    def encoded(self, name, rng):
        """a name written through our key: each character as one of its best-fitting syllables, a share replaced by noise"""
        out = []
        for c in name:
            if rng.random() < PLANT_NOISE:
                out.append(rng.choices(self.syllables, self.weights)[0])
            else:
                column = self.similar[:, self.character_id[c]]
                out.append(self.syllables[rng.choice(np.flatnonzero(column == column.max()).tolist())])
        return tuple(out)


def percentile(values, pool):
    """share of the pool below each value, ties counted half"""
    pool = np.sort(pool)
    return (np.searchsorted(pool, values, "left") + np.searchsorted(pool, values, "right")) / 2 / len(pool)


def inventory():
    found = Counter()
    for t in tokens():
        found.update(syllables((t.word,)))
    return found


def medical_ngrams():
    runs = [run for n in [*HERBAL_TEXTS, *RECIPE_TEXTS, *OTHER_MEDICAL] for run in HAN.findall(body(TEXTS[n]))]
    counts = Counter(c for run in runs for c in run)
    grams = {m: Counter(run[i:i + m] for run in runs for i in range(len(run) - m + 1)) for m in POOL_NAMES}
    return counts, grams


class WordRanks:
    """A: each word's rank row over all characters, and its mean rank of a subject's characters"""

    def __init__(self, variety):
        self.variety = variety
        self.subject_ids = {s: [variety.character_id[c] for c in chars if c in variety.character_id] for s, chars in SUBJECTS.items()}
        self.cache = {}

    def subject_scores(self, sounds):
        """expected number of the subject's characters among the word's TOP_CHARACTERS best (ties broken at random)"""
        if sounds not in self.cache:
            rows = self.variety.similar[[self.variety.syllable_id[s] for s in sounds]]
            best = rows.max(axis=0)
            ordered = np.sort(best)
            greater = len(best) - np.searchsorted(ordered, best, "right")
            equal = np.searchsorted(ordered, best, "right") - np.searchsorted(ordered, best, "left")
            credit = np.clip((TOP_CHARACTERS_PER_WORD - greater) / equal, 0, 1)
            self.cache[sounds] = {s: float(credit[ids].sum()) for s, ids in self.subject_ids.items()}
        return self.cache[sounds]

    def excess(self, words, subject):
        fits = {s: statistics.mean(self.subject_scores(w)[s] for w in words) for s in SUBJECTS}
        return fits[subject] - statistics.mean(v for s, v in fits.items() if s != subject)


def z_of(real, nulls):
    spread = statistics.stdev(nulls)
    return (real - statistics.mean(nulls)) / spread if spread else float("nan")


def strict_topics(varieties, rng):
    by_page = pages()
    draws = []  # (row, real words, null word lists), shared by all varieties
    for row in ROWS:
        everyone, own_pages = pool(row, by_page)
        words = [syllables((w,)) for w in enriched(own_pages, [f for f in everyone if f not in own_pages], by_page)]
        nulls = []
        for _ in range(NULL_DRAWS):
            drawn = rng.sample(everyone, len(own_pages))
            nulls.append([syllables((w,)) for w in enriched(drawn, [f for f in everyone if f not in drawn], by_page)])
        draws.append((row, words, nulls))
    out = ["## A strict  section topic words, one variety at a time, rank among all characters", "",
           f"Each word scores the expected number of a subject's characters among its {TOP_CHARACTERS_PER_WORD} best-fitting characters of the variety (ties broken at random); "
           "a section scores its own subject minus the mean of the other subjects. Null: page draws as above.",
           f"Calibration: in each row {PLANTED_WORDS} of the {TOP_WORDS} enriched words replaced by characters of the own subject written through our key "
           f"in that variety with {PLANT_NOISE:.0%} noise (z planted).", "",
           "| section | " + " | ".join(f"{FUZZY_VARIETIES[v]} z | planted z" for v in varieties) + " |", "|---|" + "---|---|" * len(varieties)]
    totals = defaultdict(list)
    for row, words, nulls in draws:
        cells = []
        for v, variety in varieties.items():
            ranks = WordRanks(variety)
            null_scores = [ranks.excess(n, row[3]) for n in nulls]
            real = z_of(ranks.excess(words, row[3]), null_scores)
            own = [c for c in SUBJECTS[row[3]] if variety.readable(c)]
            planted = [variety.encoded(rng.choice(own), rng) for _ in range(PLANTED_WORDS)] + words[PLANTED_WORDS:]
            fake = z_of(ranks.excess(planted, row[3]), null_scores)
            totals[v].append(real)
            cells.append(f"{real:+.1f} | {fake:+.1f}")
        out.append(f"| {row[0]} | " + " | ".join(cells) + " |")
    out += ["| mean z | " + " | ".join(f"{statistics.mean(totals[v]):+.2f} | " for v in varieties) + "|", ""]
    return out


def name_pools(variety, names, grams):
    """per name length: the pool of names of that length (frequent medical n-grams, single characters, and the names themselves)"""
    pools = {}
    for m in sorted({len(n) for n in names}):
        common = variety.characters[:POOL_CHARACTERS] if m == 1 else [g for g, _ in grams[m].most_common(POOL_NAMES[m] * 3) if variety.readable(g)][:POOL_NAMES[m]]
        own = [n for n in names if len(n) == m]
        pool = list(dict.fromkeys([*own, *common]))
        pools[m] = (pool, [pool.index(n) for n in own])
    return pools


def label_matrix(variety, labels, pool):
    ids = variety.ids(pool)
    return np.array([variety.fits(sounds, ids) for sounds in labels], np.float32)


def scrambled_scores(variety, labels, pools, rng):
    """null 3: the same labels with their syllables shuffled across the group (inventory kept, names destroyed)"""
    flat, scores = [s for sounds in labels for s in sounds], []
    for _ in range(SCRAMBLES):
        rng.shuffle(flat)
        cut, start = [], 0
        for sounds in labels:
            cut.append(tuple(flat[start:start + len(sounds)]))
            start += len(sounds)
        scores.append(rank_score([(label_matrix(variety, cut, pool), own) for pool, own in pools.values()], list(range(len(cut)))))
    return scores


def rank_score(matrices, rows):
    """mean over the test names of the rank of their best label fit among all names of the same length"""
    scores = []
    for matrix, own in matrices:
        best = matrix[rows].max(axis=0)
        scores += percentile(best[own], best).tolist()
    return statistics.mean(scores)


def strict_labels(varieties, rng):
    groups = label_groups()
    group_sounds = {kind: [syllables(words) for *_, words in xs] for kind, xs in groups.items()}
    zodiac = [s for k in ZODIAC_KINDS for s in group_sounds[k]]
    plants = [s for k in PLANT_KINDS for s in group_sounds[k]]
    not_zodiac = [s for k, xs in group_sounds.items() if k not in ZODIAC_KINDS for s in xs]
    not_plants = [s for k, xs in group_sounds.items() if k not in PLANT_KINDS for s in xs]
    _, grams = medical_ngrams()
    herbs = herb_names()
    tests = [(f"zodiac × {name}", zodiac, not_zodiac, names) for name, names in CALENDAR.items()]
    tests.append(("plant/root/jar × 本草 herb names", plants, not_plants, herbs))
    out = ["## B strict  labels, one variety at a time, rank among all names of the same length", "",
           f"A name's best label fit is ranked among the best label fits of all names of its length (single characters: the {POOL_CHARACTERS} most frequent; "
           f"2 and 3 characters: the {POOL_NAMES[2]} and {POOL_NAMES[3]} most frequent medical n-grams). Score = mean rank of the test names (0.5 = chance). "
           f"z other: against labels of other kinds matched in syllable count; z scrambled: against the same labels with their syllables shuffled across the group ({SCRAMBLES} times).",
           f"Calibration: {PLANTED_LABELS} herb names written through our key in that variety with {PLANT_NOISE:.0%} noise replace {PLANTED_LABELS} root and jar labels; "
           "planted = their mean rank and the share in the top 5 %, z = the whole test with them.", ""]
    header = "| test | " + " | ".join(f"{FUZZY_VARIETIES[v]} rank | z other | z scrambled" for v in varieties) + " |"
    rows_out, calibration = [header, "|---|" + "---|---|---|" * len(varieties)], []
    for title, labels, others, names in tests:
        cells = []
        for v, variety in varieties.items():
            readable = [n for n in names if variety.readable(n)]
            pools = name_pools(variety, readable, grams)
            everything = labels + others
            matrices = [(label_matrix(variety, everything, pool), own) for pool, own in pools.values()]
            own_rows = list(range(len(labels)))
            by_length = defaultdict(list)
            for k, sounds in enumerate(others):
                by_length[len(sounds)].append(len(labels) + k)

            def matched():
                return [rng.choice(by_length[min(by_length, key=lambda m: (abs(m - len(s)), m))]) for s in labels]
            nulls = [rank_score(matrices, matched()) for _ in range(LABEL_NULL_DRAWS)]
            real = rank_score(matrices, own_rows)
            scrambled = scrambled_scores(variety, labels, pools, rng)
            cells.append(f"{real:.3f} | {z_of(real, nulls):+.1f} | {z_of(real, scrambled):+.1f}")
            if names is herbs:
                planted_names = rng.sample(readable, PLANTED_LABELS)
                planted = [variety.encoded(n, rng) for n in planted_names]
                kept = rng.sample(own_rows, len(labels) - PLANTED_LABELS)
                extra = [(label_matrix(variety, planted, pool), own) for pool, own in pools.values()]
                combined = [(np.vstack([m, e]), own) for (m, own), (e, _) in zip(matrices, extra)]
                rows = kept + list(range(len(everything), len(everything) + PLANTED_LABELS))
                fake = rank_score(combined, rows)
                pool, own = pools[2]
                best = combined[0][0][rows].max(axis=0)
                ranks = percentile(best, best)
                planted_ranks = [ranks[pool.index(n)] for n in planted_names]
                group = [labels[k] for k in kept] + planted
                calibration.append(f"| {FUZZY_VARIETIES[v]} | {statistics.mean(planted_ranks):.3f} | {np.mean(np.array(planted_ranks) >= .95):.0%} | "
                                   f"{fake:.3f} | {z_of(fake, nulls):+.1f} | {z_of(fake, scrambled_scores(variety, group, pools, rng)):+.1f} |")
        rows_out.append(f"| {title} | " + " | ".join(cells) + " |")
    out += rows_out + ["", "Calibration (plant/root/jar × herb names, planted names):", "",
                       "| variety | planted mean rank | planted in top 5 % | test score with planted | z other | z scrambled |", "|---|---|---|---|---|---|", *calibration, ""]
    return out


def varieties_for_strict():
    subjects()
    counts, _ = medical_ngrams()
    characters = [c for c, _ in counts.most_common()]
    extra = {c for names in [*CALENDAR.values(), herb_names(), *SUBJECTS.values()] for n in names for c in n}
    found = inventory()
    return {v: Variety(v, found, characters[:POOL_CHARACTERS] + sorted(extra - set(characters[:POOL_CHARACTERS]))) for v in FUZZY_VARIETIES}


def replace_section(header, lines):
    """topic_labels.out is a list of top-level '# ' blocks: replace the block with this header, or append it"""
    blocks, current = [], []
    for line in (OUT.read_text().splitlines() if OUT.exists() else []):
        if line.startswith("# ") and current:
            blocks.append(current)
            current = []
        current.append(line)
    if current:
        blocks.append(current)
    section = [header, "", *lines]
    blocks = [section if b[0] == header else b for b in blocks] + ([] if any(b[0] == header for b in blocks) else [section])
    OUT.write_text("\n".join("\n".join(b).rstrip("\n") for b in blocks) + "\n")
    print("\n".join(section))


def strict():
    rng = random.Random(SEED)
    varieties = varieties_for_strict()
    replace_section(STRICT_HEADER, [*strict_topics(varieties, rng), *strict_labels(varieties, rng)])


# ---------------------------------------------------------------- inventory: do pharma labels use the syllables herb names would give?

def jensen_shannon(p, q):
    m = (p + q) / 2
    return float((np.sum(p * np.log2(p / m)) + np.sum(q * np.log2(q / m))) / 2)


COMMON = None  # mask of the syllables compared: frequent in the manuscript and reachable from Chinese, set per variety


def adjusted(counts, baseline):
    """a syllable distribution divided by its baseline (manuscript frequency, or what generic Chinese gives), renormalised,
    over the common syllables only (a rare syllable's tiny baseline would blow up its smoothed share)"""
    counts, baseline = counts[COMMON], baseline[COMMON]
    p = (counts + SMOOTHING) / (counts + SMOOTHING).sum()
    b = baseline / baseline.sum()
    q = p / b
    return q / q.sum()


def syllable_counts(variety, groups):
    counts = np.zeros(len(variety.syllables))
    for sounds in groups:
        for s in sounds:
            counts[variety.syllable_id[s]] += 1
    return counts


def chinese_counts(variety, characters):
    """each character spread equally over the syllables that fit it best in this variety (our key read backwards)"""
    counts = np.zeros(len(variety.syllables))
    for c, n in characters.items():
        if c in variety.character_id:
            column = variety.similar[:, variety.character_id[c]]
            best = np.flatnonzero(column == column.max())
            counts[best] += n / len(best)
    return counts


def matched_groups(labels, candidates, rng):
    by_length = defaultdict(list)
    for sounds in candidates:
        by_length[len(sounds)].append(sounds)
    return [rng.choice(by_length[min(by_length, key=lambda m: (abs(m - len(s)), m))]) for s in labels]


def inventory_test(rng):
    varieties = varieties_for_strict()
    groups = label_groups()
    pharma = [x for k in PLANT_KINDS for x in groups[k]]
    pharma_sounds = [syllables(words) for *_, words in pharma]
    other_sounds = [syllables(words) for k, xs in groups.items() if k not in PLANT_KINDS for *_, words in xs]
    pharma_pages = {folio for folio, *_ in pharma}
    text_words = [syllables((t.word,)) for t in tokens() if t.locus == "P" and t.folio in pharma_pages]
    text_words = [w for w in text_words if w]
    manuscript = inventory()
    herbs = herb_names()
    counts, grams = medical_ngrams()
    eva_of = defaultdict(Counter)
    for *_, words in pharma:
        for w in words:
            for s in syllables((w,)):
                eva_of[s][w] += 1
    out = ["Labels on the pharma pages (root and jar labels, Lf Lc Lp) against the syllables the 本草 herb names give through our key read backwards "
           "(each character spread over its best-fitting syllables in the variety). Both sides are divided by their baseline before comparing: "
           "label syllables by their frequency in the whole manuscript, herb syllables by what all medical characters (by frequency) give. "
           f"Statistic: Jensen–Shannon divergence of the two adjusted distributions (smaller = closer), smoothing {SMOOTHING}.",
           f"z other labels / z running text: against {INVENTORY_DRAWS} sets of zodiac, star and other labels, and of words from the running text of the same pharma pages, "
           "one per label with the same syllable count (positive = the pharma labels are closer to the herb names). "
           f"z random words: the herb names against {RANDOM_SETS} sets of {len(herbs)} random two-character words of the medical corpus (herb names left out), "
           "with the same pharma labels (positive = herb names closer than random words); the last column does the same for all other labels, to see whether a herb advantage is specific to the pharma labels. "
           f"Only syllables seen at least {MIN_SYLLABLE} times in the manuscript and reachable from some character are compared.", "",
           "| variety | syllables compared | JSD pharma × herbs | z other labels | z running text | JSD with random words | z random words | z random words, other labels |", "|---|---|---|---|---|---|---|---|"]
    drivers_out = []
    global COMMON
    for v, variety in varieties.items():
        baseline = np.array([manuscript[s] for s in variety.syllables], float)
        generic = chinese_counts(variety, counts)
        COMMON = (baseline >= MIN_SYLLABLE) & (generic > 0)
        common_ids = np.flatnonzero(COMMON)
        herb_characters = Counter(c for n in herbs for c in n)
        herb_side = adjusted(chinese_counts(variety, herb_characters), generic)

        def closeness(label_groups_, chinese_side):
            return jensen_shannon(adjusted(syllable_counts(variety, label_groups_), baseline), chinese_side)
        real = closeness(pharma_sounds, herb_side)
        other_null = [closeness(matched_groups(pharma_sounds, other_sounds, rng), herb_side) for _ in range(INVENTORY_DRAWS)]
        text_null = [closeness(matched_groups(pharma_sounds, text_words, rng), herb_side) for _ in range(INVENTORY_DRAWS)]
        pool = [g for g, _ in grams[2].most_common(RANDOM_POOL) if variety.readable(g) and g not in set(herbs)]
        random_sides = [adjusted(chinese_counts(variety, Counter(c for n in rng.sample(pool, len(herbs)) for c in n)), generic) for _ in range(RANDOM_SETS)]
        random_side = [closeness(pharma_sounds, side) for side in random_sides]
        others_real = closeness(other_sounds, herb_side)
        others_random = [closeness(other_sounds, side) for side in random_sides]
        out.append(f"| {FUZZY_VARIETIES[v]} | {int(COMMON.sum())} | {real:.4f} | {-z_of(real, other_null):+.1f} | {-z_of(real, text_null):+.1f} | "
                   f"{statistics.mean(random_side):.4f} | {-z_of(real, random_side):+.1f} | {-z_of(others_real, others_random):+.1f} |")
        label_side = adjusted(syllable_counts(variety, pharma_sounds), baseline)
        n = len(label_side)
        label_count = syllable_counts(variety, pharma_sounds)[COMMON]
        scores = [(label_side[i] * n * herb_side[i] * n, i) for i in range(n) if label_side[i] * n > 1 and herb_side[i] * n > 1 and label_count[i] >= MIN_DRIVER_COUNT]
        rows = [f"**{FUZZY_VARIETIES[v]}**", "", "| our syllable | example EVA | glyphs | in pharma labels | label × | herb × | herb characters |", "|---|---|---|---|---|---|---|"]
        for _, i in sorted(scores, reverse=True)[:SHOWN_DRIVERS]:
            s = variety.syllables[common_ids[i]]
            word = eva_of[s].most_common(1)[0][0]
            eva, glyphs, reading = triple([word], GLYPH)
            mapped = [c for c, _ in herb_characters.most_common() if c in variety.character_id
                      and variety.similar[common_ids[i], variety.character_id[c]] == variety.similar[:, variety.character_id[c]].max()][:SHOWN_CHARACTERS]
            rows.append(f"| {s} | {eva} ({reading}) | {glyphs} | {int(label_count[i])} | {label_side[i] * n:.1f} | {herb_side[i] * n:.1f} | {''.join(mapped)} |")
        drivers_out += rows + [""]
    out += ["", "### Syllables that drive it: enriched both in the pharma labels (against the manuscript) and in the herb names (against generic Chinese)", "", *drivers_out]
    replace_section(INVENTORY_HEADER, out)


def main():
    if STRICT_FLAG in sys.argv:
        return strict()
    if INVENTORY_FLAG in sys.argv:
        return inventory_test(random.Random(SEED))
    rng = random.Random(SEED)
    subjects()
    out = [f"# {__doc__.splitlines()[0]}", "", *topic_words(rng), *labels_section(rng)]
    OUT.write_text("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
