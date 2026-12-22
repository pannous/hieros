#!/usr/bin/env python3
"""Search the Voynich text for a foreign name (default: the Mongol princess Kököchin, escorted by the Polos 1291–95)
under our phonetic key, with a chance control by invented names of the same shape.
--sets: the same search for word sets from the Polo lore (12-animal cycle, trade drugs, names and places, bath words);
each word is set against invented words of its own shape, and each set's good hits against the base rate of the
sections where the set should sit.
Words and runs of 2–3 adjacent words on one line are read as one segment string: consonant classes + V for vowels;
each EVA unit allows every class our key gives it (ch = TS or K, d = N or T, k = K or TS …).
Score = 1 − weighted edit distance / weight of the name (consonant 1, vowel 0.5, near classes cost 0.5)."""
import random
import sys
from collections import Counter, defaultdict

from calendar_names import EVA_AMBIGUOUS, eva_skeletons, name_skeletons, similarity
from read_aloud import UNITS, VARIANT_SIGNS, eva_to_unicode, shown
from voynich_corpus import tokens

SEED = 1
MAX_RUN = 3  # adjacent words joined
TOP = 18
RANDOM_NAMES = 60
GOOD_SCORE = 0.85  # "good match" threshold counted for every name
SECTIONS = {"B": "biological (women/baths)", "Z": "zodiac", "C": "cosmological", "A": "astronomical",
            "H": "herbal", "P": "pharmaceutical", "S": "stars/text", "T": "text"}
INTERESTING = {"B", "Z", "C", "A"}
V = "V"
VOWEL_UNITS = {"a", "e", "ee", "eee", "eo", "o", "i"}
UNIT_CLASSES = {"k": {"K", "TS"}, "t": {"T"}, "p": {"P"}, "f": {"P", "F"}, "ckh": {"K"}, "cth": {"T"}, "cph": {"P"},
                "cfh": {"P"}, "sh": {"S"}, "s": {"S"}, "iin": {"N"}, "in": {"N"}, "n": {"N"}, "m": {"M"}, "g": {"NG"},
                "dy": {"NG"}, "q": {"K"}, "ch": set(EVA_AMBIGUOUS["ch"]), "d": set(EVA_AMBIGUOUS["d"]),
                "l": {"L"}, "r": {"R"}}
NEAR = {frozenset(p) for p in (("S", "TS"), ("T", "TS"), ("K", "NG"), ("N", "NG"), ("N", "M"), ("P", "F"), ("L", "R"))}
VOWEL_COST, NEAR_COST = 0.5, 0.5
# name forms → segment strings (consonant classes and V); one string per form
NAMES = {"Kököchin / Cocachin / Kūkājīn / Kuòkuòzhēn": ("K", V, "K", V, "TS", V, "N"),
         "Cogatra (Polo)": ("K", V, "K", V, "T", "R", V)}
TARGET = NAMES["Kököchin / Cocachin / Kūkājīn / Kuòkuòzhēn"]
CONSONANT_POOL = ["K", "T", "P", "TS", "S", "N", "M", "L", "R"]
CONTROLS_PER_SHAPE = 24
WORKERS = 6
SIGNIFICANT = 0.95  # a word counts as a find when it beats this share of its controls
# spelled forms (one transliteration convention: kh = velar fricative, pinyin x written s) → classes; digraphs first
SPELLING = [("ng", "NG"), ("kh", "K"), ("gh", "K"), ("sh", "S"), ("ch", "TS"), ("zh", "TS"), ("ts", "TS"),
            ("k", "K"), ("q", "K"), ("g", "K"), ("c", "K"), ("t", "T"), ("d", "T"), ("p", "P"), ("b", "P"),
            ("f", "F"), ("v", "F"), ("s", "S"), ("j", "TS"), ("z", "TS"), ("m", "M"), ("n", "N"), ("l", "L"),
            ("r", "R"), ("h", ""), ("'", ""), ("w", V), ("y", V)] + [(v, V) for v in "aeiouöü"]
# set → (sections where it should sit, {gloss: spelled forms})
WORD_SETS = {
    "12-animal cycle (Uyghur Turkic / Mongol, the Yuan calendar)": ({"Z", "C", "A"}, {
        "mouse": ("sichqan", "qulughana"), "ox": ("ud", "üker"), "tiger": ("bars",), "hare": ("tabishghan", "taulai"),
        "dragon": ("lu", "luu"), "snake": ("yilan", "moghai"), "horse": ("yunt", "morin"), "sheep": ("qoy", "qonin"),
        "monkey": ("bichin", "bechin"), "hen": ("taqighu", "takiya"), "dog": ("it", "noqai"),
        "pig": ("tonguz", "ghaqai")}),
    "trade drugs (Persian/Arabic, Chinese)": ({"H", "P"}, {
        "rhubarb": ("ravand", "dahuang"), "musk": ("mushk", "shesiang"), "camphor": ("kafur", "longnao"),
        "ginger": ("zanjabil", "ganjiang"), "cinnamon": ("darchini", "rougui"), "galangal": ("khulanjan", "gaoliangjiang"),
        "cubeb": ("kababa",), "zedoary": ("zadwar", "ezhu"), "pepper": ("filfil", "hujiao"),
        "clove": ("qaranful", "dingsiang"), "sandalwood": ("sandal", "tansiang"), "aloeswood": ("'ud", "chensiang"),
        "borax": ("buraq", "pengsha"), "tutty": ("tutiya",)}),
    "names and places (Polo lore)": ({"Z", "C", "A", "B"}, {
        "Kublai": ("qubilai",), "Khanbaliq / Dadu": ("khanbaliq", "dadu"), "Quinsai / Hangzhou": ("kinsai", "hangzhou"),
        "Zaiton / Quanzhou": ("zaitun", "quanzhou"), "Tabriz": ("tabriz",), "Arghun": ("arghun",),
        "Ghazan": ("ghazan",), "Cathay": ("khitai", "catai"), "Manzi": ("manzi",), "Hormuz": ("hormuz",),
        "Venice": ("venezia",), "Polo": ("polo",), "Uladai": ("uladai",), "Coja": ("khoja",),
        "Cogatra": ("cogatra",)}),
    "bath words (Persian/Arabic, Chinese)": ({"B"}, {
        "bath": ("hammam", "garmaba"), "hot pool": ("khazina", "yuchi"), "bath attendant": ("dallak",),
        "soap": ("sabun", "feitsao"), "bath cloth": ("lung",), "hot spring": ("wenquan",),
        "bathhouse": ("tsaotang",), "to bathe": ("sitsao",)}),
}


def spelled_segments(spelled):
    """a transliterated word → name classes, vowel runs and doubled consonants collapsed"""
    out, i = [], 0
    while i < len(spelled):
        letters, segment = next((l, c) for l, c in SPELLING if spelled.startswith(l, i))
        i += len(letters)
        if segment and not (out and out[-1] == segment):
            out.append(segment)
    return tuple(out)


def unit_segments(units):
    """segment options per unit: final l/r and medial dy follow the key (open syllable, -n-)"""
    out = []
    for i, unit in enumerate(units):
        last = i == len(units) - 1
        if unit in VOWEL_UNITS or (unit == "y" and i > 0):
            out.append({V})
        elif unit == "y":
            out.append({"NG"})
        elif unit == "ch" and i > 0 and units[i - 1] in UNIT_CLASSES and units[i - 1] not in VOWEL_UNITS:
            continue  # aspiration of the consonant before it
        elif unit in ("l", "r") and last:
            out.append({UNIT_CLASSES[unit].copy().pop(), ""})  # loan consonant or bare length mark
        elif unit == "dy" and not last:
            out.append({"N"})
        else:
            out.append(UNIT_CLASSES.get(unit, {unit}))
    return out


def readings(run):
    """segment strings of a word run: the first word may carry the article o-/qo- or onset y-, read or dropped"""
    first, rest = run[0].translate(VARIANT_SIGNS), [w.translate(VARIANT_SIGNS) for w in run[1:]]
    firsts = {first}
    for prefix in ("qo", "o", "y"):
        if first.startswith(prefix) and len(first) > len(prefix) + 1:
            firsts.add(first[len(prefix):])
    return [tuple(s for w in [f, *rest] for s in unit_segments(UNITS.findall(w))) for f in firsts]


def cost(target, options):
    if "" in options:
        return 0.0 if target in options else min(VOWEL_COST if target == V else 1.0, 1.0)
    if target in options:
        return 0.0
    if target == V or V in options:
        return 1.0
    return NEAR_COST if any(frozenset((target, o)) in NEAR for o in options) else 1.0


def indel(segment):
    """cost of an extra/missing segment (a set of options or a name class)"""
    if isinstance(segment, set):
        return 0.0 if "" in segment else VOWEL_COST if V in segment else 1.0
    return VOWEL_COST if segment == V else 1.0


def distance(name, segments):
    previous = [0.0]
    for s in segments:
        previous.append(previous[-1] + indel(s))
    for c in name:
        row = [previous[0] + indel(c)]
        for j, s in enumerate(segments):
            row.append(min(previous[j] + cost(c, s), previous[j + 1] + indel(c), row[j] + indel(s)))
        previous = row
    return previous[-1]


def score(name, segments):
    return 1 - distance(name, segments) / sum(indel(c) for c in name)


def runs():
    """every word and every run of up to MAX_RUN adjacent words on one line, with where they occur"""
    lines = defaultdict(list)
    for t in tokens():
        lines[(t.folio, t.line)].append(t)
    where = defaultdict(list)
    for (folio, line), toks in lines.items():
        for i in range(len(toks)):
            for n in range(1, MAX_RUN + 1):
                if i + n <= len(toks):
                    where[tuple(t.word for t in toks[i:i + n])].append((folio, line, toks[i].I))
    return where


def best_scores(name, readings_by_run):
    """score of every run for one name (best reading); short-circuits runs whose length cannot reach GOOD_SCORE"""
    return {run: max(score(name, r) for r in rs) for run, rs in readings_by_run.items()
            if any(abs(len(r) - len(name)) <= 3 for r in rs)}


def summary(name, readings_by_run):
    scores = best_scores(name, readings_by_run)
    best = max(scores.values())
    return best, sum(s >= GOOD_SCORE for s in scores.values()), sum(s == 1.0 for s in scores.values()), scores


def invented(rng, pool, final=None):
    consonants = [rng.choice(pool) for _ in range(3)] + [final or rng.choice(pool)]
    return (consonants[0], V, consonants[1], V, consonants[2], V, consonants[3])


def same_shape(rng, pool, name):
    """invented word of the same consonant/vowel shape, keeping the final consonant (the -N control)"""
    last = len(name) - 1
    return tuple(c if c == V or (i == last and i > 0) else rng.choice(pool) for i, c in enumerate(name))


def shuffles():
    import itertools
    return sorted({(a, V, b, V, c, V, d) for a, b, c, d in itertools.permutations(("K", "K", "TS", "N"))})


def show_run(run, glyph):
    return (" ".join(run), " ".join("".join(glyph.get(c, c) for c in w) for w in run), " ".join(shown(w) for w in run))


def occurrence_share(where, runs_, sections):
    """share of occurrences of these runs that sit in the given sections"""
    places = [i for run in runs_ for *_, i in where[run]]
    return sum(i in sections for i in places) / max(len(places), 1), len(places)


_READINGS = {}


def _summary(name):
    best, good, exact, scores = summary(name, _READINGS)
    return name, best, good, exact, [run for run, sc in scores.items() if sc >= GOOD_SCORE]


def word_sets(where, readings_by_run, glyph, weighted):
    """every set: per word its good hits against same-shape controls; per set the section share of good hits"""
    import multiprocessing
    rng = random.Random(SEED)
    forms = {spelled_segments(f) for _, words in WORD_SETS.values() for fs in words.values() for f in fs}
    controls = {shape: [same_shape(rng, weighted, shape) for _ in range(CONTROLS_PER_SHAPE)] for shape in forms}
    _READINGS.update(readings_by_run)
    with multiprocessing.get_context("fork").Pool(WORKERS) as pool:
        result = {r[0]: r[1:] for r in pool.map(_summary, sorted(forms | {c for cs in controls.values() for c in cs}))}
    base = Counter(i for places in where.values() for *_, i in places)
    total = sum(base.values())
    finds = 0
    for label, (sections, words) in WORD_SETS.items():
        print(f"== {label}; expected sections {''.join(sorted(sections))}")
        print("gloss | form | classes | ≥0.85 hits | exact | share of controls beaten | best hit")
        hits = []
        for gloss, spelled_forms in words.items():
            for spelled in spelled_forms:
                shape = spelled_segments(spelled)
                best, good, exact, good_runs = result[shape]
                beaten = sum(good > result[c][1] for c in controls[shape]) / len(controls[shape])
                finds += beaten >= SIGNIFICANT
                hits += good_runs
                top = max(good_runs, key=lambda r: (len(where[r]), -len(r)), default=None)
                shown_top = " / ".join(show_run(top, glyph)) + f" ({len(where[top])}×)" if top else "—"
                print(f"  {gloss} | {spelled} | {'-'.join(shape)} | {good} | {exact} | {beaten:.2f}"
                      f"{' !' if beaten >= SIGNIFICANT else ''} | {shown_top}")
        share, n = occurrence_share(where, set(hits), sections)
        expected = sum(base[i] for i in sections) / total
        print(f"-- good hits in {''.join(sorted(sections))}: {share:.2f} of {n} occurrences; base rate {expected:.2f}\n")
    n_forms = sum(len(fs) for _, words in WORD_SETS.values() for fs in words.values())
    print(f"== words beating {SIGNIFICANT:.0%} of their controls: {finds} of {n_forms} forms "
          f"(chance ≈ {n_forms * (1 - SIGNIFICANT):.1f})")


def main():
    where = runs()
    readings_by_run = {run: readings(run) for run in where}
    glyph = eva_to_unicode()
    print(f"{len(where)} distinct words/runs (≤{MAX_RUN} adjacent words on a line)\n")
    frequency = Counter(c for rs in readings_by_run.values() for r in rs[:1] for s in r for c in s
                        if c in CONSONANT_POOL)
    weighted = [c for c, n in frequency.items() for _ in range(n // 1000 or 1)]
    if "--sets" in sys.argv:
        return word_sets(where, readings_by_run, glyph, weighted)
    for label, name in NAMES.items():
        best, good, exact, scores = summary(name, readings_by_run)
        print(f"== {label}  {'-'.join(name)}: best {best:.3f}, runs ≥{GOOD_SCORE}: {good}, exact: {exact}")
        ranked = sorted(scores, key=lambda r: (-scores[r], len(r), -len(where[r])))[:TOP]
        print("folio.line | sect | EVA | glyphs | reading | score | skeleton-sim")
        for run in ranked:
            eva, glyphs, reading = show_run(run, glyph)
            skel = similarity(name_skeletons("kokochin"), [s for w in run for s in eva_skeletons(w)])
            places = ", ".join(f"{f}.{ln}" for f, ln, _ in where[run][:4]) + ("…" if len(where[run]) > 4 else "")
            sections = "".join(sorted({i for *_, i in where[run]}))
            flag = " *" if set(sections) & INTERESTING else ""
            print(f"  {places} | {sections}{flag} | {eva} | {glyphs} | {reading} | {scores[run]:.3f} | {skel:.2f}")
        print()
    rng = random.Random(SEED)
    controls = {"shuffled Kököchin consonants": shuffles(),
                "invented, uniform consonants": [invented(rng, CONSONANT_POOL) for _ in range(RANDOM_NAMES)],
                "invented, corpus-frequency consonants": [invented(rng, weighted) for _ in range(RANDOM_NAMES)],
                "invented, corpus-frequency consonants, -N final like Kököchin":
                    [invented(rng, weighted, "N") for _ in range(RANDOM_NAMES)]}
    own = summary(TARGET, readings_by_run)
    print(f"== chance control: Kököchin best {own[0]:.3f}, ≥{GOOD_SCORE}: {own[1]}, exact: {own[2]}")
    for label, names in controls.items():
        results = [summary(n, readings_by_run)[:3] for n in names]
        bests, goods, exacts = zip(*results)
        print(f"-- {label} ({len(names)} names): best ≥ Kököchin's in {sum(b >= own[0] for b in bests)}/{len(names)}; "
              f"≥{GOOD_SCORE} count median {sorted(goods)[len(goods) // 2]}, Kököchin's count beaten/tied by "
              f"{sum(g >= own[1] for g in goods)}/{len(names)}; exact median {sorted(exacts)[len(exacts) // 2]}, "
              f"max {max(exacts)}")
        if label.startswith("shuffled"):
            for n, (b, g, e) in zip(names, results):
                print(f"     {'-'.join(n)}: best {b:.3f}, ≥{GOOD_SCORE} {g}, exact {e}")
    sys.stdout.flush()


if __name__ == "__main__":
    main()
