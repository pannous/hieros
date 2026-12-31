#!/usr/bin/env python3
"""Onset and coda shares of Chinese-sphere varieties against EVA, by sound class (the exact dialect is unknown, so
what all varieties share is the evidence; where they disagree, nothing follows).

Chinese side: the characters of 西遊記 (data/pg23962.txt) read in Mandarin, Cantonese, Sino-Korean, Sino-Vietnamese
and Tang Late Middle Chinese (Unihan), each syllable split into an onset class and a coda class.
EVA side: words of ZL 3b with a prefix (qo/o) stripped (y- is the onset ŋ-); the first sign is the onset, the ending the coda, both
classed by the candidate mapping below (beliefs.md, 2026-12-21).

Classes: P p/b · T t/d · K k/g · F f/v · M · N · NG · L · R r/ʐ · TS affricates · S sibilants · H h/x · 0 zero."""
import random
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

from voynich_corpus import tokens
from entropy_languages import CHINESE, HAN, han, unihan
from read_aloud import is_foreign

SAMPLE_CHARACTERS = 200_000
# sounds the script does not tell apart: the Chinese class on the left is counted as the one on the right
MERGED_CLASSES = {"H": "K", "M": "N"}  # k ≈ h: Mandarin h is velar [x]; d 󿐉 = n/m (user 2026-12-21)
ONSET_CLASSES = [c for c in ["P", "T", "K", "F", "M", "N", "NG", "L", "R", "TS", "S", "H", "0"] if c not in MERGED_CLASSES]
CODA_CLASSES = ["open", "N", "NG", "M", "P", "T/L/R", "K"]
SEARCH_ROUNDS = 50
EVA_VOWELS = "oaei"
APICAL_ONSETS = {"TS", "S", "R"}  # Mandarin zi ci si zhi chi shi ri: syllabic consonant, no vowel
NUCLEUS_CODAS = ["NG", "N", "M", "T/L/R", "y", "open"]
NUCLEI_SHOWN = 7
CODA_GROUPS = {"NG": "NG", "N": "N", "M": "M"}  # the matched codas; every other ending is pooled as 'other'
CODA_GROUP_NAMES = ["NG", "N", "M", "other"]
EVA_VOWEL_MIN_SHARE = 0.01
NULL_ROUNDS = 5
STRAY_CONSONANTS = "bcdfghjklmnpqrstvxzʰ'"  # left in a nucleus by an onset list that missed a spelling
PINYIN_ZERO_ONSET = [("yu", "ü"), ("yi", "i"), ("y", "i"), ("wu", "u"), ("w", "u")]
# broad vowel class of a nucleus spelling in any variety: first matching rule wins
VOWEL_CLASS_RULES = [(r"^∅$", "∅"), (r"ɿ", "apical"), (r"[aɑæâăɐ].*[iy]$", "ai"), (r"[aɑæâăɐ].*[uo]$", "au"),
                     (r"[aɑæâăɐ]", "a"), (r"(eo|ə|ơ|ʌ|eu)", "ə"), (r"[eɛê]", "e"), (r"[oôɔœ]", "o"),
                     (r"[uưüʉ]", "u"), (r"[iy]", "i")]
RHYME_CODAS = ["NG", "N"]
CODA_SPELLING = {"NG": "ng", "N": "n"}
RHYME_VOWELS = {"a": "a", "ai": "a", "au": "a", "ə": "e", "e": "e", "o": "o", "u": "o", "i": "i"}
GLIDE_RHYMES = [(r"^[uwo].*[aɑâăæ]", "ua"), (r"^[iyj].*[aɑâăæɛê]", "ia")]  # glide + a (Vietnamese iê = ia)
RHYME_ORDER = ["ua", "ia", "a", "e", "o", "i"]
RHYME_VARIETIES = ["Mandarin", "Cantonese", "Sino-Vietnamese", "Tang (Late MC)"]  # the four whose vowel map beat the null
RHYME_MIN_TOKENS = 10
HANGUL_VOWELS = "a ae ya yae eo e yeo ye o wa wae oe yo u wo we wi yu eu ui i".split()
TONE_MARKS = {"\u0300", "\u0301", "\u0303", "\u0309", "\u0323", "\u0304", "\u030c"}

# candidate EVA mapping: onset = first sign after the prefix, coda = word ending
EVA_PREFIX = re.compile(r"^(qo|q|o)")
EVA_ONSETS = [("y", "NG"), ("ckh", "K"), ("cth", "T"), ("cph|cfh", "P"), ("ch", "TS"), ("sh", "S"), ("s", "S"), ("k", "K"), ("t", "T"), ("p", "P"),
              ("f", "F"), ("d", "N"), ("l", "L"), ("r", "R"), ("", "0")]
EVA_CODAS = [("dy", "NG"), ("g", "NG"), ("in", "N"), ("m", "M"), ("l", "T/L/R"), ("r", "T/L/R"), ("", "open")]

# per variety: (onset spellings longest first, class), (coda spellings, class)
MANDARIN = ([("zh", "TS"), ("ch", "TS"), ("sh", "S"), ("b", "P"), ("p", "P"), ("m", "M"), ("f", "F"), ("d", "T"),
             ("t", "T"), ("n", "N"), ("l", "L"), ("g", "K"), ("k", "K"), ("h", "H"), ("j", "TS"), ("q", "TS"),
             ("x", "S"), ("r", "R"), ("z", "TS"), ("c", "TS"), ("s", "S")],
            [("ng", "NG"), ("n", "N"), ("r", "T/L/R")])
CANTONESE = ([("gw", "K"), ("kw", "K"), ("ng", "NG"), ("b", "P"), ("p", "P"), ("m", "M"), ("f", "F"), ("d", "T"),
              ("t", "T"), ("n", "N"), ("l", "L"), ("g", "K"), ("k", "K"), ("h", "H"), ("z", "TS"), ("c", "TS"),
              ("s", "S")],
             [("ng", "NG"), ("n", "N"), ("m", "M"), ("p", "P"), ("t", "T/L/R"), ("k", "K")])
VIETNAMESE = ([("ngh", "NG"), ("ng", "NG"), ("nh", "N"), ("ph", "F"), ("th", "T"), ("tr", "TS"), ("ch", "TS"),
               ("gh", "K"), ("gi", "TS"), ("kh", "H"), ("qu", "K"), ("b", "P"), ("c", "K"), ("đ", "T"), ("d", "TS"),
               ("g", "K"), ("h", "H"), ("k", "K"), ("l", "L"), ("m", "M"), ("n", "N"), ("p", "P"), ("r", "R"),
               ("s", "S"), ("t", "T"), ("v", "F"), ("x", "S")],
              [("ng", "NG"), ("nh", "NG"), ("n", "N"), ("m", "M"), ("ch", "K"), ("c", "K"), ("t", "T/L/R"),
               ("p", "P")])
TANG = ([("tsh", "TS"), ("ts", "TS"), ("tj", "TS"), ("dz", "TS"), ("ch", "TS"), ("ng", "NG"), ("nj", "N"),
         ("shr", "S"), ("sh", "S"), ("ph", "P"), ("bh", "P"), ("th", "T"), ("dh", "T"), ("kh", "K"), ("gh", "K"),
         ("q", "0"), ("b", "P"), ("p", "P"), ("d", "T"), ("t", "T"), ("g", "K"), ("k", "K"), ("m", "M"), ("n", "N"),
         ("l", "L"), ("r", "R"), ("s", "S"), ("z", "S"), ("j", "TS"), ("c", "TS"), ("h", "H"), ("x", "H"),
         ("f", "F"), ("v", "F")],
        [("ng", "NG"), ("n", "N"), ("m", "M"), ("p", "P"), ("t", "T/L/R"), ("k", "K")])
HANGUL_ONSETS = "K K N T T L M P P S S 0 TS TS TS K T P H".split()
HANGUL_CODAS = {1: "K", 4: "N", 8: "T/L/R", 16: "M", 17: "P", 21: "NG"}


def strip_tones(text):
    return unicodedata.normalize("NFC", "".join(c for c in unicodedata.normalize("NFD", text) if c not in TONE_MARKS))


def parts(reading, scheme):
    """(onset class, nucleus spelling, coda class) of one romanized syllable"""
    onsets, codas = scheme
    onset, cut = next(((c, len(sp)) for sp, c in onsets if reading.startswith(sp)), ("0", 0))
    coda, end = next(((c, len(sp)) for sp, c in codas if reading.endswith(sp) and len(reading) - len(sp) >= cut),
                     ("open", 0))
    return onset, reading[cut:len(reading) - end].lstrip(STRAY_CONSONANTS), coda


def hangul(reading):
    index = ord(reading[0]) - 0xAC00
    if not 0 <= index < 11172:
        return None
    return HANGUL_ONSETS[index // 588], HANGUL_VOWELS[index % 588 // 28], HANGUL_CODAS.get(index % 28, "open")


def mandarin(reading):
    reading = strip_tones(reading)
    for spelling, sound in PINYIN_ZERO_ONSET:
        if reading.startswith(spelling):
            reading = sound + reading[len(spelling):]
            break
    onset, nucleus, coda = parts(reading, MANDARIN)
    return onset, "ɿ" if nucleus == "i" and onset in APICAL_ONSETS else nucleus, coda


# per variety: (name, Unihan field, reading → (onset class, nucleus spelling, coda class))
VARIETIES = [
    ("Mandarin", "kMandarin", mandarin),
    ("Cantonese", "kCantonese", lambda r: parts(re.sub(r"\d", "", r), CANTONESE)),
    ("Sino-Korean", "kHangul", hangul),
    ("Sino-Vietnamese", "kVietnamese", lambda r: parts(strip_tones(r), VIETNAMESE)),
    ("Tang (Late MC)", "kTang", lambda r: parts(strip_tones(r.lstrip("*")), TANG)),
]


def variety(text, field, parse):
    """onset counts, coda counts and (nucleus, coda) counts of a text read in one variety"""
    readings = unihan(field)
    onsets, codas, syllables = Counter(), Counter(), Counter()
    for character in text:
        if character in readings and (classes := parse(readings[character])):
            onset, nucleus, coda = classes
            onsets[MERGED_CLASSES.get(onset, onset)] += 1
            codas[coda] += 1
            syllables[(MERGED_CLASSES.get(onset, onset), nucleus or "∅", coda)] += 1
    return onsets, codas, syllables


def eva(skip_foreign=False):
    """onset and coda counts of EVA words. skip_foreign drops words of three or more syllables (read_aloud.is_foreign);
    tested 2026-12-21: it does not bring EVA closer (onset 0.171 → 0.176, coda 0.259 → 0.275), so the default keeps them"""
    onsets, codas = Counter(), Counter()
    for t in tokens():
        if skip_foreign and is_foreign(t.word):
            continue
        rest = EVA_PREFIX.sub("", t.word)
        onsets[next(c for spelling, c in EVA_ONSETS if re.match(spelling, rest))] += 1
        codas[next(c for spelling, c in EVA_CODAS if t.word.endswith(spelling))] += 1
    return onsets, codas


def shares(counter, classes):
    total = sum(counter.values()) or 1
    return [counter[c] / total for c in classes]


def table(title, classes, rows):
    print(f"\n## {title} (% of syllables / words); last column: distance to EVA (half L1, 0 = same, 1 = disjoint)")
    print(f"  {'':22}" + "".join(f"{c:>7}" for c in classes) + "   dist")
    reference = rows[0][1]
    for name, values in rows:
        distance = sum(abs(a - b) for a, b in zip(values, reference)) / 2
        print(f"  {name:22}" + "".join(f"{100 * v:7.1f}" for v in values) + f"   {distance:.2f}")


def eva_onset_signs():
    signs = Counter()
    for t in tokens():
        rest = EVA_PREFIX.sub("", t.word)
        signs[next((spelling.split("|")[0] if "|" in spelling else spelling) or "zero"
                   for spelling, _ in EVA_ONSETS if re.match(spelling, rest))] += 1
    return signs


def best_onset_map(target, rounds=SEARCH_ROUNDS):
    """many-to-one assignment of EVA onset signs to sound classes that best matches the target shares (local search
    from the candidate map). Free choices are many, so a better fit is a hint, not evidence."""
    signs = eva_onset_signs()
    total = sum(signs.values())
    names = list(signs)
    start = {spelling.split("|")[0] if "|" in spelling else (spelling or "zero"): c for spelling, c in EVA_ONSETS}
    mapping = {n: start[n] for n in names}

    def distance(m):
        got = Counter()
        for n in names:
            got[m[n]] += signs[n] / total
        return sum(abs(got[c] - t) for c, t in zip(ONSET_CLASSES, target)) / 2

    best = distance(mapping)
    improved = True
    while improved and rounds:
        improved, rounds = False, rounds - 1
        for n in names:
            for c in ONSET_CLASSES:
                trial = {**mapping, n: c}
                if (d := distance(trial)) < best - 1e-9:
                    mapping, best, improved = trial, d, True
    print(f"\n## best many-to-one EVA onset map against the cluster mean: distance {distance({n: start[n] for n in names}):.2f} → {best:.2f}")
    for n in sorted(names, key=lambda n: -signs[n]):
        change = "" if mapping[n] == start[n] else f"   (candidate {start[n]})"
        print(f"  {n:5} {100 * signs[n] / total:5.1f} %  → {mapping[n]}{change}")


def eva_syllable(word):
    """(onset class, nucleus, coda class, coda spelling) of a one-syllable EVA word, else None.
    Final y is kept apart as coda 'y' (ŋ or open)."""
    rest = EVA_PREFIX.sub("", word)
    onset, onset_class = next((re.match(sp, rest), c) for sp, c in EVA_ONSETS if re.match(sp, rest))
    rest = rest[onset.end():]
    coda, spelling = next((c, sp) for sp, c in EVA_CODAS if rest.endswith(sp))
    nucleus = rest[:len(rest) - len(spelling)]
    if coda == "open" and nucleus.endswith("y"):
        coda, spelling, nucleus = "y", "y", nucleus[:-1]
    if coda == "N":  # the i strokes before n belong to the coda spelling: n, in, iin, iiin
        strokes = len(nucleus) - len(nucleus.rstrip("i"))
        nucleus, spelling = nucleus.rstrip("i"), "i" * strokes + spelling
    return (onset_class, nucleus or "∅", coda, spelling) if set(nucleus) <= set(EVA_VOWELS) else None


def vowel_coda(counts):
    """(nucleus, coda) counts from (onset, nucleus, coda) counts"""
    out = Counter()
    for (_, nucleus, coda), n in counts.items():
        out[(nucleus, coda)] += n
    return out


def onset_profile(counts, keep):
    """onset class shares among the syllables that keep() selects"""
    out = Counter()
    for (o, *rest), n in counts.items():
        if keep(rest):
            out[o] += n
    total = sum(out.values()) or 1
    return {o: out[o] / total for o in ONSET_CLASSES}, sum(out.values())


def rhyme(nucleus, coda):
    """broad rhyme label such as uang, ian, eng of a Chinese nucleus before a nasal coda"""
    vowel = next((r for pattern, r in GLIDE_RHYMES if re.search(pattern, nucleus)), None)
    vowel = vowel or RHYME_VOWELS.get(vowel_class(nucleus))
    return vowel and vowel + CODA_SPELLING[coda]


def deviation(profile, mean):
    return {o: profile[o] - mean[o] for o in ONSET_CLASSES}


def cosine(a, b):
    dot = sum(a[o] * b[o] for o in ONSET_CLASSES)
    norm = (sum(v * v for v in a.values()) * sum(v * v for v in b.values())) ** 0.5
    return dot / norm if norm else 0.0


def coda_rhymes(eva_counts, by_variety, coda):
    """The EVA spellings of one nasal coda (vowel + ending): which Chinese rhyme (ang/uang/iang/eng/ong/ing, or the
    -n set) follows the same onsets? Both sides as deviation from their own coda average, cosine (+1 same leaning),
    averaged over the varieties that fit. Glide rhymes (u-, i-) are invisible in Cantonese (folded into gw-/kw-)."""
    rhymes = [r + CODA_SPELLING[coda] for r in RHYME_ORDER]
    def has(rest):
        return rest[1] == coda
    eva_mean, eva_total = onset_profile(eva_counts, has)
    chinese = {}
    for name in RHYME_VARIETIES:
        mean, _ = onset_profile(by_variety[name], has)
        chinese[name] = {r: deviation(onset_profile(by_variety[name], lambda rest, r=r: has(rest)
                                                    and rhyme(rest[0], coda) == r)[0], mean) for r in rhymes}
    print(f"\n## EVA spellings of -{CODA_SPELLING[coda]} against Chinese rhymes: onset leaning, cosine "
          f"({', '.join(RHYME_VARIETIES)})")
    print("  " + f"{'EVA':10}{'share':>7}" + "".join(f"{r:>7}" for r in rhymes) + "   best")
    variants = Counter()
    for (o, v, c, sp), n in eva_counts.items():
        if c == coda:
            variants[(v, sp)] += n
    for (v, sp), n in variants.most_common():
        if n < RHYME_MIN_TOKENS:
            continue
        lean = deviation(onset_profile(eva_counts, lambda rest: (rest[0], rest[1], rest[2]) == (v, coda, sp))[0], eva_mean)
        score = {r: sum(cosine(lean, chinese[name][r]) for name in RHYME_VARIETIES) / len(RHYME_VARIETIES) for r in rhymes}
        print(f"  {v + sp:10}{100 * n / eva_total:6.1f}%" + "".join(f"{score[r]:7.2f}" for r in rhymes)
              + f"   {max(score, key=score.get)}")
    for name in RHYME_VARIETIES:
        shares_ = Counter()
        for (o, v, c), n in by_variety[name].items():
            if c == coda and (r := rhyme(v, coda)):
                shares_[r] += n
        total = sum(shares_.values()) or 1
        print(f"  {name:16} rhyme shares: " + "  ".join(f"{r} {100 * shares_[r] / total:.0f}%" for r in rhymes))


def nuclei(by_source):
    """which vowel stands before which coda (shares within each coda)"""
    by_source = {name: vowel_coda(counts) for name, counts in by_source.items()}
    for coda in NUCLEUS_CODAS:
        print(f"\n## vowel before coda {coda} (% of syllables with that coda, top {NUCLEI_SHOWN})")
        for name, counts in by_source.items():
            total = sum(n for (_, c), n in counts.items() if c == coda) or 1
            top = sorted(((n, v) for (v, c), n in counts.items() if c == coda), reverse=True)[:NUCLEI_SHOWN]
            share = 100 * total / sum(counts.values())
            print(f"  {name:16} ({share:4.1f} % of syllables) " + "  ".join(f"{v} {100 * n / total:.0f}" for n, v in top))


def joint(counts, label=lambda v: v):
    """(vowel label, coda group) shares"""
    out, total = Counter(), sum(counts.values())
    for (v, c), n in counts.items():
        out[(label(v), CODA_GROUPS.get(c, "other"))] += n / total
    return out


def half_l1(a, b):
    return sum(abs(a[k] - b[k]) for k in a.keys() | b.keys()) / 2


def best_vowel_map(eva_joint, chinese):
    """many-to-one map Chinese nucleus → EVA vowel sign whose pooled (vowel, coda) shares come closest to EVA's
    (local search from each nucleus's nearest sign by coda profile). Returns distance and map."""
    signs = sorted({v for v, _ in eva_joint})
    nuclei_ = sorted({v for v, _ in chinese})
    def profile(j, v):
        return {c: j[(v, c)] / (sum(j[(v, g)] for g in CODA_GROUP_NAMES) or 1) for c in CODA_GROUP_NAMES}
    pooled = joint(chinese)
    mapping = {n: min(signs, key=lambda s: half_l1(profile(pooled, n), profile(eva_joint, s))) for n in nuclei_}
    def distance(m):
        return half_l1(joint(chinese, lambda v: m[v]), eva_joint)
    best, improved, rounds = distance(mapping), True, SEARCH_ROUNDS
    while improved and rounds:
        improved, rounds = False, rounds - 1
        for n in nuclei_:
            for sign in signs:
                trial = {**mapping, n: sign}
                if (d := distance(trial)) < best - 1e-9:
                    mapping, best, improved = trial, d, True
    return best, mapping


def shuffled_codas(counts, seed):
    """same nucleus and coda totals, pairing broken: the null for the vowel map"""
    rng = random.Random(seed)
    nuclei_ = [v for (v, _), n in counts.items() for _ in range(n)]
    codas = [c for (_, c), n in counts.items() for _ in range(n)]
    rng.shuffle(codas)
    return Counter(zip(nuclei_, codas))


def vowel_maps(eva_counts, by_variety):
    """the systematic vowel matching: per variety, which Chinese vowels land on which EVA vowel sign"""
    eva_vc = vowel_coda(eva_counts)
    frequent = {v for (v, _), n in eva_vc.items() if n / sum(eva_vc.values()) >= EVA_VOWEL_MIN_SHARE}
    eva_joint = joint(eva_vc, lambda v: v if v in frequent else "other")
    print("\n## systematic vowel map: Chinese nucleus → EVA vowel sign, fitting (vowel, coda) shares; codas grouped "
          f"{CODA_GROUP_NAMES}; null = same search with codas shuffled against vowels")
    votes = defaultdict(Counter)
    eva_counts = vowel_coda(eva_counts)
    for name, counts in by_variety.items():
        counts = vowel_coda(counts)
        distance, mapping = best_vowel_map(eva_joint, counts)
        nulls = sorted(best_vowel_map(eva_joint, shuffled_codas(counts, seed))[0] for seed in range(NULL_ROUNDS))
        print(f"\n  {name}: distance {distance:.3f} (null {nulls[0]:.3f}–{nulls[-1]:.3f})")
        total = sum(counts.values())
        weight = Counter()
        for (v, _), n in counts.items():
            weight[v] += n / total
        for sign in sorted(set(mapping.values()), key=lambda g: -sum(weight[n] for n in mapping if mapping[n] == g)):
            members = sorted((n for n in mapping if mapping[n] == sign), key=lambda n: -weight[n])
            print(f"    {sign:6} ← " + ", ".join(f"{n} {100 * weight[n]:.1f}" for n in members if weight[n] >= 0.005))
            for n in members:
                if distance < nulls[0]:
                    votes[sign][vowel_class(n)] += weight[n]
    print("\n## consensus over the varieties that beat their null: broad vowel classes per EVA sign (summed shares)")
    for sign, classes in sorted(votes.items(), key=lambda kv: -sum(kv[1].values())):
        total = sum(classes.values())
        print(f"  {sign:6} " + "  ".join(f"{c} {100 * n / total:.0f}%" for c, n in classes.most_common(4)))


def vowel_class(nucleus):
    return next(c for pattern, c in VOWEL_CLASS_RULES if re.search(pattern, nucleus))


NASAL_RHYMES = {"-ang": "[aɑæɐʌ]ŋ$", "-ong -ung": "[oɔuʊ]ŋ$", "-eng -ing": "[eɛəiɪyɨ]ŋ$", "all -ng": "ŋ$", "-an": "[aɑæɐʌ]n$", "other -n": "[^aɑæɐʌ]n$", "-m": "m$"}
CORE_VARIETIES = {"K": "Hakka", "C": "Cantonese", "D": "Dunhuang", "T": "Tang", "N": "Min", "W": "Wu"}
VOYNICH_NASALS = {"-ady": "ady$", "-edy": "(?<!e)edy$", "-eedy": "ee+dy$", "-ody": "ody$", "-chdy, -kdy": "[^eoa]dy$", "-aiin": "aii+n$", "-ain": "ain$", "-m": "m$"}


def medical_sounds():
    """readings, and character counts of the medical books only: in the novel 西遊記 the hero's name 行者 alone would decide the rhyme of 行"""
    from freq_candidates import setup  # loads every dialect table, so only for this option
    from sequence_fit import DEFAULT_GENRE, genre_text
    return setup()[1], Counter("".join(HAN.findall(genre_text(DEFAULT_GENRE))))


def nasal_rhymes():
    """share of each nasal rhyme among the syllables of the old Chinese texts, by variety, beside the Voynich endings: where is -ang?"""
    sounds, old = medical_sounds()
    out = ["nasal rhymes, % of all syllables in the medical books", f"  {'':12}" + "".join(f"{r:>11}" for r in NASAL_RHYMES)]
    for v, name in CORE_VARIETIES.items():
        known = {c: sounds[c][v][0] for c in old if v in sounds.get(c, {})}
        total = sum(old[c] for c in known)
        out.append(f"  {name:12}" + "".join(f"{100 * sum(old[c] for c, s in known.items() if re.search(p, s)) / total:11.1f}" for p in NASAL_RHYMES.values()))
    words = [t.word for t in tokens() if t.locus_type[0] == "P" and t.word.isalpha()]
    return out + ["", "Voynich endings, % of all words: " + ", ".join(f"{name} {100 * sum(bool(re.search(p, w)) for w in words) / len(words):.1f}" for name, p in VOYNICH_NASALS.items())]


FIRST_CLASSES = ("K", "Kh", "T", "Th", "H", "S", "N", "L", "P", "none")
CHINESE_FIRST = (("tsh|tʂh|tɕh|ch", "H"), ("kh", "Kh"), ("th", "Th"), ("ts|tʂ|tɕ|dz|dʐ|dʑ|k|g|ɟ", "K"), ("t|d|ɖ", "T"), ("h|x|ɣ|ɦ", "H"), ("s|ʂ|ɕ|z|ʑ|ʐ", "S"), ("n|m|ŋ|ɲ|ɳ", "N"), ("l|r|ɾ|ʀ", "L"), ("p|b|f|v", "P"))
EVA_FIRST = (("ckh", "Kh"), ("cth", "Th"), ("cph|cfh", "P"), ("ch", "H"), ("sh", "S"), ("k", "K"), ("t", "T"), ("p|f", "P"), ("d", "N"), ("l|r", "L"), ("s", "S"))
EVA_ENDING = re.compile(r"(.*?)(e*d?y|e*o?dy|a[iy]*[nrlm]|e*o[lr]?|e*)")
NG_SPELLINGS = ("-edy", "-eedy", "-ody")
NG_JOINED = {"-edy -eedy": "e+dy$", "-edy -ody": "(?<!e)edy$|ody$", "all three": "[eo]dy$"}  # the spellings taken as one rhyme
MIN_TABLES = {"Zhangzhou 1604": "1604马尼拉漳州2026-06-22.tsv", "Zhangzhou": "漳州2026-11-13.tsv", "Amoy 1883": "1883厦门（英厦辞典）2025-10-15.tsv", "Amoy": "厦门2026-10-4.tsv",
              "Quanzhou": "泉州2026-10-23.tsv", "Chaozhou": "方言调查字表（潮州）3.2.0.tsv", "Jieyang": "揭阳2025-7-15.tsv", "Haikou": "海口2026-12-14.tsv",
              "Putian": "莆田话同音字表2026-3-25.tsv", "Fuzhou": "福州话同音字表2025-5-21.tsv", "Fuqing": "福清2026-7-7.tsv", "Jian'ou": "建瓯话同音字表2026-9-18.tsv"}
RHYME_LEAST = .01      # share of all syllables a rhyme needs
RHYME_ROUNDS = 1000


def min_sounds():
    """name → character → reading for every Min table, and the character counts of the medical books"""
    from chinese_varieties import readings
    from freq_candidates import plain
    old = medical_sounds()[1]
    tables = {name: readings(table) for name, table in MIN_TABLES.items()}
    return {name: {c: plain(table[c].replace("ng", "ŋ"), "N")[0] for c in old if table.get(c)} for name, table in tables.items()}, old


def core_sounds():
    sounds, old = medical_sounds()
    return {name: {c: sounds[c][v][0] for c in old if v in sounds.get(c, {})} for v, name in CORE_VARIETIES.items()}, old


def ng_onsets(readings_of=core_sounds, spellings=NG_SPELLINGS):
    """which first sounds stand before -edy, -eedy, -ody, and before which Chinese -ng rhyme do the same ones stand? likeness of the leanings (+1 = the same), and how often as many characters picked at random are as like"""
    varieties, old = readings_of()
    patterns = {n: (VOYNICH_NASALS | NG_JOINED)[n] for n in spellings}
    rng = random.Random(1)
    endings, every = {n: Counter() for n in spellings}, Counter()
    for t in tokens():
        if t.locus_type[0] == "P" and t.word.isalpha():
            stem = EVA_ENDING.fullmatch(t.word)[1]
            first = next((c for sign, c in EVA_FIRST if re.search(f"({sign})$", stem)), "none")
            every[first] += 1
            for n, pattern in patterns.items():
                if re.search(pattern, t.word):
                    endings[n][first] += 1

    def lean(part, whole):
        return [part[c] / part.total() - whole[c] / whole.total() for c in FIRST_CLASSES]

    def alike(a, b):
        return sum(x * y for x, y in zip(a, b)) / (sum(x * x for x in a) * sum(y * y for y in b)) ** .5
    wanted = {n: lean(c, every) for n, c in endings.items()}
    out = ["", "first sounds before the -ng endings, %", "  " + " " * 10 + "".join(f"{c:>6}" for c in FIRST_CLASSES)]
    out += [f"  {n:10}" + "".join(f"{100 * c[k] / c.total():6.0f}" for k in FIRST_CLASSES) for n, c in {**endings, "all": every}.items()]
    out += ["", "likeness to the first sounds of each Chinese rhyme (chance); last: the same without its most frequent character", f"  {'':18}{'share %':>8}" + "".join(f"{n:>15}" for n in spellings)]
    for name, known in varieties.items():
        first = {c: next((k for sign, k in CHINESE_FIRST if re.match(sign, s)), "none") for c, s in known.items()}
        whole, rhymes = Counter(), defaultdict(list)
        for c, s in known.items():
            whole[first[c]] += old[c]
            if s.endswith("ŋ") and len(s) > 1:
                rhymes[s[-2:]].append(c)

        def profile(characters):
            part = Counter()
            for c in characters:
                part[first[c]] += old[c]
            return part
        for rhyme, characters in sorted(rhymes.items(), key=lambda r: -profile(r[1]).total()):
            part = profile(characters)
            if part.total() < RHYME_LEAST * whole.total():
                continue
            real = lean(part, whole)
            drawn = [lean(profile(rng.sample(list(known), len(characters))), whole) for _ in range(RHYME_ROUNDS)]
            heaviest = max(characters, key=lambda c: old[c])
            without = lean(profile([c for c in characters if c != heaviest]), whole)
            out.append(f"  {name + ' -' + rhyme:18}{100 * part.total() / whole.total():8.1f}" + "".join(f"{f'{alike(real, wanted[n]):+.2f} ({sum(alike(d, wanted[n]) >= alike(real, wanted[n]) for d in drawn) / RHYME_ROUNDS:.3f})':>15}" for n in spellings) + f"   without {heaviest}: " + " ".join(f"{alike(without, wanted[n]):+.2f}" for n in spellings))
    return out


# natural groups of Chinese endings, for "one spelling, several rhymes"; the last ones are controls that should fit worse if -dy is a nasal
RHYME_GROUPS = {"all -ŋ": "ŋ$", "-ŋ after a o u": "[aɑæɐʌoɔɒuʊw]ŋ$", "-ŋ after e i y": "[eɛəiɪyɨœøᴇ]ŋ$", "all -n": "n$", "all -n -ŋ -m": "[nŋm]$", "all -m": "m$", "open": "[^nŋmptkʔˀ]$"}
D_ENDINGS = {"-edy -eedy": "e+dy$", "all -dy": "dy$", "-ain -aiin": "ai+n$", "-ey -eey": "e+y$", "-al -ar": "a[lr]$", "-ol -or": "o[lr]$"}


def rhyme_groups():
    """size and first sounds of whole groups of rhymes beside the Voynich endings; each value also without the group's most frequent character"""
    readings_of, old = core_sounds()
    rng = random.Random(1)
    endings, every = {n: Counter() for n in D_ENDINGS}, Counter()
    for t in tokens():
        if t.locus_type[0] == "P" and t.word.isalpha():
            stem = EVA_ENDING.fullmatch(t.word)[1]
            first = next((c for sign, c in EVA_FIRST if re.search(f"({sign})$", stem)), "none")
            every[first] += 1
            for n, pattern in D_ENDINGS.items():
                endings[n][first] += bool(re.search(pattern, t.word))

    def lean(part, whole):
        return [part[c] / part.total() - whole[c] / whole.total() for c in FIRST_CLASSES]

    def alike(a, b):
        return sum(x * y for x, y in zip(a, b)) / (sum(x * x for x in a) * sum(y * y for y in b)) ** .5
    wanted = {n: lean(c, every) for n, c in endings.items()}
    out = ["groups of rhymes: % of syllables, likeness of the first sounds (chance) [without the most frequent character]",
           f"  {'Voynich %':34}" + "".join(f"{100 * c.total() / every.total():>24.1f}" for c in endings.values()), " " * 36 + "".join(f"{n:>24}" for n in wanted)]
    for name, known in readings_of.items():
        first = {c: next((k for sign, k in CHINESE_FIRST if re.match(sign, s)), "none") for c, s in known.items()}

        def profile(characters):
            part = Counter()
            for c in characters:
                part[first[c]] += old[c]
            return part
        whole = profile(known)
        for group, pattern in RHYME_GROUPS.items():
            members = [c for c, s in known.items() if re.search(pattern, s)]
            if profile(members).total() < RHYME_LEAST * whole.total():
                continue
            top = max(members, key=lambda c: old[c])
            real, without = lean(profile(members), whole), lean(profile([c for c in members if c != top]), whole)
            drawn = [lean(profile(rng.sample(list(known), len(members))), whole) for _ in range(RHYME_ROUNDS)]
            cells = [f"{alike(real, w):+.2f} ({sum(alike(d, w) >= alike(real, w) for d in drawn) / RHYME_ROUNDS:.3f}) [{alike(without, w):+.2f}]" for w in wanted.values()]
            out.append(f"  {name:10}{group:16}{top}{100 * profile(members).total() / whole.total():6.1f}" + "".join(f"{c:>24}" for c in cells))
    return out


def main():
    if "--groups" in sys.argv:
        text = "\n".join(rhyme_groups())
        Path(__file__).with_name("sound_classes_groups.out").write_text(text + "\n", encoding="utf8")
        print(text)
        return
    if "--ang" in sys.argv:
        text = "\n".join(nasal_rhymes() + ng_onsets())
        Path(__file__).with_name("sound_classes_ang.out").write_text(text + "\n", encoding="utf8")
        print(text)
        return
    if "--min" in sys.argv:
        text = "\n".join(ng_onsets(min_sounds, (*NG_SPELLINGS, *NG_JOINED)))
        Path(__file__).with_name("sound_classes_min.out").write_text(text + "\n", encoding="utf8")
        print(text)
        return
    text = "".join(han(CHINESE["西遊記"]) for _ in [0])[:SAMPLE_CHARACTERS]
    eva_onsets, eva_codas = eva()
    onset_rows, coda_rows = [("EVA (candidate map)", shares(eva_onsets, ONSET_CLASSES))], [
        ("EVA (candidate map)", shares(eva_codas, CODA_CLASSES))]
    syllables = {}
    for name, field, parse in VARIETIES:
        onsets, codas, syllables[name] = variety(text, field, parse)
        onset_rows.append((name, shares(onsets, ONSET_CLASSES)))
        coda_rows.append((name, shares(codas, CODA_CLASSES)))
    def cluster(rows):
        return [sum(col) / (len(rows) - 1) for col in zip(*[v for _, v in rows[1:]])]
    onset_rows.append(("cluster mean", cluster(onset_rows)))
    coda_rows.append(("cluster mean", cluster(coda_rows)))
    print(f"{len(text)} characters of 西遊記")
    table("onsets", ONSET_CLASSES, onset_rows)
    table("codas", CODA_CLASSES, coda_rows)
    best_onset_map(onset_rows[-1][1])
    eva_full = Counter(p for t in tokens() if (p := eva_syllable(t.word)))
    eva_counts = Counter({(o, v, c): n for (o, v, c, _), n in eva_full.items()})
    nuclei({"EVA": eva_counts, **syllables})
    vowel_maps(eva_counts, syllables)
    for coda in RHYME_CODAS:
        coda_rhymes(eva_full, syllables, coda)


if __name__ == "__main__":
    main()
