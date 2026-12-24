#!/usr/bin/env python3
"""Function words found from structure alone, language-blind (user 2026-12-22: "treat it as an unknown language and
infer things from the structure, like and or particles").

The same pipeline runs on Latin (Caesar) and Chinese (西遊記, one character = one word, clauses as lines) as
calibration, then on the Voynich text (lines as lines, folios as pages):
  evenness   Gries' DP over pages: 0 = spread like the text itself (function words), 1 = all in one page
  classes    the frequent words clustered by their left and right neighbours alone (k-means, Hellinger, cosine)
  joins      for a word between two neighbours: how often both neighbours fall in the same class, over the rate
             expected from the classes' frequencies at those positions; a connective "X and Y" joins likes (> 1)
  position   share at line start and line end
  spelling   how much more often two words of one class share their first two letters than two words at random:
             near 1 when classes are grammatical (Latin in/ad/ex/per), high when they are spelling families

usage: PYTHONPATH=. python3 function_words.py"""
import random
import re
from collections import Counter, defaultdict

import numpy as np

from entropy_languages import CHINESE, LATIN, body
from voynich_corpus import stem_tokens

SEED = 1
VOCABULARY = 300  # most frequent words clustered
CONTEXT = 100  # most frequent words used as neighbour features
CLASSES = 12
KMEANS_RESTARTS = 10
SHOWN = 25  # most frequent words reported
SPELLING_START = 2  # letters compared by the spelling measure
PAGE_LINES = 30  # lines per page for the calibration texts
START, END = "<", ">"
CHINESE_CLAUSE = re.compile(r"[\u4e00-\u9fff]+")
LATIN_SENTENCE = re.compile(r"[.;:?!]")


def voynich_lines():
    lines = defaultdict(list)
    for t in stem_tokens():
        lines[(t.folio, t.line)].append(t.word)
    return [(folio, words) for (folio, _), words in lines.items()]


def paged(lines):
    return [(i // PAGE_LINES, words) for i, words in enumerate(lines) if words]


def latin_lines():
    return paged([re.findall(r"[a-z]+", s) for s in LATIN_SENTENCE.split(body(LATIN).lower())])


def chinese_lines():
    return paged([list(clause) for clause in CHINESE_CLAUSE.findall(body(CHINESE["西遊記"]))])


def kmeans(vectors, rng):
    best, best_inertia = None, np.inf
    for _ in range(KMEANS_RESTARTS):
        centres = vectors[rng.sample(range(len(vectors)), CLASSES)]
        for _ in range(100):
            labels = np.argmax(vectors @ centres.T, axis=1)
            new = np.array([vectors[labels == k].sum(0) if (labels == k).any() else centres[k] for k in range(CLASSES)])
            new /= np.linalg.norm(new, axis=1, keepdims=True)
            if np.allclose(new, centres):
                break
            centres = new
        inertia = -(vectors * centres[labels]).sum()
        if inertia < best_inertia:
            best, best_inertia = labels, inertia
    return best


def word_classes(lines, rng):
    counts = Counter(w for _, words in lines for w in words)
    vocabulary = [w for w, _ in counts.most_common(VOCABULARY)]
    features = [START, END] + [w for w, _ in counts.most_common(CONTEXT)]
    feature_index = {f: i for i, f in enumerate(features)}
    row = {w: i for i, w in enumerate(vocabulary)}
    left, right = np.zeros((len(vocabulary), len(features))), np.zeros((len(vocabulary), len(features)))
    for _, words in lines:
        padded = [START] + words + [END]
        for i in range(1, len(padded) - 1):
            if padded[i] in row:
                if padded[i - 1] in feature_index:
                    left[row[padded[i]], feature_index[padded[i - 1]]] += 1
                if padded[i + 1] in feature_index:
                    right[row[padded[i]], feature_index[padded[i + 1]]] += 1
    profile = lambda m: np.sqrt(m / np.maximum(m.sum(1, keepdims=True), 1))
    vectors = np.hstack([profile(left), profile(right)])
    vectors /= np.maximum(np.linalg.norm(vectors, axis=1, keepdims=True), 1e-12)
    return dict(zip(vocabulary, kmeans(vectors, rng))), counts


def dispersion(lines, counts):
    """Gries' DP of every word over the pages"""
    page_size, per_page = Counter(), defaultdict(Counter)
    for page, words in lines:
        page_size[page] += len(words)
        for w in words:
            per_page[w][page] += 1
    total = sum(page_size.values())
    return {w: 0.5 * sum(abs(per_page[w][p] / n - size / total) for p, size in page_size.items())
            for w, n in counts.most_common(SHOWN)}


def joins(lines, classes):
    """word → (same-class neighbour pairs / expected, pairs seen)"""
    same, seen, left_classes, right_classes = Counter(), Counter(), Counter(), Counter()
    for _, words in lines:
        for a, w, b in zip(words, words[1:], words[2:]):
            if a in classes and b in classes:
                seen[w] += 1
                same[w] += classes[a] == classes[b]
                left_classes[classes[a]] += 1
                right_classes[classes[b]] += 1
    n_left, n_right = sum(left_classes.values()), sum(right_classes.values())
    expected = sum(left_classes[c] / n_left * right_classes[c] / n_right for c in left_classes)
    return {w: (same[w] / seen[w] / expected, seen[w]) for w in seen}


def spelling_families(classes):
    """same-start rate within classes over the rate among all pairs of clustered words"""
    words = list(classes)
    pairs = [(a, b) for i, a in enumerate(words) for b in words[i + 1:]]
    alike = lambda a, b: a[:SPELLING_START] == b[:SPELLING_START]
    inside = [alike(a, b) for a, b in pairs if classes[a] == classes[b]]
    overall = np.mean([alike(a, b) for a, b in pairs])
    return np.mean(inside) / overall if overall else float("nan")


def report(title, lines, rng):
    classes, counts = word_classes(lines, rng)
    evenness, joined = dispersion(lines, counts), joins(lines, classes)
    starts = Counter(words[0] for _, words in lines)
    ends = Counter(words[-1] for _, words in lines)
    total = sum(counts.values())
    print(f"\n{title}: {total} words, {len(lines)} lines; classes as spelling families: "
          f"{spelling_families(classes):.2f}× (1 = not at all); {SHOWN} most frequent, most even first")
    print(f"{'word':10} {'share':>6} {'DP':>5} {'class':>5} {'joins likes':>11} {'start':>6} {'end':>6}")
    for w in sorted(evenness, key=evenness.get):
        ratio, n = joined.get(w, (float("nan"), 0))
        print(f"{w:10} {counts[w] / total:6.2%} {evenness[w]:5.2f} {classes[w]:5d} {ratio:8.2f} ({n:>4})"
              f" {starts[w] / counts[w]:6.1%} {ends[w] / counts[w]:6.1%}")
    members = defaultdict(list)
    for w, _ in counts.most_common(VOCABULARY):
        members[classes[w]].append(w)
    print("classes (most frequent members):")
    for k in sorted(members, key=lambda k: -sum(counts[w] for w in members[k])):
        print(f"  {k:2d}: " + " ".join(members[k][:14]))


def main():
    rng = random.Random(SEED)
    for title, lines in [("Latin (Caesar)", latin_lines()), ("Chinese (西遊記, characters)", chinese_lines()),
                         ("Voynich", voynich_lines())]:
        report(title, lines, rng)


if __name__ == "__main__":
    main()
