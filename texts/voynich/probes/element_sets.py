#!/usr/bin/env python3
"""The four and the five elements (user 2026-12-24: "find plausible orthographies with our keys and then search for these appearing in
the same line or paragraph together"). 四大 地水火風 is the Buddhist and medical four, 五行 木火土金水 the Chinese five; the four
directions and four seasons are further fixed sets a cosmological or medical text would list.
1 spellings: the Voynich words that sound most like each character, over six varieties
2 together: do the members gather in one line / paragraph more than in shuffled text, and more than random character sets do?
3 in order: does the traditional order occur (one, two or three syllables per step) more than the same characters in other orders?
5 one spelling each (user: "search for several different possible spellings"): every combination of the candidate spellings of the
members, counted in lines and paragraphs; the best combination against the best one in shuffled text and of random character sets
A match is weighted by how rare it is: −log10(share of all Voynich syllables that fit the character at least as well).
Control: sets written in Hakka through our key, 30 % of the syllables replaced, planted 5 or 20 times.
usage: PYTHONPATH=. python3 element_sets.py [--key NAME] > element_sets.out"""
import itertools
import random
from collections import Counter, defaultdict

import numpy as np

from freq_candidates import VARIETY_NAMES, chosen_key, setup
from homonyms import glyphs
from isomorph_cribs import units
from read_aloud import is_foreign, read, use_key
from sound_similarity import MIN_SIMILARITY, similarity
from voynich_corpus import tokens

SEED = 1
SETS = {"四大 four elements": "地水火風", "五行 generating order": "木火土金水", "五行 counting order": "水火木金土", "五行 today's order": "金木水火土",
        "四方 directions": "東南西北", "四時 seasons": "春夏秋冬"}
VARIETIES = "KnNWCTD"  # Hakka, Min today and 1604, Wu, Cantonese, Tang, Dunhuang letters
SPELLINGS_SHOWN, SPELLING_MIN_COUNT = 6, 3
SHUFFLES = 100
RANDOM_SETS = 300
RANDOM_POOL = 200  # the most frequent characters of the old texts supply the random sets
BEST = 20  # a scope's score is the mean of its best places
STEPS = (1, 2, 3)
PLANT_COPIES, PLANT_NOISE, PLANT_VARIETY = (5, 20), .3, "K"
HITS_SHOWN = 3
CANDIDATE_SPELLINGS, CANDIDATE_FIT, CANDIDATE_MIN_COUNT = 12, .5, 5  # per character: best fit in any variety, by our reading (prefixes free)
COMBINATION_SHUFFLES, COMBINATION_RANDOM_SETS = 40, 60
COMBINATIONS_SHOWN = 4
WINDOW = 8  # syllables in a row, windows overlapping by half
SATURATED = .01  # a score that hardly moves under shuffling says nothing


def text_units():
    """(syllables, place of each: line, paragraph, section; the word behind each)"""
    lines, order = defaultdict(list), []
    paragraph = 0
    places = {}
    for t in tokens():
        key = (t.folio, t.line)
        if key not in places:
            paragraph += t.para_start or not order or order[-1][0] != t.folio or t.locus != "P"
            places[key] = paragraph, (t.I, t.L)
            order.append(key)
        lines[key].append(t.word)
    found = []
    for n, key in enumerate(order):
        words = [w for w in lines[key] if not is_foreign(w)]
        found += [(sound, n, *places[key], words[k], key) for sound, k in units(words, "syllable")]
    return found, lines


def rarity(sounds, characters, classes, counts):
    """variety → characters × classes: −log10 of the share of Voynich syllables fitting at least as well; 0 below MIN_SIMILARITY"""
    out = {}
    for v in VARIETIES:
        fit = np.array([[similarity(s, v, *sounds[c][v]) if v in sounds[c] else 0 for s in classes] for c in characters])
        weights = np.zeros_like(fit)
        for row, fits in enumerate(fit):
            as_good = np.array([counts[fits >= f].sum() for f in fits]) / counts.sum()
            weights[row] = np.where(fits >= MIN_SIMILARITY, -np.log10(as_good), 0)
        out[v] = weights
    return out


def best_mean(scores):
    n = min(BEST, scores.shape[-1])
    return np.partition(scores, -n, axis=-1)[..., -n:].mean(-1)


def gathered(weights, stream, starts):
    """characters × scopes: each character's best match in each line or paragraph"""
    return np.maximum.reduceat(weights[:, stream], starts, axis=1)


def in_order(weights, stream, paragraphs, rows, step):
    """score of the characters read off in this order at every place, inside one paragraph"""
    reach = step * (len(rows) - 1)
    places = len(stream) - reach
    total = sum(weights[r, stream[k * step:k * step + places]] for k, r in enumerate(rows))
    return np.where(paragraphs[:places] == paragraphs[reach:], total, 0)


def shuffled_in_sections(stream, sections, rng):
    out = stream.copy()
    for members in sections:
        out[members] = rng.permutation(stream[members])
    return out


def planted(stream, lines, weights, rows, copies, rng):
    """the set written through our key in PLANT_VARIETY, in order, at random places inside a line"""
    out = stream.copy()
    own = weights[PLANT_VARIETY]
    room = [i for i in range(len(stream) - len(rows)) if lines[i] == lines[i + len(rows) - 1]]
    for start in rng.choice(room, copies, replace=False):
        for k, r in enumerate(rows):
            if rng.random() >= PLANT_NOISE:
                out[start + k] = own[r].argmax()
    return out


def together(weights, stream, sections, starts, rows, random_rows, rng):
    """variety → (z against shuffled text, share of random sets with a lower z)"""
    found = {}
    every = [rows, *random_rows]
    shuffles = [shuffled_in_sections(stream, sections, rng) for _ in range(SHUFFLES)]
    for v, own in weights.items():
        def scores(text, own=own):
            best = gathered(own, text, starts)
            return np.array([best_mean(best[list(r)].sum(0)) for r in every])
        real, null = scores(stream), np.array([scores(s) for s in shuffles])
        z = (real - null.mean(0)) / np.maximum(null.std(0), SATURATED)
        found[v] = z[0], (z[1:] < z[0]).mean()
    return found


def order_rank(weights, stream, paragraphs, rows):
    """variety → step → share of the other orders of the same characters that score lower"""
    found = {}
    for v, own in weights.items():
        for step in STEPS:
            real = best_mean(in_order(own, stream, paragraphs, rows, step))
            others = np.array([best_mean(in_order(own, stream, paragraphs, p, step)) for p in itertools.permutations(rows) if p != tuple(rows)])
            found[v, step] = (others < real).mean() + (others == real).mean() / 2
    return found


def candidate_spellings(character, sounds, classes, counts):
    """the syllable classes that fit the character best in any variety, frequent enough to count"""
    fits = {k: max((similarity(s, v, *sounds[character][v]) for v in VARIETIES if v in sounds[character]), default=0)
            for k, s in enumerate(classes) if counts[k] >= CANDIDATE_MIN_COUNT}
    return sorted((k for k in fits if fits[k] >= CANDIDATE_FIT), key=lambda k: (-fits[k], -counts[k]))[:CANDIDATE_SPELLINGS]


def windows_of(n):
    """(unit, window) of every unit in every half-overlapping window"""
    here = np.arange(n)
    first = here // (WINDOW // 2)
    return np.r_[here, here[first > 0]], np.r_[first, first[first > 0] - 1]


def presence(text, scope, n_classes):
    unit, scope_of = scope
    found = np.zeros((n_classes, scope_of.max() + 1), dtype=np.float32)
    found[text[unit], scope_of] = 1
    return found


def combination_counts(present, spellings):
    """scopes holding one given spelling of every member, for every combination"""
    def joined(lists):
        rows = present[lists[0]]
        for more in lists[1:]:
            rows = (rows[:, None] * present[more][None]).reshape(-1, present.shape[1])
        return rows
    half = len(spellings) // 2
    return (joined(spellings[:half]) @ joined(spellings[half:]).T).ravel()


def best_combinations(real, shuffled_texts, spellings):
    """(score per combination, best score, best score of each shuffled text, expected counts)"""
    different = np.array([len(set(c)) == len(c) for c in itertools.product(*spellings)])
    counts = combination_counts(real, spellings) * different
    nulls = np.array([combination_counts(s, spellings) * different for s in shuffled_texts])
    expected = nulls.mean(0)

    def score(c):
        return (c - expected) / np.sqrt(expected + 1)
    return score(counts), counts, np.array([score(n).max() for n in nulls]), expected


def spelling_combinations(texts, scopes, sections, random_sets, sounds, classes, counts, rng):
    candidates = {}

    def spelled(s):
        for c in s:
            if c not in candidates:
                candidates[c] = candidate_spellings(c, sounds, classes, counts)
        return [candidates[c] for c in s]
    print("\n## 5 One spelling each: the best combination of candidate spellings\n")
    print("set | scope | best score | shuffled texts reach (mean, max) | random sets scoring lower | best combinations: count (expected)\n---|---|---|---|---|---")
    prepared = {}
    for name, s, text in texts:
        for scope, members in scopes.items():
            key = scope, id(text)
            if key not in prepared:
                prepared[key] = (presence(text, members, len(classes)),
                                 [presence(shuffled_in_sections(text, sections, rng), members, len(classes)) for _ in range(COMBINATION_SHUFFLES)])
            real, shuffles = prepared[key]
            if not all(spelled(s)):
                print(f"{name} | {scope} | no spelling for {' '.join(c for c, k in zip(s, spelled(s)) if not k)}")
                continue
            score, seen, null, expected = best_combinations(real, shuffles, spelled(s))
            others = [best_combinations(real, shuffles, spelled(r))[0].max() for r in random_sets[len(s)] if all(spelled(r))]
            combos = list(itertools.product(*spelled(s)))
            shown = "; ".join(" ".join(f"{c} {classes[k]}" for c, k in zip(s, combos[i])) + f": {seen[i]:.0f} ({expected[i]:.1f})"
                              for i in np.argsort(-score)[:COMBINATIONS_SHOWN])
            print(f"{name} | {scope} | {score.max():.1f} | {null.mean():.1f}, {null.max():.1f} | {np.mean(np.array(others) < score.max()):.0%} | {shown}", flush=True)


def spelling_table(characters, sounds):
    counts = Counter(t.word for t in tokens())
    single = {w: u[0][0] for w in counts if counts[w] >= SPELLING_MIN_COUNT and w.isascii() and w.isalpha() and not is_foreign(w)
              and len(u := units([w], "syllable")) == 1}
    print("## 1 Plausible spellings\n\ncharacter | read as | best-sounding Voynich words (count, mean fit over the varieties)\n---|---|---")
    for c in characters:
        heard = [v for v in VARIETIES if v in sounds[c]]
        fit = {s: sum(similarity(s, v, *sounds[c][v]) for v in heard) / len(heard) for s in set(single.values())}
        best = sorted(single, key=lambda w: (-round(fit[single[w]], 2), -counts[w]))[:SPELLINGS_SHOWN]
        print(f"{c} | " + ", ".join(f"{v} {sounds[c][v][0]}{'·stop' if sounds[c][v][1] else ''}" for v in heard) + " | "
              + ", ".join(f"{w} {glyphs(w)} {read(w)} ({counts[w]}, {fit[single[w]]:.2f})" for w in best))


def main():
    key = chosen_key()
    use_key(key)
    rng, picker = np.random.default_rng(SEED), random.Random(SEED)
    _, sounds, _, _, _, old_counts = setup()
    found, whole_lines = text_units()
    syllables, line_of, paragraph_of, section_of, word_of, place_of = zip(*found)
    classes, stream = np.unique(syllables, return_inverse=True)
    counts = np.bincount(stream)
    members = list(dict.fromkeys("".join(SETS.values())))
    pool = [c for c, _ in old_counts.most_common(RANDOM_POOL) if sum(v in sounds[c] for v in VARIETIES) == len(VARIETIES) and c not in members]
    characters = members + pool
    row = {c: i for i, c in enumerate(characters)}
    weights = rarity(sounds, characters, classes, counts)
    line_of, paragraph_of = np.array(line_of), np.array(paragraph_of)
    starts = {"line": np.flatnonzero(np.r_[True, np.diff(line_of) != 0]), "paragraph": np.flatnonzero(np.r_[True, np.diff(paragraph_of) != 0])}
    groups = defaultdict(list)
    for i, s in enumerate(section_of):
        groups[s].append(i)
    sections = [np.array(g) for g in groups.values()]
    print(f"key {key}; {len(stream)} syllables, {len(starts['line'])} lines, {len(starts['paragraph'])} paragraphs and labels\n")
    spelling_table(members, sounds)

    head = " | ".join(VARIETY_NAMES[v].split(" (")[0] for v in VARIETIES)
    rule = "---|" * (len(VARIETIES) + 2)
    print(f"\n## 2 Together: z against shuffled text (share of {RANDOM_SETS} random sets that gather less)\n\nset | scope | {head}\n{rule}")
    distinct = {frozenset(s): (name, s) for name, s in SETS.items()}

    def random_rows(n):
        return [tuple(row[c] for c in picker.sample(pool, n)) for _ in range(RANDOM_SETS)]
    texts = [(name, s, stream) for name, s in distinct.values()]
    four = SETS["四大 four elements"]
    plants = [(f"control: 四大 planted {n}×", four, planted(stream, line_of, weights, [row[c] for c in four], n, rng)) for n in PLANT_COPIES]
    for name, s, text in texts + plants:
        for scope, at in starts.items():
            result = together(weights, text, sections, at, tuple(row[c] for c in s), random_rows(len(s)), rng)
            print(f"{name} | {scope} | " + " | ".join(f"{z:+.1f} ({p:.0%})" for z, p in result.values()), flush=True)

    print(f"\n## 3 In order: share of the other orders that score lower (chance 50 %, top 95 %+)\n\nset | every … syllable | {head}\n{rule}")
    for name, s, text in [(name, s, stream) for name, s in SETS.items()] + plants:
        result = order_rank(weights, text, paragraph_of, [row[c] for c in s])
        for step in STEPS:
            print(f"{name} | {step} | " + " | ".join(f"{result[v, step]:.0%}" for v in VARIETIES), flush=True)

    random_sets = {n: [picker.sample(pool, n) for _ in range(COMBINATION_RANDOM_SETS)] for n in {len(s) for s in SETS.values()}}
    everywhere = np.arange(len(stream))
    scopes = {f"{WINDOW} syllables": windows_of(len(stream)), "line": (everywhere, line_of), "paragraph": (everywhere, np.unique(paragraph_of, return_inverse=True)[1])}
    spelling_combinations(texts + plants, scopes, sections,
                          random_sets, sounds, classes, counts, rng)

    print("\n## 4 Best places (highest summed rarity; for reading, not evidence)\n")
    for name, s in SETS.items():
        ranked = sorted(((score, v, step, i) for v in VARIETIES for step in STEPS for i, score in
                         enumerate(in_order(weights[v], stream, paragraph_of, [row[c] for c in s], step)) if score > 0), reverse=True)
        shown = set()
        for score, v, step, i in ranked:
            if place_of[i] in shown:
                continue
            shown.add(place_of[i])
            pairs = ", ".join(f"{c} {word_of[i + k * step]} {glyphs(word_of[i + k * step])} {syllables[i + k * step]}" for k, c in enumerate(s))
            print(f"- {name}, {'.'.join(map(str, place_of[i]))}, {VARIETY_NAMES[v]}, step {step}, {score:.1f}: {pairs}")
            if len(shown) == HITS_SHOWN:
                break


if __name__ == "__main__":
    main()
