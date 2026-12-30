"""Dialect-free crib search: does a stretch of Voynich words repeat in the same pattern as a stretch of a known Chinese text?
A window becomes its repetition pattern (each word → index of its first occurrence: daiin chol daiin shy → 0 1 0 2),
so no sound key is involved. One Voynich word is compared with one Chinese character (as in genre_patterns.py).
Voynich windows run along a paragraph; Chinese windows along each text with punctuation removed.
Nulls: Voynich words shuffled within the paragraph, line order shuffled within the paragraph, and the Chinese characters shuffled within each text.
--fuzzy (user 2026-12-23: "Did you try it with fuzzy phonetic matching? we only nail down specifics once we start to converge"):
local alignment by sound instead of identity. Each Voynich syllable (or word) is scored against each character with the graded
similarity (sound_similarity), best of six varieties; gaps allowed on both sides; nulls, a planted noisy Hakka passage, and a
convergence loop that learns key changes on half the text and tests them on the other half.
--loop: the convergence loop again from several random halves, with more shuffled runs per z, beside two controls that hold no
shared text: the Voynich with its words stirred inside each line, and the Chinese text shuffled. A fourth text keeps every repeat
of the Chinese but gives its characters each other's sounds. --arm=NAME runs one of them and keeps the other rows of the output.
usage: PYTHONPATH=. python3 isomorph_cribs.py [--fuzzy | --loop]   (writes isomorph_cribs.out; --fuzzy replaces its fuzzy section;
--loop writes isomorph_cribs_loop.out)"""
import math
import random
import statistics
import sys
from collections import Counter, defaultdict
from multiprocessing import get_context
from pathlib import Path

import numpy as np

import grammar as g
from chinese_varieties import CORE, readings
from freq_candidates import VARIETIES, plain
from read_aloud import O_SOUND, eva_to_unicode, shown, syllable_split
from sound_similarity import ours, parts
from sequence_fit import HAN, DEFAULT_GENRE, GENRES, genre_text

LENGTHS = range(8, 17)
MIN_REPEATS = 3  # window length minus distinct words
SHUFFLES = 10
SHOWN_MATCHES = 12
SOUND_TABLES = {"Hakka": readings(CORE["Hakka (Meixian, 1900s)"]), "Min": readings(VARIETIES["N"]), "Dunhuang": readings(VARIETIES["D"])}
OUT = Path(__file__).with_suffix(".out")
FUZZY_FLAG = "--fuzzy"
LOOP_FLAG = "--loop"
LOOP_OUT = Path(__file__).with_name("isomorph_cribs_loop.out")
LOOP_STARTS = 4
LOOP_TEST_ROUNDS = (0, 3, 5)
LOOP_TEST_SHUFFLES = 12
LOOP_ARMS = ("real", "Voynich stirred", "Chinese shuffled", "sounds exchanged")
ARM_FLAG = "--arm="
FUZZY_HEADER = "# fuzzy phonetic alignment"
FUZZY_VARIETIES = {"K": "Hakka", "N": "Min 1604", "W": "Wu 1853", "C": "Cantonese", "T": "Tang", "D": "Dunhuang letters"}
MODES = ("syllable", "word")  # syllable: a word may hold several characters; word: its first readable syllable stands for it
QUERIES = ("line", "paragraph")
MEDICAL_SAMPLE = 60_000  # characters of the medical corpus (100x the others), sampled by phrase
# tuned on planted passages (dharani, verse): gaps of 4 find 5/5 Hakka paragraphs at 30 % noise and 4/5 at 60 %;
# gaps of 1 let long paragraphs drift upward by chance and find none. Line-length plants (10 syllables) are rarely found.
SCORE_BIAS = .5  # a pair adds to an alignment only when its similarity beats the average by half a standard deviation
DROP_VOYNICH = 4.  # a Voynich syllable with no character
SKIP_CHINESE = 4.  # one character with no Voynich syllable
FUZZY_SHUFFLES = 6
PLANT_LENGTH = 40
PLANT_NOISE = (.3, .6)
PLANTS = 5  # planted passages per noise level and genre
FAMILY_Z = 2.73  # one-sided p .05 over 16 tests (2 modes x 2 query sets x 4 genres)
PARTS = ("onset", "vowel", "coda")  # parts of the similarity the convergence loop may reweight
ITERATIONS = 5
TOP_SHARE = .03  # the best-scoring queries whose alignments vote for key changes
BOOST_STEP = (2 / 3, 1.5)
BOOST_RANGE = (.25, 4.)
LEARN_SHUFFLES = 3
SHOWN_FUZZY = 8
SHOWN_BOOSTS = 10
random.seed(5)


def pattern(window):
    first = {}
    return tuple(first.setdefault(w, len(first)) for w in window)


def windows(streams):
    """(length, pattern) → [(stream index, start)] for every window with enough repeats"""
    found = defaultdict(list)
    for s, stream in enumerate(streams):
        for length in LENGTHS:
            for i in range(len(stream) - length + 1):
                window = stream[i:i + length]
                if length - len(set(window)) >= MIN_REPEATS:
                    found[length, pattern(window)].append((s, i))
    return found


def matched_starts(voynich_streams, index):
    """Voynich (stream, start, length) whose pattern occurs in the Chinese index; the longest per start"""
    found = {}
    for (length, p), places in windows(voynich_streams).items():
        if (length, p) in index:
            for s, i in places:
                found[s, i] = max(found.get((s, i), 0), length)
    return found


def by_length(found):
    return [sum(length >= n for length in found.values()) for n in LENGTHS]


def paragraphs():
    """[[line, …] per paragraph], each line a list of words"""
    units, _ = g.voynich()
    paras, lines = [], defaultdict(list)
    for u in units:
        if u["para_start"] and lines:
            paras.append(list(lines.values()))
            lines = defaultdict(list)
        lines[u["line"]].append(u["word"])
    return [*paras, list(lines.values())]


def flat(paras):
    return [[w for line in para for w in line] for para in paras]


def word_shuffled(paras):
    return [random.sample(stream, len(stream)) for stream in flat(paras)]


def line_shuffled(paras):
    return flat([random.sample(para, len(para)) for para in paras])


def chinese(genre):
    """one stream per genre: windows crossing the few text boundaries are negligible"""
    return ["".join(HAN.findall(genre_text(genre)))]


def aligned(streams, found, index, texts):
    """(Voynich word, character) at the repeated positions of every match, each against the first Chinese place with its pattern"""
    pairs = []
    for (s, i), length in found.items():
        window = streams[s][i:i + length]
        t, j = index[length, pattern(window)][0]
        pairs += [(w, c) for w, c in zip(window, texts[t][j:j + length]) if window.count(w) > 1]
    return pairs


def consistency(pairs):
    """share of alignments that repeat the word's most frequent character: a real crib keeps one word on one character"""
    counts = defaultdict(lambda: defaultdict(int))
    for w, c in pairs:
        counts[w][c] += 1
    return sum(max(cs.values()) for cs in counts.values()) / max(len(pairs), 1)


def z(real, controls):
    spread = statistics.pstdev(controls) or 1
    return (real - statistics.mean(controls)) / spread


def glyphs(word, table):
    return "".join(table.get(c, c) for c in word)


def described(voynich_window, chinese_window, table):
    rows = []
    for word, character in zip(voynich_window, chinese_window):
        sounds = " / ".join(t.get(character, "–") for t in SOUND_TABLES.values())
        rows.append(f"{word} {glyphs(word, table)} {shown(word)} = {character} ({sounds})")
    return rows


def equations(pairs):
    """a Voynich word aligned with one character in two different matches: a sound equation"""
    seen = defaultdict(set)
    for word, character in pairs:
        seen[word].add(character)
    return seen


def main():
    paras = paragraphs()
    voynich = flat(paras)
    table = eva_to_unicode()
    out = [__doc__.split("\n")[0], "", f"windows of {LENGTHS.start}–{LENGTHS.stop - 1} words with ≥{MIN_REPEATS} repeats; "
           f"counts are Voynich window starts whose pattern occurs, at ≥ each length", ""]
    header = "genre | test | " + " | ".join(f"≥{n}" for n in LENGTHS)
    out += [header, "|".join(["---"] * (len(LENGTHS) + 2))]
    pairs, shown_matches = [], []
    agreement = ["", "## does a word keep its character? share of aligned repeats on the word's commonest character",
                 "genre | real | lines shuffled | z", "---|---|---|---"]
    for genre in [DEFAULT_GENRE, *GENRES]:
        if genre == "all":
            continue
        texts = chinese(genre)
        index = windows(texts)
        real = matched_starts(voynich, index)
        nulls = {"words shuffled": [by_length(matched_starts(word_shuffled(paras), index)) for _ in range(SHUFFLES)],
                 "lines shuffled": [by_length(matched_starts(line_shuffled(paras), index)) for _ in range(SHUFFLES)],
                 "Chinese shuffled": [by_length(matched_starts(voynich, windows([random.sample(t, len(t)) for t in texts])))
                                      for _ in range(SHUFFLES)]}
        out.append(f"{genre} | real | " + " | ".join(map(str, by_length(real))))
        real_consistency = consistency(aligned(voynich, real, index, texts))
        null_consistency = [consistency(aligned(stream, matched_starts(stream, index), index, texts))
                            for stream in (line_shuffled(paras) for _ in range(SHUFFLES))]
        agreement.append(f"{genre} | {real_consistency:.3f} | {statistics.mean(null_consistency):.3f} | {z(real_consistency, null_consistency):+.1f}")
        for name, runs in nulls.items():
            cells = [f"{statistics.mean(c):.0f} (z {z(r, c):+.1f})" for r, c in zip(by_length(real), zip(*runs))]
            out.append(f"{genre} | {name} | " + " | ".join(cells))
        for (s, i), length in sorted(real.items(), key=lambda item: -item[1])[:SHOWN_MATCHES]:
            window = voynich[s][i:i + length]
            t, j = index[length, pattern(window)][0]
            shown_matches.append((genre, length, window, texts[t][j:j + length]))
            pairs += [(w, c) for w, c in zip(window, texts[t][j:j + length]) if window.count(w) > 1]
    out += agreement
    out += ["", "## longest matches (repeated words only feed the equations)"]
    for genre, length, window, characters in shown_matches:
        out += ["", f"### {genre}, {length} words: {' '.join(window)} = {characters}", *described(window, characters, table)]
    out += ["", "## Voynich words aligned with characters (repeated positions only)"]
    for word, characters in sorted(equations(pairs).items(), key=lambda item: -len(item[1])):
        out.append(f"{word} {glyphs(word, table)} {shown(word)}: {' '.join(sorted(characters))}")
    OUT.write_text("\n".join(out) + "\n")
    print("\n".join(out[:20]))


# ---------------------------------------------------------------- fuzzy phonetic alignment

def units(words, mode):
    """[(our syllable, word index)]: prefixes and unreadable pieces left out"""
    found = []
    for k, word in enumerate(words):
        syllables = [s.strip("·") for _, s in syllable_split(word) if s != O_SOUND and not s.startswith("(") and ours(s)]
        found += [(s, k) for s in syllables[:1 if mode == "word" else None]]
    return found


def chinese_sample(genre, rng):
    if genre != DEFAULT_GENRE:
        return chinese(genre)[0]
    runs = HAN.findall(genre_text(genre))
    rng.shuffle(runs)
    picked, total = [], 0
    for run in runs:
        if total >= MEDICAL_SAMPLE:
            break
        picked.append(run)
        total += len(run)
    return "".join(picked)


class Sounds:
    """similarity of every Voynich syllable class to every character, as numpy matrices per variety, with the part pairs
    (our onset, their onset) … behind each score so the convergence loop can reweight them"""

    def __init__(self, classes, characters):
        self.classes, self.characters = classes, characters
        self.pair_ids = {p: {None: 0} for p in PARTS}
        self.tables, self.varieties = {}, {}
        for v in FUZZY_VARIETIES:
            table = self.tables[v] = readings(VARIETIES[v])
            read = {c: plain(table[c], v) for c in characters if table.get(c)}
            distinct = sorted(set(read.values()))
            column = {r: k for k, r in enumerate(distinct)}
            base = np.zeros((len(classes), len(distinct)), np.float32)
            index = np.zeros((len(PARTS), len(classes), len(distinct)), np.int32)
            for i, s in enumerate(classes):
                for k, r in enumerate(distinct):
                    found = parts(s, v, *r)
                    base[i, k] = math.prod(score for *_, score in found) if found else 0
                    for name, ours_, theirs_, _ in found:
                        if name in PARTS:
                            index[PARTS.index(name), i, k] = self.pair_ids[name].setdefault((ours_, theirs_), len(self.pair_ids[name]))
            char_column = np.array([column.get(read.get(c), -1) for c in characters])
            self.varieties[v] = (base, index, char_column)

    def fresh_boosts(self):
        return {p: np.ones(len(ids), np.float32) for p, ids in self.pair_ids.items()}

    def per_variety(self, boosts):
        """variety → (classes x characters) similarity under the boosts, 0 where the variety has no reading"""
        out = {}
        for v, (base, index, char_column) in self.varieties.items():
            scored = base * np.prod([boosts[p][index[k]] for k, p in enumerate(PARTS)], axis=0)
            full = np.zeros((len(self.classes), len(self.characters)), np.float32)
            has = char_column >= 0
            full[:, has] = scored[:, char_column[has]]
            out[v] = full
        return out

    def scores(self, boosts, class_weights, char_weights):
        """alignment scores: best similarity over the varieties, standardised over the weighted pairs, minus SCORE_BIAS"""
        best = np.max(np.stack(list(self.per_variety(boosts).values())), axis=0)
        u, c = class_weights / class_weights.sum(), char_weights / char_weights.sum()
        mean = u @ best @ c
        spread = np.sqrt(u @ (best - mean) ** 2 @ c)
        return ((best - mean) / spread - SCORE_BIAS).astype(np.float32)


STOP, DIAGONAL, SKIP, DROP = range(4)


def align(query, text, score, keep=False):
    """local alignment of a query (class ids) along a text (character ids): (best score, end query row, end character,
    choice rows when keep). A step pairs a syllable with a character, may skip one character, or drops a syllable."""
    n = len(text)
    previous = np.zeros(n, np.float32)
    best, end, choices = 0., (-1, -1), []
    for i, q in enumerate(query):
        s = score[q][text]
        diagonal = s.copy()
        diagonal[1:] += previous[:-1]
        skip = np.full(n, -np.inf, np.float32)
        skip[2:] = previous[:-2] + s[2:] - SKIP_CHINESE
        drop = previous - DROP_VOYNICH
        current = np.maximum(np.maximum(diagonal, skip), np.maximum(drop, 0))
        if keep:
            choice = np.full(n, STOP, np.int8)
            choice[drop == current] = DROP
            choice[skip == current] = SKIP
            choice[diagonal == current] = DIAGONAL
            choice[current <= 0] = STOP
            choices.append(choice)
        j = int(current.argmax())
        if current[j] > best:
            best, end = float(current[j]), (i, j)
        previous = current
    return best, end, choices


def traceback(end, choices):
    """[(query row, character position)] paired along the best alignment"""
    i, j = end
    pairs = []
    while i >= 0 and j >= 0 and choices[i][j] != STOP:
        step = choices[i][j]
        if step in (DIAGONAL, SKIP):
            pairs.append((i, j))
        j -= {DIAGONAL: 1, SKIP: 2, DROP: 0}[step]
        i -= 1
    return pairs[::-1]


_JOB = {}  # matrices shared with the worker processes by fork


def best_scores(job):
    """per query, the best local alignment score along one text"""
    queries, text_key = job
    text, score = _JOB["texts"][text_key], _JOB["score"]
    return [align(q, text, score)[0] for q in queries]


def run_all(jobs, score, texts):
    _JOB.update(score=score, texts=texts)
    with get_context("fork").Pool() as pool:  # fork shares the matrices; the default start method no longer does
        return pool.map(best_scores, jobs)


def query_sets(paras, mode, kind, class_id, rng=None):
    """[(class ids, word of each unit, all words)] per line or paragraph; rng shuffles the words within each line first"""
    lines = [[random.Random(rng.random()).sample(line, len(line)) if rng else line for line in para] for para in paras]
    groups = [line for para in lines for line in para] if kind == "line" else [[w for line in para for w in line] for para in lines]
    out = []
    for words in groups:
        found = [(class_id[s], k) for s, k in units(words, mode) if s in class_id]
        if len(found) >= 2:
            out.append((np.array([c for c, _ in found]), [words[k] for _, k in found], words))
    return out


def planted(passage, sounds, class_id, voynich_pool, noise, rng):
    """a Chinese passage as our key would write it in Hakka, with a share `noise` of its syllables replaced at random"""
    base, _, char_column = sounds.varieties["K"]
    out = []
    for c in passage:
        k = char_column[sounds.characters.index(c)]
        if k < 0:
            continue
        out.append(rng.choice(voynich_pool) if rng.random() < noise else class_id[sounds.classes[int(base[:, k].argmax())]])
    return np.array(out)


def summary(real, nulls):
    """mean best score and maximum: real against each null's runs"""
    cells = [f"mean {statistics.mean(real):.2f}, max {max(real):.1f}"]
    for name, runs in nulls.items():
        means, maxima = [statistics.mean(r) for r in runs], [max(r) for r in runs]
        cells.append(f"{name}: mean z {z(statistics.mean(real), means):+.1f}, max z {z(max(real), maxima):+.1f}")
    return " | ".join(cells)


def shown_alignment(query, words, text, end, choices, sounds, class_names, table):
    rows = []
    for i, j in traceback(end, choices):
        c = text_char(text, j, sounds)
        word = words[i]
        heard = " / ".join(sounds.tables[v].get(c, "–") for v in FUZZY_VARIETIES)
        rows.append(f"{word} {glyphs(word, table)} {shown(word)} [{class_names[query[i]]}] = {c} ({heard})")
    return rows


def text_char(text, j, sounds):
    return sounds.characters[text[j]]


def part_votes(pairs, sounds, per_variety):
    """(part, pair id) counts behind the aligned (class, character) pairs, each in its best variety"""
    votes = Counter()
    for q, c in pairs:
        v = max(per_variety, key=lambda name: per_variety[name][q, c])
        base, index, char_column = sounds.varieties[v]
        k = char_column[c]
        if k >= 0:
            votes.update((p, int(index[n, q, k])) for n, p in enumerate(PARTS))
    return votes


def top_pairs(queries, text, score, share):
    """aligned (class, character) pairs of the best-scoring share of the queries"""
    scored = sorted(((align(q, text, score)[0], n) for n, (q, *_) in enumerate(queries)), reverse=True)
    pairs, picked = [], [n for _, n in scored[:max(1, int(len(scored) * share))]]
    for n in picked:
        q = queries[n][0]
        _, end, choices = align(q, text, score, keep=True)
        pairs += [(int(q[i]), int(text[j])) for i, j in traceback(end, choices)]
    return pairs, set(picked)


def learned(boosts, real_votes, null_votes):
    """multiply each part pair by its observed/expected ratio (square root, clipped), so a pair the real alignments use more
    than the shuffled ones gains weight"""
    new = {p: b.copy() for p, b in boosts.items()}
    real_total, null_total = sum(real_votes.values()) or 1, sum(null_votes.values()) or 1
    for p in PARTS:
        for k in range(1, len(new[p])):
            ratio = (real_votes[p, k] + 1) / (null_votes[p, k] * real_total / null_total + 1)  # unseen in both: 1
            new[p][k] = np.clip(new[p][k] * np.clip(ratio ** .5, *BOOST_STEP), *BOOST_RANGE)
    return new


def shown_boosts(rows):
    return ", ".join(f"{p} {a}~{b} ×{w:.2f}" for w, p, (a, b) in rows)


def boost_names(boosts, sounds):
    names = {p: {k: pair for pair, k in ids.items()} for p, ids in sounds.pair_ids.items()}
    ranked_ = sorted(((float(b[k]), p, names[p][k]) for p, b in boosts.items() for k in range(1, len(b)) if b[k] != 1), reverse=True)
    return shown_boosts(ranked_[:SHOWN_BOOSTS]), shown_boosts(ranked_[-SHOWN_BOOSTS:]), {(p, pair) for _, p, pair in ranked_[:SHOWN_BOOSTS]}


def sound_setup(rng):
    """(paragraphs, texts by genre, character → id, syllable counts, class → id, Sounds, class weights, character weights)"""
    paras = paragraphs()
    texts_by_genre = {genre: chinese_sample(genre, rng) for genre in [DEFAULT_GENRE, *GENRES] if genre != "all"}
    char_counts = Counter("".join(texts_by_genre.values()))
    characters = sorted(char_counts)
    unit_counts = Counter(s for para in paras for line in para for s, _ in units(line, "syllable"))
    classes = sorted(unit_counts)
    sounds = Sounds(classes, characters)
    print(f"matrices: {len(classes)} classes x {len(characters)} characters", file=sys.stderr)
    return (paras, texts_by_genre, {c: k for k, c in enumerate(characters)}, unit_counts, {s: k for k, s in enumerate(classes)}, sounds,
            np.array([unit_counts[s] for s in classes], np.float64), np.array([char_counts[c] for c in characters], np.float64))


def fuzzy():
    rng = random.Random(7)
    paras, texts_by_genre, char_id, unit_counts, class_id, sounds, class_weights, char_weights = sound_setup(rng)
    classes, characters = sounds.classes, sounds.characters
    table = eva_to_unicode()
    boosts = sounds.fresh_boosts()
    score = sounds.scores(boosts, class_weights, char_weights)
    texts = {g: np.array([char_id[c] for c in t]) for g, t in texts_by_genre.items()}
    texts |= {f"{g} shuffled {k}": rng.sample(list(t), len(t)) for g, t in texts.items() for k in range(FUZZY_SHUFFLES)}
    texts = {k: np.array(v) for k, v in texts.items()}
    voynich_pool = [class_id[s] for s, n in unit_counts.items() for _ in range(n)]
    out = [FUZZY_HEADER, "", f"{len(classes)} Voynich syllable classes x {len(characters)} characters; similarity = best of "
           f"{', '.join(FUZZY_VARIETIES.values())}; pair score = standardised similarity − {SCORE_BIAS}; drop a syllable −{DROP_VOYNICH}, "
           f"skip a character −{SKIP_CHINESE}; medical sampled to {MEDICAL_SAMPLE} characters. z of the mean best score per query and of "
           f"the single best query against {FUZZY_SHUFFLES} runs of each null; family threshold z {FAMILY_Z}. planted = {PLANT_LENGTH} "
           f"characters of the genre ({PLANTS} per noise level; a line's length for line queries) written in Hakka through our key with {'/'.join(f'{n:.0%}' for n in PLANT_NOISE)} noise.", ""]
    best_rows = []
    for mode in MODES:
        for kind in QUERIES:
            real_queries = query_sets(paras, mode, kind, class_id)
            shuffled_queries = [query_sets(paras, mode, kind, class_id, random.Random(k)) for k in range(FUZZY_SHUFFLES)]
            plant_length = PLANT_LENGTH if kind == "paragraph" else round(statistics.mean(len(q) for q, *_ in real_queries))
            plants = {}
            for genre, text in texts_by_genre.items():
                for noise in PLANT_NOISE:
                    starts = [rng.randrange(len(text) - plant_length) for _ in range(PLANTS)]
                    plants[genre, noise] = [planted(text[s:s + plant_length], sounds, class_id, voynich_pool, noise, rng) for s in starts]
            jobs, keys = [], []
            for genre in texts_by_genre:
                jobs.append(([q for q, *_ in real_queries] + [q for n in PLANT_NOISE for q in plants[genre, n]], genre))
                keys.append((genre, "real"))
                for k in range(FUZZY_SHUFFLES):
                    jobs += [([q for q, *_ in shuffled_queries[k]], genre), ([q for q, *_ in real_queries], f"{genre} shuffled {k}")]
                    keys += [(genre, "words shuffled"), (genre, "Chinese shuffled")]
            results = defaultdict(list)
            for key, scores_ in zip(keys, run_all(jobs, score, texts)):
                results[key].append(scores_)
            out.append(f"## {mode} units, {kind} queries")
            for genre in texts_by_genre:
                real_all = results[genre, "real"][0]
                real, plant_scores = real_all[:len(real_queries)], real_all[len(real_queries):]
                nulls = {name: results[genre, name] for name in ("words shuffled", "Chinese shuffled")}
                pooled_max = max(max(r) for runs in nulls.values() for r in runs)
                above = [n for n, s in enumerate(real) if s > pooled_max]
                planted_text = ", ".join(f"{noise:.0%} {sum(s > pooled_max for s in plant_scores[k * PLANTS:(k + 1) * PLANTS])}/{PLANTS}"
                                         for k, noise in enumerate(PLANT_NOISE))
                out.append(f"{genre}: {summary(real, nulls)} | queries above every null query ({pooled_max:.1f}): {len(above)} | planted found {planted_text}")
                best_rows += [(s - pooled_max, mode, kind, genre, real_queries[n]) for n, s in enumerate(real)]
            out.append("")
    out += ["## best real alignments (score minus the best null query of their test)"]
    for margin, mode, kind, genre, (query, words, line_words) in sorted(best_rows, key=lambda row: -row[0])[:SHOWN_FUZZY]:
        text = texts[genre]
        s, end, choices = align(query, text, score, keep=True)
        out += ["", f"### {genre}, {mode}/{kind}: score {s:.1f}, margin {margin:+.1f}: {' '.join(line_words)}",
                *shown_alignment(query, words, text, end, choices, sounds, classes, table)]
    out += ["", *convergence(paras, sounds, class_id, class_weights, char_weights, texts_by_genre, char_id, rng)]
    previous = OUT.read_text().split(FUZZY_HEADER)[0].rstrip() if OUT.exists() else ""
    OUT.write_text(previous + "\n\n" + "\n".join(out) + "\n")
    print("\n".join(out))


def learning_step(boosts, queries, null_queries, text, score, sounds):
    """(boosts after one round, the queries that voted)"""
    pairs, top = top_pairs(queries, text, score, TOP_SHARE)
    null_pairs = [p for n in null_queries for p in top_pairs(n, text, score, TOP_SHARE)[0]]
    per_variety = sounds.per_variety(boosts)
    return learned(boosts, part_votes(pairs, sounds, per_variety), part_votes(null_pairs, sounds, per_variety)), top


def loop_job(job):
    """one whole loop: {round: (held-out mean score, held-out means of the word-shuffled runs)}, strongest boosts"""
    start, arm = job
    paras, text, sounds, class_id, class_weights, char_weights = (_JOB[k] for k in ("paras", "text", "sounds", "class_id", "class_weights", "char_weights"))
    rng = random.Random(start)  # the same halves for every arm of a start
    order = rng.sample(paras, len(paras))
    if arm == "Voynich stirred":
        order = [[rng.sample(line, len(line)) for line in para] for para in order]
    if arm == "Chinese shuffled":
        text = np.array(rng.sample(list(text), len(text)))
    if arm == "sounds exchanged":
        exchanged = np.array(rng.sample(range(len(char_weights)), len(char_weights)))
        text, char_weights = exchanged[text], char_weights[np.argsort(exchanged)]
    halves = order[::2], order[1::2]

    def queries(half, shuffle_rng=None):
        return query_sets(half, "syllable", "paragraph", class_id, shuffle_rng)

    def mean_score(found, score):
        return statistics.mean(align(q, text, score)[0] for q, *_ in found)

    train, test = map(queries, halves)
    test_nulls = [queries(halves[1], rng) for _ in range(LOOP_TEST_SHUFFLES)]
    boosts, tested = sounds.fresh_boosts(), {}
    for iteration in range(ITERATIONS + 1):
        score = sounds.scores(boosts, class_weights, char_weights)
        if iteration in LOOP_TEST_ROUNDS:
            tested[iteration] = mean_score(test, score), [mean_score(n, score) for n in test_nulls]
        if iteration < ITERATIONS:
            boosts, _ = learning_step(boosts, train, [queries(halves[0], rng) for _ in range(LEARN_SHUFFLES)], text, score, sounds)
    print(f"done: start {start}, {arm}", file=sys.stderr, flush=True)
    return start, arm, tested, boost_names(boosts, sounds)[0]


def loop():
    paras, texts_by_genre, char_id, _, class_id, sounds, class_weights, char_weights = sound_setup(random.Random(7))
    _JOB.update(paras=paras, text=np.array([char_id[c] for c in "".join(texts_by_genre.values())]), sounds=sounds, class_id=class_id,
                class_weights=class_weights, char_weights=char_weights)
    chosen = [a.removeprefix(ARM_FLAG) for a in sys.argv if a.startswith(ARM_FLAG)] or LOOP_ARMS
    with get_context("fork").Pool() as pool:
        rows = pool.map(loop_job, [(start, arm) for start in range(LOOP_STARTS) for arm in chosen], chunksize=1)
    out = [f"convergence loop from {LOOP_STARTS} random halves: held-out half, z of the mean score against {LOOP_TEST_SHUFFLES} runs with "
           "the words stirred inside each line; in brackets the lead in score", "",
           "start | text | " + " | ".join(f"round {n}" for n in LOOP_TEST_ROUNDS) + " | strongest boosts", "---|---" + "|---" * (len(LOOP_TEST_ROUNDS) + 1)]
    for start, arm, tested, boosted in sorted(rows, key=lambda row: (LOOP_ARMS.index(row[1]), row[0])):
        cells = [f"{z(real, nulls):+.1f} ({real - statistics.mean(nulls):+.2f})" for real, nulls in tested.values()]
        out.append(f"{start} | {arm} | " + " | ".join(cells) + f" | {boosted}")
    if len(chosen) < len(LOOP_ARMS):
        out[4:4] = [row for row in LOOP_OUT.read_text().splitlines()[4:] if row.split(" | ")[1] not in chosen]
    LOOP_OUT.write_text("\n".join(out) + "\n")
    print("\n".join(out))


def convergence(paras, sounds, class_id, class_weights, char_weights, texts_by_genre, char_id, rng):
    """learn part reweightings from the best alignments of half A (against the same on word-shuffled A), test on half B
    against word-shuffled B and against B aligned with shuffled Chinese"""
    joined = np.array([char_id[c] for c in "".join(texts_by_genre.values())])
    texts = {"joined": joined} | {f"shuffled {k}": np.array(rng.sample(list(joined), len(joined))) for k in range(LEARN_SHUFFLES)}
    halves = {"A": paras[::2], "B": paras[1::2]}
    queries = {h: query_sets(p, "syllable", "paragraph", class_id) for h, p in halves.items()}
    boosts = sounds.fresh_boosts()
    out = ["## convergence loop (syllable units, paragraph queries, all genres joined; learn on A, test on B)",
           "iteration | A real vs words shuffled | B held out vs words shuffled | B held out vs Chinese shuffled | top A queries kept | "
           "boosted pairs kept | strongest boosts | strongest cuts"]
    previous_top, previous_boosts = set(), set()
    for iteration in range(ITERATIONS + 1):
        score = sounds.scores(boosts, class_weights, char_weights)
        nulls = {h: [query_sets(p, "syllable", "paragraph", class_id, random.Random(100 * iteration + k)) for k in range(LEARN_SHUFFLES)]
                 for h, p in halves.items()}
        jobs = ([([q for q, *_ in queries[h]], "joined") for h in halves] + [([q for q, *_ in n], "joined") for h in halves for n in nulls[h]]
                + [([q for q, *_ in queries["B"]], f"shuffled {k}") for k in range(LEARN_SHUFFLES)])
        results = run_all(jobs, score, texts)
        real = dict(zip(halves, results[:2]))
        word_nulls = {"A": results[2:2 + LEARN_SHUFFLES], "B": results[2 + LEARN_SHUFFLES:2 + 2 * LEARN_SHUFFLES]}
        cells = [summary(real["A"], {"": word_nulls["A"]}), summary(real["B"], {"": word_nulls["B"]}),
                 summary(real["B"], {"": results[2 + 2 * LEARN_SHUFFLES:]})]
        cells = [c.split(" | ")[1].removeprefix(": ") for c in cells]
        boosts_new, top = learning_step(boosts, queries["A"], nulls["A"], joined, score, sounds)
        strongest, weakest, kept = boost_names(boosts, sounds)
        out.append(f"{iteration} | {' | '.join(cells)} | {len(top & previous_top)}/{len(top)} | {len(kept & previous_boosts)}/{len(kept)} | "
                   f"{strongest or '–'} | {weakest or '–'}")
        print(out[-1], file=sys.stderr)
        previous_top, previous_boosts, boosts = top, kept, boosts_new
    return out


if __name__ == "__main__":
    loop() if LOOP_FLAG in sys.argv else fuzzy() if FUZZY_FLAG in sys.argv else main()
