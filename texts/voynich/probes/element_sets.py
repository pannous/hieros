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
--places (user: "I want a single repeat … investigate each of these candidates if they reveal any more structure, like our numerals 5 or 4
in the same context"): every single place where a whole set stands close together, ranked by its own rarity plus the structure around it:
四/五 (with 大/行) beside it, the same syllable beside each member (地大 水大 火大 風大), companions between the members (木 肝, 火 心 …)
usage: PYTHONPATH=. python3 element_sets.py [--key NAME] [--places] > element_sets.out"""
import itertools
import random
import sys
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
NUMBERED = {4: ("四", "大"), 5: ("五", "行")}
COMPANIONS = {"organs": dict(zip("木火土金水", "肝心脾肺腎")), "directions": dict(zip("木火土金水", "東南中西北")),
              "colours": dict(zip("木火土金水", "青赤黃白黑")), "seasons": dict(zip("木火金水", "春夏秋冬")), "qualities": dict(zip("地水火風", "堅濕熱動"))}
MAX_GAP, NUMERAL_REACH, SHORTLIST = 6, 5, 1500  # syllables from one member to the next; from the set to its numeral
PLACE_SHUFFLES, SINGLE_PLANTS, PLACES_SHOWN = 20, 40, 100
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


def chains(own, paragraphs, order):
    """(score, places of the members) of the best chains in this order, one per last member, each step 1 to MAX_GAP syllables;
    a step of g syllables costs log10 g, for it has g times the chances"""
    n = own.shape[1]
    best = np.where(own[order[0]] > 0, own[order[0]], -np.inf)
    back = []
    for r in order[1:]:
        reached = np.full((MAX_GAP, n), -np.inf)
        for gap in range(1, MAX_GAP + 1):
            reached[gap - 1, gap:] = np.where(paragraphs[gap:] == paragraphs[:-gap], best[:-gap] - np.log10(gap), -np.inf)
        back.append(reached.argmax(0) + 1)
        best = np.where(own[r] > 0, own[r] + reached.max(0), -np.inf)
    found = []
    for end in np.argsort(-best)[:SHORTLIST]:
        if best[end] == -np.inf:
            break
        at = [end]
        for steps in reversed(back):
            at.append(at[-1] - steps[at[-1]])
        found.append((best[end], at[::-1]))
    return found


def structure_around(own, stream, paragraphs, at, members, row, common):
    """kind → (score, what was seen) for the numeral, the repeated neighbour and the companions"""
    n, inside = len(stream), paragraphs[at[0]]

    def usable(i):
        return 0 <= i < n and paragraphs[i] == inside and i not in at
    numeral, head = (row[c] for c in NUMBERED[len(at)])
    beside = [i for i in [*range(at[0] - NUMERAL_REACH, at[0]), *range(at[-1] + 1, at[-1] + NUMERAL_REACH + 1)] if usable(i)]
    kinds = {"numeral": max(((own[numeral, i] + (own[head, i + 1] if own[numeral, i] and usable(i + 1) else 0), [i]) for i in beside), default=(0, []))}
    repeated = [(0, [])]
    for offset in (-1, 1, 2):
        near = [i + offset for i in at if usable(i + offset)]
        for c, times in Counter(stream[i] for i in near).items():
            repeated.append(((times - 1) * common[c], [i for i in near if stream[i] == c]))
    kinds["same neighbour"] = max(repeated)
    for name, series in COMPANIONS.items():
        pairs = []
        for k, (i, c) in enumerate(zip(at, members)):
            until = at[k + 1] if k + 1 < len(at) else i + 4
            if c in series and series[c] in row:
                pairs.append(max(((own[row[series[c]], j], j) for j in range(i + 1, until) if usable(j)), default=(0, 0)))
        kinds[name] = sum(w for w, _ in pairs), [j for w, j in pairs if w]
    return kinds


def places(weights, stream, paragraphs, row, common):
    """every place of a whole set, best first: (total, variety, members in their order, places, base score, structure)"""
    best = {}
    for size, name in ((4, "四大 four elements"), (5, "五行 generating order")):
        traditional = {s for s in SETS.values() if set(s) == set(SETS[name])}
        orders = list(itertools.permutations(SETS[name]))
        for v, by_class in weights.items():
            own = by_class[:, stream]
            for order in orders:
                price = 0 if "".join(order) in traditional else np.log10(len(orders))
                for score, at in chains(own, paragraphs, [row[c] for c in order]):
                    kinds = structure_around(own, stream, paragraphs, at, order, row, common)
                    total = score - price + kinds["numeral"][0] + kinds["same neighbour"][0] + max(kinds[k][0] for k in COMPANIONS)
                    where = size, at[0] // WINDOW
                    if where not in best or total > best[where][0]:
                        best[where] = total, v, "".join(order), at, score, kinds
    return sorted(best.values(), key=lambda b: -b[0])


def planted_once(stream, line_of, weights, characters_of, row, rng):
    """one numbered set written through our key in a random line"""
    out, size = stream.copy(), len(characters_of)
    text = "".join(NUMBERED[size]) + characters_of
    start = rng.choice([i for i in range(len(stream) - len(text)) if line_of[i] == line_of[i + len(text) - 1]])
    for k, c in enumerate(text):
        if rng.random() >= PLANT_NOISE:
            out[start + k] = weights[PLANT_VARIETY][row[c]].argmax()
    return out, start + len(NUMBERED[size])


def shown_word(word, sound=""):
    return f"{word} {glyphs(word) if word.isascii() and word.isalpha() else '(rare sign)'} {sound}"


def show_places(weights, stream, line_of, paragraph_of, sections, row, classes, word_of, place_of, whole_lines, rng):
    common = -np.log10(np.bincount(stream, minlength=len(classes)) / len(stream) + 1e-9)
    real = places(weights, stream, paragraph_of, row, common)
    null = [places(weights, shuffled_in_sections(stream, sections, rng), paragraph_of, row, common) for _ in range(PLACE_SHUFFLES)]
    for size in NUMBERED:
        mine = [b for b in real if len(b[3]) == size]
        others = [[b[0] for b in run if len(b[3]) == size] for run in null]
        tops = [run[0] for run in others]
        name = "四大" if size == 4 else "五行"
        ranks = []
        for _ in range(SINGLE_PLANTS):
            text, start = planted_once(stream, line_of, weights, SETS["四大 four elements" if size == 4 else "五行 generating order"], row, rng)
            ranks.append(planted_rank(weights, text, paragraph_of, row, common, start, size, mine))
        print(f"\n## {name}: {len(mine)} places; shuffled text has {np.mean([len(o) for o in others]):.0f}; best shuffled place {np.mean(tops):.1f} on average, {max(tops):.1f} at most")
        print(f"one single planted {name} list would stand among the first {PLACES_SHOWN} in {np.mean(np.array(ranks) < PLACES_SHOWN):.0%}, first in {np.mean(np.array(ranks) == 0):.0%}\n")
        for n, (total, v, order, at, score, kinds) in enumerate(mine[:PLACES_SHOWN], 1):
            as_good = np.mean([sum(o >= total for o in run) for run in others])
            print(f"### {n}. {'.'.join(map(str, place_of[at[0]]))} {order}, {VARIETY_NAMES[v]}, total {total:.1f} = set {score:.1f} + structure; shuffled text has {as_good:.1f} as good")
            print("- " + ", ".join(f"{c} {shown_word(word_of[i], classes[stream[i]])}" for c, i in zip(order, at)))
            for kind, (value, seen) in kinds.items():
                if value > 0:
                    print(f"- {kind} {value:.1f}: " + ", ".join(shown_word(word_of[i], classes[stream[i]]) for i in seen))
            for line in dict.fromkeys(place_of[i] for i in range(at[0], at[-1] + 1)):
                print(f"- {'.'.join(map(str, line))}: {' '.join(whole_lines[line])}")
            print(flush=True)


def planted_rank(weights, text, paragraphs, row, common, start, size, mine):
    """how many real places beat the best place found where the list was planted"""
    here = slice(max(0, start - WINDOW), start + size + WINDOW)
    found = [b[0] for b in places(weights, text[here], paragraphs[here], row, common) if len(b[3]) == size]
    return sum(b[0] > max(found, default=-np.inf) for b in mine)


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
    around = dict.fromkeys("".join(map("".join, NUMBERED.values())) + "".join("".join(c.values()) for c in COMPANIONS.values()))
    if "--places" in sys.argv:
        missing = [c for c in around if c not in sounds]
        print(f"no sounds known for: {' '.join(missing) or 'none'}")
        members, pool = members + [c for c in around if c not in members and c not in missing], []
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
    if "--places" in sys.argv:
        return show_places(weights, stream, line_of, paragraph_of, sections, row, classes, word_of, place_of, whole_lines, rng)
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
