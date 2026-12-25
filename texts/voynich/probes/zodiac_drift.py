#!/usr/bin/env python3
"""The zodiac labels change their endings after f72r3 (main session: -ar -al -am -aiin 35-55 % before, 7-26 % after).
Is it only the ending, or the vowel strokes of the whole word (a against e)? Is it a step or a drift? Does the running
text in the rings of the same pages change along? One hand (4) wrote all twelve pages.
Then the star labels of f68, partly with e: do they look like the late zodiac labels (main session's question)? Words are
matched with one sign of difference, against equally many labels from each group.
Last, whether the labels take their words from the ring text of their own half of the zodiac."""
import random
from collections import defaultdict

from voynich_corpus import tokens

PAGES = "f70v2 f70v1 f71r f71v f72r1 f72r2 f72r3 f72v3 f72v2 f72v1 f73r f73v".split()  # month order, Pisces first
SIGNS = "Pisces Aries Aries Taurus Taurus Gemini Cancer Leo Virgo Libra Scorpio Sagittarius".split()
LAST_EARLY = "f72r3"
STAR_PAGES, SEED, ROUNDS, SHORTEST = ("f68r1", "f68r2", "f68r3"), 11, 500, 4
RING_ROUNDS = 40
SKY = ("f67", "f68", "f69")
KINDS = {"L": "labels", "C": "ring text"}
MEASURES = {"a": lambda w: "a" in w, "e": lambda w: "e" in w, "eo": lambda w: "eo" in w,
            "a-ending": lambda w: w.endswith(("ar", "al", "am", "aiin", "ain")), "-y": lambda w: w.endswith("y"),
            "-dy": lambda w: w.endswith("dy"), "ch/sh": lambda w: "ch" in w or "sh" in w, "ot-": lambda w: w.startswith("ot"), "ok-": lambda w: w.startswith("ok"), "ee/oe-": lambda w: w.startswith(("ee", "oe"))}


def near(a, b):
    """the same but for one sign changed, added or left out"""
    if len(a) < len(b):
        a, b = b, a
    if len(a) == len(b):
        return sum(x != y for x, y in zip(a, b)) <= 1
    return len(a) == len(b) + 1 and any(a[:i] + a[i + 1:] == b for i in range(len(a)))


def star_labels():
    labels = defaultdict(list)
    for t in tokens():
        if t.locus == "L":
            labels[t.folio].append(t.word)
    border = PAGES.index(LAST_EARLY) + 1
    stars = [w for p in STAR_PAGES for w in labels[p]]
    groups = {"early zodiac (Pisces-Cancer)": [w for p in PAGES[:border] for w in labels[p]],
              "late zodiac (Leo-Sagittarius)": [w for p in PAGES[border:] for w in labels[p]],
              "plant, jar and bath labels": [w for p, x in labels.items() if p not in PAGES and not p.startswith(SKY)
                                             for w in x]}
    print(f"{'group':32}{'words':>6}" + "".join(f"{m:>9}" for m in MEASURES))
    for name, seen in {"star labels f68r": stars, **groups}.items():
        print(f"{name:32}{len(seen):6}" + "".join(f"{sum(map(t, seen)) / len(seen):9.0%}" for t in MEASURES.values()))
    rng, size = random.Random(SEED), min(map(len, groups.values()))
    long_stars = [w for w in stars if len(w) >= SHORTEST]
    print(f"\nstar labels of {SHORTEST}+ signs with a near match among {size} labels of the group:")
    for name, seen in groups.items():
        for kind, chosen in (("with e", [w for w in long_stars if "e" in w]), ("without e", [w for w in long_stars if "e" not in w])):
            hits = sum(any(near(w, v) for v in some) for _ in range(ROUNDS)
                       for some in [rng.sample(seen, size)] for w in chosen) / ROUNDS
            print(f"   {name:32} {kind:10} {hits:4.1f} of {len(chosen)}")
    print("\nstar labels with e and their near matches (early | late):")
    for w in long_stars:
        if "e" in w:
            print(f"   {w:14}", " | ".join(" ".join(sorted({v for v in groups[g] if near(w, v)})) or "-" for g in list(groups)[:2]))


def labels_in_ring_text():
    border = PAGES.index(LAST_EARLY) + 1
    halves = {"early": PAGES[:border], "late": PAGES[border:]}
    words = {(kind, half): [t.word for t in tokens() if t.locus == kind and t.folio in pages and len(t.word) >= SHORTEST]
             for half, pages in halves.items() for kind in KINDS}
    rng, size = random.Random(SEED), min(len(words["C", half]) for half in halves)
    print(f"\nlabels of {SHORTEST}+ signs found among {size} ring-text words of each half (the same word | one sign off or less):")
    for half in halves:
        for other in halves:
            seen = words["L", half]
            same = close = 0
            for _ in range(RING_ROUNDS):
                ring = set(rng.sample(words["C", other], size))
                same += sum(w in ring for w in seen)
                close += sum(any(near(w, v) for v in ring) for w in seen)
            print(f"   {half:5} labels ({len(seen)}) in {other:5} ring text: {same / RING_ROUNDS / len(seen):4.0%} | "
                  f"{close / RING_ROUNDS / len(seen):4.0%}")
    for half in halves:
        ring = set(words["C", "early"] + words["C", "late"])
        print(f"   {half} labels that also stand in ring text: " + " ".join(sorted({w for w in words["L", half] if w in ring})))


def label_or_text():
    """are the early labels written like other labels, the late ones like running text?"""
    border = PAGES.index(LAST_EARLY) + 1
    long_words = [t for t in tokens() if len(t.word) >= SHORTEST]
    zodiac = {"early": PAGES[:border], "late": PAGES[border:]}
    sources = {"plant, jar and bath labels": [t.word for t in long_words if t.locus == "L" and t.folio not in PAGES
                                              and not t.folio.startswith(SKY)],
               "zodiac ring text": [t.word for t in long_words if t.locus == "C" and t.folio in PAGES],
               "running text": [t.word for t in long_words if t.locus == "P"]}
    rng, size = random.Random(SEED), min(map(len, sources.values()))
    print(f"\nzodiac labels with a near match among {size} words of:")
    for name, source in sources.items():
        shares = []
        for pages in zodiac.values():
            seen = [t.word for t in long_words if t.locus == "L" and t.folio in pages]
            hits = sum(any(near(w, v) for v in ring) for _ in range(RING_ROUNDS)
                       for ring in [set(rng.sample(source, size))] for w in seen)
            shares.append(hits / RING_ROUNDS / len(seen))
        print(f"   {name:28} early {shares[0]:4.0%}   late {shares[1]:4.0%}")


def main():
    words = defaultdict(list)
    for t in tokens():
        if t.folio in PAGES and t.locus in KINDS:
            words[t.locus, t.folio].append(t.word)
    for kind, name in KINDS.items():
        print(f"{name}: share of words with …\n{'page':18}{'words':>6}" + "".join(f"{m:>9}" for m in MEASURES))
        for page, sign in zip(PAGES, SIGNS):
            seen = words[kind, page]
            print(f"{page + ' ' + sign:18}{len(seen):6}" + "".join(
                f"{sum(map(test, seen)) / max(len(seen), 1):9.0%}" for test in MEASURES.values()))
        print()
    star_labels()
    labels_in_ring_text()
    label_or_text()


if __name__ == "__main__":
    main()
