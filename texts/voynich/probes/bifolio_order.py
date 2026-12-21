#!/usr/bin/env python3
"""Evidence for the original leaf order from the text itself (ZL 3b page variables Q quire, B bifolio, P position).

1. bifolio uniformity: hand, Currier language and illustration type per bifolio
2. which page pairs share vocabulary beyond their section: same leaf (recto/verso), the inner and outer faces of a
   bifolio, pages facing in the current binding, against random pairs of the same section (illustration + language)
3. does vocabulary drift with the current order? similarity against distance in the current sequence, per section
4. strongest cross-bifolio links (mutual nearest bifolios) and a spectral seriation per section

usage: bifolio_order.py [--links N]"""
import argparse
import math
import random
import re
from collections import Counter, defaultdict

import numpy as np

from voynich_corpus import tokens

RANDOM_PAIRS = 4000
MIN_WORDS = 30  # pages with fewer words are too short to compare
SEED = 1
SECTION_NAMES = {"H": "herbal", "A": "astro", "Z": "zodiac", "B": "bio", "C": "cosmo", "P": "pharma", "S": "stars",
                 "T": "text"}


def load_pages():
    pages, order = {}, []
    for t in tokens():
        if t.folio not in pages:
            pages[t.folio] = dict(folio=t.folio, Q=t.Q, B=t.B, P=t.P, I=t.I, L=t.L, H=t.H, words=Counter())
            order.append(t.folio)
        pages[t.folio]["words"][t.word] += 1
    for index, folio in enumerate(order):
        leaf, side = re.match(r"f(\d+)([rv])", folio).groups() if folio[1].isdigit() else (folio, "r")
        pages[folio].update(index=index, leaf=leaf, side=side, bifolio=pages[folio]["Q"] + pages[folio]["B"],
                            section=pages[folio]["I"] + pages[folio]["L"])
    return pages, order


def tfidf(pages):
    document_frequency = Counter(w for p in pages.values() for w in p["words"])
    n = len(pages)
    for p in pages.values():
        vector = {w: c * math.log(n / document_frequency[w]) for w, c in p["words"].items()
                  if document_frequency[w] > 1}
        norm = math.sqrt(sum(v * v for v in vector.values())) or 1
        p["vector"] = {w: v / norm for w, v in vector.items()}


def cosine(a, b):
    if len(a) > len(b):
        a, b = b, a
    return sum(v * b.get(w, 0) for w, v in a.items())


def usable(p):
    return sum(p["words"].values()) >= MIN_WORDS


def bifolio_uniformity(pages):
    print("## 1. bifolio uniformity (hand / language / illustration)")
    by_bifolio = defaultdict(list)
    for p in pages.values():
        by_bifolio[p["bifolio"]].append(p)
    mixed = 0
    for key, members in by_bifolio.items():
        for field in "HLI":
            values = {m[field] for m in members if m[field] != "?"}
            if len(values) > 1:
                mixed += 1
                print(f"  {key:5} mixed {field}: " + " ".join(f"{m['folio']}={m[field]}" for m in members))
    print(f"  {len(by_bifolio)} bifolios (incl. single leaves), {mixed} field mixtures\n")
    return by_bifolio


def quire_map(by_bifolio):
    print("## 0. quire map in the current binding: bifolio = leaves language/hand/illustration, outer to inner")
    quires = defaultdict(list)
    for key, members in by_bifolio.items():
        quires[key[0]].append((key, members))
    for quire, bifolios in sorted(quires.items()):
        cells = []
        for key, members in sorted(bifolios, key=lambda kv: int(kv[0][1:])):
            leaves = "/".join(sorted({m["leaf"] for m in members}, key=lambda x: (len(x), x)))
            summary = lambda field: "".join(sorted({m[field] for m in members}))
            cells.append(f"{leaves} {summary('L')}{summary('H')}{summary('I')}")
        print(f"  Q{ord(quire) - 64:<2} " + " | ".join(cells))
    print()


def baseline(pages, rng):
    """mean similarity of random page pairs from the same section but different bifolios"""
    by_section = defaultdict(list)
    for p in pages.values():
        if usable(p):
            by_section[p["section"]].append(p)
    values = []
    sections = [s for s in by_section.values() if len(s) > 3]
    for _ in range(RANDOM_PAIRS):
        a, b = rng.sample(rng.choice(sections), 2)
        if a["bifolio"] != b["bifolio"]:
            values.append(cosine(a["vector"], b["vector"]))
    return values


def relation(a, b):
    if a["leaf"] == b["leaf"]:
        return "same leaf (recto/verso)"
    if a["bifolio"] == b["bifolio"]:
        first, second = sorted((a, b), key=lambda p: int(p["leaf"]) if p["leaf"].isdigit() else 0)
        inner = {first["side"], second["side"]} == {"v", "r"} and first["side"] != second["side"]
        if first["side"] == "v" and second["side"] == "r":
            return "bifolio inner faces"
        if first["side"] == "r" and second["side"] == "v":
            return "bifolio outer faces"
        return "bifolio other pairing" if not inner else "bifolio inner faces"
    return None


def pair_classes(pages, order, base):
    print("## 2. vocabulary shared by page pairs (tf-idf cosine; z against random same-section pairs, other bifolio)")
    mean, sd = np.mean(base), np.std(base)
    groups = defaultdict(list)
    usable_pages = [pages[f] for f in order if usable(pages[f])]
    for i, a in enumerate(usable_pages):
        for b in usable_pages[i + 1:]:
            if a["section"] != b["section"]:
                continue
            if kind := relation(a, b):
                groups[kind].append(cosine(a["vector"], b["vector"]))
    for previous, current in zip(order, order[1:]):
        a, b = pages[previous], pages[current]
        if usable(a) and usable(b) and a["section"] == b["section"] and a["side"] == "v" and b["side"] == "r":
            kind = "facing now, same bifolio" if a["bifolio"] == b["bifolio"] else "facing now, different bifolios"
            groups[kind].append(cosine(a["vector"], b["vector"]))
    print(f"  {'random same section':32} n={len(base):5}  mean {mean:.3f}")
    for kind, values in sorted(groups.items()):
        z = (np.mean(values) - mean) / (sd / math.sqrt(len(values)))
        print(f"  {kind:32} n={len(values):5}  mean {np.mean(values):.3f}  z {z:+.1f}")
    print()


def drift(pages, order, rng):
    print("## 3. does similarity fall with distance in the current order? (Spearman rho; permutation p for three nulls:")
    print("##    pages shuffled freely / quires shuffled as blocks / pages shuffled within their quire)")
    for section in sorted({p["section"] for p in pages.values()}):
        members = [pages[f] for f in order if pages[f]["section"] == section and usable(pages[f])]
        if len(members) < 10:
            continue
        similarity = np.array([[cosine(a["vector"], b["vector"]) for b in members] for a in members])
        rho = distance_correlation(similarity, list(range(len(members))))
        quires = [m["Q"] for m in members]
        nulls = [permutation_p(rho, similarity, lambda: rng.sample(range(len(members)), len(members))),
                 permutation_p(rho, similarity, lambda: shuffle_blocks(quires, rng)),
                 permutation_p(rho, similarity, lambda: shuffle_within(quires, rng))]
        name = SECTION_NAMES.get(section[0], section[0]) + " " + section[1:]
        print(f"  {name:12} pages {len(members):3} quires {len(set(quires)):2}  rho {rho:+.3f}  "
              f"p free {nulls[0]:.3f}  quire order {nulls[1]:.3f}  within quire {nulls[2]:.3f}")
    print()


def permutation_p(rho, similarity, permutation, rounds=200):
    shuffled = [distance_correlation(similarity, permutation()) for _ in range(rounds)]
    return (1 + sum(s <= rho for s in shuffled)) / (1 + rounds)


def shuffle_blocks(quires, rng):
    """positions after reordering whole quires, each keeping its internal order"""
    blocks = list(dict.fromkeys(quires))
    rng.shuffle(blocks)
    ranked = [i for block in blocks for i, q in enumerate(quires) if q == block]
    positions = [0] * len(quires)
    for position, i in enumerate(ranked):
        positions[i] = position
    return positions


def shuffle_within(quires, rng):
    """positions after shuffling pages inside each quire, quires staying in place"""
    positions = list(range(len(quires)))
    for block in set(quires):
        slots = [i for i, q in enumerate(quires) if q == block]
        values = [positions[i] for i in slots]
        rng.shuffle(values)
        for i, v in zip(slots, values):
            positions[i] = v
    return positions


def ranks(values):
    order = np.argsort(values)
    result = np.empty(len(values))
    result[order] = np.arange(len(values))
    return result


def distance_correlation(similarity, positions):
    n = len(positions)
    pairs = [(abs(positions[i] - positions[j]), similarity[i, j]) for i in range(n) for j in range(i + 1, n)]
    distance, value = map(np.array, zip(*pairs))
    return float(np.corrcoef(ranks(distance), ranks(value))[0, 1])


def bifolio_vectors(pages, by_bifolio):
    vectors = {}
    for key, members in by_bifolio.items():
        merged = Counter()
        for m in members:
            merged.update(m["vector"])
        norm = math.sqrt(sum(v * v for v in merged.values())) or 1
        vectors[key] = {w: v / norm for w, v in merged.items()}
    return vectors


def links_and_seriation(pages, order, by_bifolio, top):
    print("## 4. mutual nearest bifolios within a section, and spectral seriation")
    vectors = bifolio_vectors(pages, by_bifolio)
    section_of = {k: Counter(m["section"] for m in v).most_common(1)[0][0] for k, v in by_bifolio.items()}
    first_index = {k: min(m["index"] for m in v) for k, v in by_bifolio.items()}
    folios = {k: "/".join(sorted({m["leaf"] for m in v}, key=lambda x: (len(x), x))) for k, v in by_bifolio.items()}
    for section in sorted(set(section_of.values())):
        keys = sorted((k for k in by_bifolio if section_of[k] == section), key=first_index.get)
        if len(keys) < 4:
            continue
        matrix = np.array([[cosine(vectors[a], vectors[b]) if a != b else 0 for b in keys] for a in keys])
        nearest = matrix.argmax(axis=1)
        mutual = sorted({tuple(sorted((i, int(j)))) for i, j in enumerate(nearest) if nearest[j] == i},
                        key=lambda ij: -matrix[ij])
        name = SECTION_NAMES.get(section[0], section[0]) + " " + section[1:]
        print(f"  {name} ({len(keys)} bifolios): mutual nearest pairs (bifolio = leaves, cosine)")
        for i, j in mutual[:top]:
            same_quire = "same quire" if keys[i][0] == keys[j][0] else "other quire"
            print(f"    {keys[i]}={folios[keys[i]]:8} ~ {keys[j]}={folios[keys[j]]:8} {matrix[i, j]:.3f} {same_quire}")
        if len(keys) <= 6:
            for i, a in enumerate(keys):
                print(f"    {a}={folios[a]:8} " + " ".join(f"{matrix[i, j]:.2f}" for j in range(len(keys))))
        else:
            print(f"    mean off-diagonal cosine {matrix.sum() / (len(keys) ** 2 - len(keys)):.3f}")
        print(f"    seriation: {' '.join(keys[i] for i in seriation(matrix))}")
    print()


def seriation(matrix):
    """order by the Fiedler vector of the similarity graph's Laplacian"""
    laplacian = np.diag(matrix.sum(axis=1)) - matrix
    _, vectors = np.linalg.eigh(laplacian)
    return list(np.argsort(vectors[:, 1]))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--links", type=int, default=8)
    args = parser.parse_args()
    rng = random.Random(SEED)
    pages, order = load_pages()
    tfidf(pages)
    by_bifolio = bifolio_uniformity(pages)
    quire_map(by_bifolio)
    pair_classes(pages, order, baseline(pages, rng))
    drift(pages, order, rng)
    links_and_seriation(pages, order, by_bifolio, args.links)


if __name__ == "__main__":
    main()
