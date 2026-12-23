"""Copy-free decipherment, no parallel text (user 2026-12-23).
(A) Function words: Voynich words and Chinese grammar characters paired by a language-independent position profile, then
    checked by sound. (B) Joint decipherment after Snyder, Barzilay & Knight 2010, simplified: context vectors per corpus
    (PPMI + SVD), aligned by Procrustes, a word → character mapping scored by distribution and sound together.
One Voynich word = one character; its sound is its first readable syllable. Sound = graded similarity, best of six varieties.
Calibration: a Chinese genre text written in Hakka through our key with 30/60 % noise, deciphered against a different part
of the same genre. usage: PYTHONPATH=. python3 decipher.py   (writes decipher.out)"""
import random
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

import grammar as g
from chinese_varieties import CORE, readings
from freq_candidates import plain
from genre_patterns import genre_lines
from isomorph_cribs import FUZZY_VARIETIES, SCORE_BIAS, Sounds, glyphs, units
from read_aloud import eva_to_unicode, shown
from sequence_fit import DEFAULT_GENRE, GENRES
from sound_similarity import parts

SEED = 3
DECIPHERED_GENRES = (DEFAULT_GENRE, *(genre for genre in GENRES if genre != "all"))
FUNCTION_CHARACTERS = "之也以不其者而於于為所乃則曰此一二三及與又亦皆若無有是故如即當"
FUNCTION_MIN = 20  # a grammar character needs this many occurrences in the genre
PROFILE_WORDS = 60  # most frequent Voynich (or cipher) words offered to the function characters
VOCABULARY = 400  # words / characters with context vectors
EVALUATED = 100  # most frequent cipher words whose mapping is scored
DIMENSIONS = 30
ITERATIONS = 10
ANCHORS = 40
SOUND_WEIGHT = 1.
PERMUTATIONS = 1000
CALIBRATION_NOISE = (.3, .6)
CALIBRATION_CLASSES = 300  # most frequent Voynich syllables the planted Hakka text may use
TOP_SHOWN = 15
SMOOTHING = .5
OUT = Path(__file__).with_suffix(".out")


# ---------- corpora ----------

def voynich_halves(rng):
    """Voynich lines, and the same lines split by folio into a fitting half A and a held-out half B"""
    units_, _ = g.voynich()
    by_folio = defaultdict(lambda: defaultdict(list))
    for u in units_:
        by_folio[u["line"][0]][u["line"]].append(u["word"])
    folios = sorted(by_folio)
    rng.shuffle(folios)
    half = set(folios[:len(folios) // 2])
    lines = {f: [line for line in by_folio[f].values() if len(line) > 1] for f in folios}
    return ([line for f in folios if f in half for line in lines[f]],
            [line for f in folios if f not in half for line in lines[f]])


def chinese_lines(genre):
    return [list(run) for run in genre_lines(genre)]


def top(lines, count):
    return [w for w, _ in Counter(w for line in lines for w in line).most_common(count)]


def within_line_shuffled(lines, rng):
    return [rng.sample(line, len(line)) for line in lines]


def word_sound(word):
    found = units([word], "word")
    return found[0][0] if found else None


# ---------- profiles (step A) ----------

PROFILE_FEATURES = 15  # 5 positions, 4 left and 4 right neighbour classes, frequency, dispersion
DISPERSION_CHUNKS = 20


def profiles(lines, vocabulary):
    """language-independent profile per unit, standardised within the corpus: where in the line it stands, how frequent its
    neighbours are, its own frequency and how evenly it spreads over the text"""
    counts = Counter(w for line in lines for w in line)
    rank = {w: r for r, (w, _) in enumerate(counts.most_common())}
    index = {w: k for k, w in enumerate(vocabulary)}
    features = np.zeros((len(vocabulary), PROFILE_FEATURES))
    chunk_counts = np.zeros((len(vocabulary), DISPERSION_CHUNKS))

    def neighbour(w):
        return 0 if w is None else 1 if rank[w] < 10 else 2 if rank[w] < 100 else 3
    for n_line, line in enumerate(lines):
        n = len(line)
        for i, w in enumerate(line):
            if w not in index:
                continue
            row = features[index[w]]
            row[0 if i == 0 else 4 if i == n - 1 else 1 if i == 1 else 3 if i == n - 2 else 2] += 1
            row[5 + neighbour(line[i - 1] if i else None)] += 1
            row[9 + neighbour(line[i + 1] if i < n - 1 else None)] += 1
            chunk_counts[index[w], n_line * DISPERSION_CHUNKS // len(lines)] += 1
    total = np.array([counts[w] for w in vocabulary], float)
    features[:, :13] /= total[:, None]
    features[:, 13] = np.log(total / sum(counts.values()))
    features[:, 14] = chunk_counts.std(axis=1) / chunk_counts.mean(axis=1)
    return (features - features.mean(axis=0)) / (features.std(axis=0) + 1e-9)


def profile_similarity(cipher_lines, cipher_vocabulary, reference_lines, reference_vocabulary):
    """− euclidean distance between profiles, each corpus standardised on its own vocabulary"""
    a, b = profiles(cipher_lines, cipher_vocabulary), profiles(reference_lines, reference_vocabulary)
    return -np.sqrt(((a[:, None, :] - b[None, :, :]) ** 2).sum(axis=2))


def greedy_pairs(similarity):
    """one-to-one pairs, best first (a greedy stand-in for the Hungarian assignment)"""
    pairs, used_rows, used_columns = [], set(), set()
    for flat_index in np.argsort(-similarity, axis=None):
        i, j = divmod(int(flat_index), similarity.shape[1])
        if i not in used_rows and j not in used_columns:
            pairs.append((i, j))
            used_rows.add(i)
            used_columns.add(j)
    return pairs


def permutation_z(real, null):
    return (real - statistics.mean(null)) / (statistics.pstdev(null) or 1)


def function_words(cipher_lines, reference_lines, sound, rng):
    """step A: pair the grammar characters with cipher words by profile, then ask whether the pairs sound alike"""
    cipher_vocabulary = top(cipher_lines, PROFILE_WORDS)
    char_counts = Counter(c for line in reference_lines for c in line)
    function = [c for c in FUNCTION_CHARACTERS if char_counts[c] >= FUNCTION_MIN]
    similarity = profile_similarity(cipher_lines, cipher_vocabulary, reference_lines, function)
    pairs = greedy_pairs(similarity)
    heard = np.array([[sound(w, c) for c in function] for w in cipher_vocabulary])
    real = statistics.mean(heard[i, j] for i, j in pairs)
    null = []
    for _ in range(PERMUTATIONS):
        rows = rng.sample(range(len(cipher_vocabulary)), len(function))
        null.append(statistics.mean(heard[rows[j], j] for j in range(len(function))))
    flat_profile, flat_sound = similarity.ravel(), heard.ravel()
    correlation = np.corrcoef(flat_profile, flat_sound)[0, 1]
    null_correlation = [np.corrcoef(flat_profile, heard[rng.sample(range(len(heard)), len(heard))].ravel())[0, 1] for _ in range(200)]
    return {"pairs": [(cipher_vocabulary[i], function[j], heard[i, j], similarity[i, j]) for i, j in pairs],
            "sound z": permutation_z(real, null), "mean sound": real,
            "correlation": correlation, "correlation z": permutation_z(correlation, null_correlation)}


# ---------- context vectors and alignment (step B) ----------

def vectors(lines, vocabulary):
    """PPMI over left and right neighbours, reduced by SVD, rows normalised"""
    index = {w: k for k, w in enumerate(vocabulary)}
    n = len(vocabulary)
    counts = np.zeros((n, 2 * n))
    for line in lines:
        for a, b in zip(line, line[1:]):
            if a in index and b in index:
                counts[index[a], n + index[b]] += 1
                counts[index[b], index[a]] += 1
    total = counts.sum()
    expected = counts.sum(axis=1, keepdims=True) * counts.sum(axis=0, keepdims=True) / total
    with np.errstate(divide="ignore", invalid="ignore"):
        ppmi = np.nan_to_num(np.maximum(np.log(counts / expected), 0))
    u, s, _ = np.linalg.svd(ppmi, full_matrices=False)
    x = u[:, :DIMENSIONS] * np.sqrt(s[:DIMENSIONS])
    x -= x.mean(axis=0)
    return x / (np.linalg.norm(x, axis=1, keepdims=True) + 1e-9)


def standardised(m):
    return (m - m.mean()) / (m.std() + 1e-9)


def procrustes(x, y, pairs):
    rows, columns = zip(*pairs)
    u, _, vt = np.linalg.svd(x[list(rows)].T @ y[list(columns)])
    return u @ vt


def mutual_best(score, count):
    best_column, best_row = score.argmax(axis=1), score.argmax(axis=0)
    mutual = [(i, int(j)) for i, j in enumerate(best_column) if best_row[j] == i]
    mutual.sort(key=lambda p: -score[p])
    if len(mutual) < count // 2:
        mutual = greedy_pairs(score)
    return mutual[:count]


def decipher(cipher_lines, reference_lines, sound_matrix_of, sound_weight, rng=None):
    """the mapping cipher word → reference character (a dict), with the anchors' change per iteration"""
    cipher_vocabulary, reference_vocabulary = top(cipher_lines, VOCABULARY), top(reference_lines, VOCABULARY)
    x, y = vectors(cipher_lines, cipher_vocabulary), vectors(reference_lines, reference_vocabulary)
    heard = standardised(sound_matrix_of(cipher_vocabulary, reference_vocabulary))
    if rng:  # null: the sound prior belongs to other cipher words
        heard = heard[rng.sample(range(len(heard)), len(heard))]
    seed = standardised(profile_similarity(cipher_lines, cipher_vocabulary, reference_lines, reference_vocabulary)) + sound_weight * heard
    anchors = mutual_best(seed, ANCHORS)
    stability = []
    for _ in range(ITERATIONS):
        score = standardised(x @ procrustes(x, y, anchors) @ y.T) + sound_weight * heard
        new = mutual_best(score, ANCHORS)
        stability.append(len(set(new) & set(anchors)) / len(anchors))
        anchors = new
    mapping = {cipher_vocabulary[i]: reference_vocabulary[int(j)] for i, j in enumerate(score.argmax(axis=1))}
    return mapping, stability, cipher_vocabulary


class Bigrams:
    def __init__(self, lines):
        self.pairs = Counter((a, b) for line in lines for a, b in zip(line, line[1:]))
        self.left = Counter(a for line in lines for a in line[:-1])
        self.size = len({c for line in lines for c in line})

    def score(self, translated):
        logs = [np.log2((self.pairs[a, b] + SMOOTHING) / (self.left[a] + SMOOTHING * self.size))
                for line in translated for a, b in zip(line, line[1:]) if a and b]
        return statistics.mean(logs) if logs else float("nan")


def translated(lines, mapping):
    return [[mapping.get(w) for w in line] for line in lines]


def heldout_z(mapping, heldout_lines, bigrams, rng):
    """bigram fit of the held-out half translated by the mapping vs by the same characters permuted over the words"""
    real = bigrams.score(translated(heldout_lines, mapping))
    words = list(mapping)
    null = []
    for _ in range(200):
        shuffled = dict(zip(words, rng.sample([mapping[w] for w in words], len(words))))
        null.append(bigrams.score(translated(heldout_lines, shuffled)))
    return permutation_z(real, null)


def agreement_z(mapping_a, mapping_b, words, rng):
    """do the two halves, fitted apart, map the same words to the same characters?"""
    shared = [w for w in words if w in mapping_a and w in mapping_b]
    real = statistics.mean(mapping_a[w] == mapping_b[w] for w in shared)
    targets = [mapping_b[w] for w in shared]
    null = [statistics.mean(mapping_a[w] == t for w, t in zip(shared, rng.sample(targets, len(targets)))) for _ in range(PERMUTATIONS)]
    return real, permutation_z(real, null)


def mapped_sound_z(mapping, words, sound, rng):
    """mean sound similarity of the mapped pairs vs the same characters permuted over the words"""
    words = [w for w in words if w in mapping]
    real = statistics.mean(sound(w, mapping[w]) for w in words)
    targets = [mapping[w] for w in words]
    null = [statistics.mean(sound(w, t) for w, t in zip(words, rng.sample(targets, len(targets)))) for _ in range(PERMUTATIONS)]
    return real, permutation_z(real, null)


# ---------- sounds ----------

class Hearing:
    """sound similarity between a cipher unit (Voynich word or planted syllable) and a character, cached per syllable"""

    def __init__(self, syllables, characters):
        self.syllables = sorted(syllables)
        self.row = {s: k for k, s in enumerate(self.syllables)}
        self.column = {c: k for k, c in enumerate(characters)}
        sounds = Sounds(self.syllables, list(characters))
        self.tables = sounds.tables
        self.matrix = sounds.scores(sounds.fresh_boosts(), np.ones(len(self.syllables)), np.ones(len(characters))) + SCORE_BIAS
        self.sound_of = {}

    def syllable(self, unit):
        if unit not in self.sound_of:
            self.sound_of[unit] = unit if unit in self.row else word_sound(unit)
        return self.sound_of[unit]

    def __call__(self, unit, character):
        s = self.syllable(unit)
        return float(self.matrix[self.row[s], self.column[character]]) if s in self.row and character in self.column else 0.

    def matrix_of(self, cipher_vocabulary, reference_vocabulary):
        return np.array([[self(w, c) for c in reference_vocabulary] for w in cipher_vocabulary])


def hakka_encoder(classes, characters):
    """character → the Voynich syllable our key would write for its Hakka reading (None when unread)"""
    hakka = readings(CORE["Hakka (Meixian, 1900s)"])
    best = {}
    for c in characters:
        if c not in hakka:
            continue
        reading = plain(hakka[c], "K")
        if reading not in best:
            scored = [(np.prod([p[-1] for p in found]), s) for s in classes if (found := parts(s, "K", *reading))]
            best[reading] = max(scored)[1] if scored else None
    return {c: best[plain(hakka[c], "K")] for c in characters if c in hakka}


def planted(lines, encoder, pool, noise, rng):
    return [[rng.choice(pool) if rng.random() < noise else encoder[c] for c in line if encoder.get(c)] for line in lines]


def supervised_transfer(cipher, reference, encoder):
    """power check of the context part alone: Procrustes from half of the true pairs, then share of the other half whose true
    character is among the 10 nearest (chance = 10 / vocabulary)"""
    cipher_vocabulary, reference_vocabulary = top(cipher, VOCABULARY), top(reference, VOCABULARY)
    x, y = vectors(cipher, cipher_vocabulary), vectors(reference, reference_vocabulary)
    truth = {}
    for k, c in enumerate(reference_vocabulary):  # each cipher type → the most frequent character written that way
        if encoder.get(c) in cipher_vocabulary:
            truth.setdefault(encoder[c], k)
    pairs = [(cipher_vocabulary.index(w), k) for w, k in truth.items()]
    random.Random(SEED).shuffle(pairs)
    train, test = pairs[:len(pairs) // 2], pairs[len(pairs) // 2:]
    similarity = x @ procrustes(x, y, train) @ y.T
    return len(train), statistics.mean(j in np.argsort(-similarity[i])[:10] for i, j in test), 10 / len(reference_vocabulary)


# ---------- report ----------

def run(name, fit, heldout, reference, hearing, rng, sound_weight=SOUND_WEIGHT, truth=None):
    """one decipherment: fits half A and half B apart, scores the held-out half, sound agreement and stability"""
    bigrams = Bigrams(reference)
    row = {"name": name}
    mapping_distribution, _, vocabulary = decipher(fit, reference, hearing.matrix_of, 0.)
    row["sound of distribution-only mapping"] = mapped_sound_z(mapping_distribution, vocabulary[:EVALUATED], hearing, rng)
    mapping, stability, vocabulary = decipher(fit, reference, hearing.matrix_of, sound_weight)
    other, _, _ = decipher(heldout, reference, hearing.matrix_of, sound_weight)
    permuted, _, _ = decipher(fit, reference, hearing.matrix_of, sound_weight, rng)
    row["stability"] = stability[-1]
    row["held-out z"] = heldout_z(mapping, heldout, bigrams, rng)
    row["held-out z, sound prior permuted"] = heldout_z(permuted, heldout, bigrams, rng)
    row["A/B agreement"] = agreement_z(mapping, other, vocabulary[:EVALUATED], rng)
    row["A/B agreement, distribution only"] = agreement_z(mapping_distribution, decipher(heldout, reference, hearing.matrix_of, 0.)[0], vocabulary[:EVALUATED], rng)
    if truth:
        words = [w for w in vocabulary[:EVALUATED] if w in mapping]
        row["recovered"] = statistics.mean(truth.get(mapping[w]) == w for w in words)
        row["recovered, distribution only"] = statistics.mean(truth.get(mapping_distribution[w]) == w for w in words)
        targets = [c for c in Counter(c for line in reference for c in line)]
        row["recovered by chance"] = statistics.mean(statistics.mean(truth.get(c) == w for c in targets) for w in words)
    row["mapping"], row["vocabulary"] = mapping, vocabulary
    return row


COLUMNS = ("held-out z", "held-out z, sound prior permuted", "A/B agreement", "A/B agreement, distribution only",
           "sound of distribution-only mapping", "stability")


def table_rows(rows, extra=()):
    columns = (*COLUMNS, *extra)
    out = ["| run | " + " | ".join(columns) + " |", "|---" * (len(columns) + 1) + "|"]
    for row in rows:
        cells = [f"{row[c]:+.1f}" if c.endswith(" z") or c.endswith("permuted") else
                 f"{row[c][0]:.3f} (z {row[c][1]:+.1f})" if isinstance(row[c], tuple) else f"{row[c]:.3f}" for c in columns]
        out.append(f"| {row['name']} | " + " | ".join(cells) + " |")
    return out


def shown_mapping(row, hearing, table):
    out = []
    for w in row["vocabulary"][:TOP_SHOWN]:
        c = row["mapping"][w]
        heard = " / ".join(hearing.tables[v].get(c, "–") for v in FUZZY_VARIETIES)
        out.append(f"- {w} {glyphs(w, table)} {shown(w)} → {c} ({heard}); sound {hearing(w, c):+.2f}")
    return out


def main():
    rng = random.Random(SEED)
    random.seed(SEED)
    table = eva_to_unicode()
    half_a, half_b = voynich_halves(rng)
    voynich = half_a + half_b
    references = {genre: chinese_lines(genre) for genre in DECIPHERED_GENRES}
    syllable_counts = Counter(s for line in voynich for w in line for s, _ in units([w], "syllable"))
    classes = [s for s, _ in syllable_counts.most_common(CALIBRATION_CLASSES)]
    characters = sorted({c for lines in references.values() for half in (lines, lines[:len(lines) // 2])
                         for c in top(half, VOCABULARY)} | set(FUNCTION_CHARACTERS))
    word_sounds = {word_sound(w) for half in (voynich, half_a, half_b) for w in top(half, max(VOCABULARY, PROFILE_WORDS))} - {None}
    print(f"sound matrix: {len(word_sounds | set(classes))} syllables x {len(characters)} characters", file=sys.stderr)
    hearing = Hearing(word_sounds | set(classes), characters)
    encoder = hakka_encoder(classes, characters)
    pool = [s for s, n in syllable_counts.items() if s in classes for _ in range(n)]

    out = [__doc__.split("\n")[0], "", f"Voynich {len(voynich)} lines, halves by folio {len(half_a)}/{len(half_b)}. Medical sampled "
           f"to {len(references[DEFAULT_GENRE])} phrases. Function characters with ≥{FUNCTION_MIN} occurrences, {PROFILE_WORDS} most "
           f"frequent cipher words. Vectors: {VOCABULARY} units, ±1 neighbours, PPMI, SVD {DIMENSIONS}. {ITERATIONS} Procrustes "
           f"rounds on {ANCHORS} mutual-best anchors; score = standardised cosine + {SOUND_WEIGHT} × standardised sound. z against "
           f"{PERMUTATIONS} permutations (200 for held-out and correlation).", ""]

    out += ["## A Function words by position profile, then sound", "",
            "| cipher | reference | sound z of the pairs | profile~sound correlation (z) |", "|---|---|---|---|"]
    details = []
    for genre, reference in references.items():
        cut = len(reference) // 2
        cipher_sets = {"Voynich": voynich, "Voynich shuffled within lines": within_line_shuffled(voynich, rng)}
        cipher_sets |= {f"planted Hakka {noise:.0%}": planted(reference[cut:], encoder, pool, noise, rng) for noise in CALIBRATION_NOISE}
        for name, cipher in cipher_sets.items():
            result = function_words(cipher, reference[:cut] if name.startswith("planted") else reference, hearing, rng)
            out.append(f"| {name} | {genre} | {result['sound z']:+.1f} | {result['correlation']:+.3f} ({result['correlation z']:+.1f}) |")
            if name == "Voynich":
                details += [f"### {genre}: Voynich word ↔ grammar character (best profile first)", ""]
                details += [f"- {w} {glyphs(w, table)} {shown(w)} ↔ {c} ({' / '.join(hearing.tables[v].get(c, '–') for v in FUZZY_VARIETIES)}); "
                            f"sound {s:+.2f}" for w, c, s, _ in result["pairs"][:TOP_SHOWN]] + [""]
        print(f"A {genre} done", file=sys.stderr)
    out += ["", *details]

    out += ["## B Joint decipherment", "",
            "held-out z: bigram fit of half B translated by the mapping fitted on half A, against the mapping's characters "
            "permuted over the words. A/B agreement: share of the top words that the two halves, fitted apart, map to the same "
            "character. sound of distribution-only mapping: do the pairs found by context alone sound alike?", ""]
    rows, calibration = [], []
    for genre, reference in references.items():
        cut = len(reference) // 2
        rows.append(run(f"Voynich / {genre}", half_a, half_b, reference, hearing, rng))
        shuffled_a, shuffled_b = within_line_shuffled(half_a, rng), within_line_shuffled(half_b, rng)
        rows.append(run(f"Voynich shuffled within lines / {genre}", shuffled_a, shuffled_b, reference, hearing, rng))
        for noise in CALIBRATION_NOISE:
            cipher = planted(reference[cut:], encoder, pool, noise, rng)
            calibration.append(run(f"planted Hakka {noise:.0%} / {genre}", cipher[::2], cipher[1::2], reference[:cut], hearing, rng,
                                   truth=encoder))
        print(f"B {genre} done", file=sys.stderr)
    out += table_rows(rows) + ["", "### Calibration", ""]
    out += table_rows(calibration, ("recovered", "recovered, distribution only", "recovered by chance")) + [""]
    out += ["### Power of the context part: Procrustes from true anchors", "",
            "| planted text | true anchors | held-out pairs with the true character in the top 10 | chance |", "|---|---|---|---|"]
    for genre, reference in references.items():
        cut = len(reference) // 2
        for noise in (0., *CALIBRATION_NOISE):
            anchors, found, chance = supervised_transfer(planted(reference[cut:], encoder, pool, noise, rng), reference[:cut], encoder)
            out.append(f"| Hakka {noise:.0%} / {genre} | {anchors} | {found:.2f} | {chance:.3f} |")
    out.append("")
    for row in rows:
        if row["name"].startswith("Voynich /"):
            out += [f"### {row['name']}: top words", "", *shown_mapping(row, hearing, table), ""]
    OUT.write_text("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
