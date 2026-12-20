#!/usr/bin/env python3
"""Four sound-free angles on Voynich phonetics, each looking for a Chinese-shaped regularity.
1. template(): herbal entries in Chinese materia medica follow name, 味 taste, 性 temperature, 毒 toxicity, 主治 …:
   words that recur near the start of many herbal pages are candidates for such fixed words.
2. particles(): words bound to line or paragraph ends (candidates for 也 矣) or starts (曰 夫 …).
3. swaps(): glyphs that replace each other in otherwise identical words; frequent swaps = close sounds.
4. codas(): shares of the word-ending classes, and which endings share an onset profile (Middle Chinese pairs
   -m/-p, -n/-t, -ng/-k by place)."""
import math
from collections import Counter, defaultdict
from itertools import combinations
from onset_coda import pairs
from voynich_corpus import glyphs, tokens

TEMPLATE_LINES = 2  # lines of a herbal page counted as its "entry head"
MIN_PAGES, MIN_COUNT, SHOWN = 8, 50, 15
CORE = set("oaydlrsktpfchqeinm")


def ratio_table(title, rows):
    print(f"\n{title}")
    for row in rows[:SHOWN]:
        print("  " + "  ".join(str(x) for x in row))


def template():
    herbal = [t for t in tokens() if t.I == "H" and t.locus == "P"]
    first_line = {}
    for t in herbal:
        first_line.setdefault(t.folio, t.line)
    head_pages, head, rest = defaultdict(set), Counter(), Counter()
    for t in herbal:
        if t.line < first_line[t.folio] + TEMPLATE_LINES:
            head_pages[t.word].add(t.folio)
            head[t.word] += 1
        else:
            rest[t.word] += 1
    share = sum(head.values()) / (sum(head.values()) + sum(rest.values()))
    rows = sorted(((len(p), w, f"enrichment {head[w] / ((head[w] + rest[w]) * share):.1f}")
                   for w, p in head_pages.items() if len(p) >= MIN_PAGES), reverse=True)
    ratio_table(f"herbal entry heads (first {TEMPLATE_LINES} lines): pages, word, enrichment vs rest of page", rows)


def particles():
    words = [t for t in tokens() if t.locus == "P"]
    count = Counter(t.word for t in words)
    for label, test in [("line-final", lambda t: t.line_pos == "last"),
                        ("paragraph-final (last word of a paragraph)", lambda t: t.para_end and t.line_pos == "last"),
                        ("line-initial", lambda t: t.line_pos == "first")]:
        hits = Counter(t.word for t in words if test(t))
        base = sum(hits.values()) / len(words)
        rows = sorted(((round(hits[w] / (n * base), 1), w, f"{hits[w]}/{n}") for w, n in count.items()
                       if n >= MIN_COUNT), reverse=True)
        ratio_table(f"{label}: O/E, word, hits/count", rows)


def swaps():
    """Glyph pairs found in the same slot of otherwise identical word types, weighted by the rarer word's count,
    against what the glyphs' own frequencies predict."""
    count = Counter(t.word for t in tokens())
    frames = defaultdict(list)
    for word, n in count.items():
        g = glyphs(word)
        for i, glyph in enumerate(g):
            if glyph in CORE:
                frames["".join(g[:i]) + "_" + "".join(g[i + 1:])].append((glyph, n))
    pair_weight, glyph_weight = Counter(), Counter()
    for fillers in frames.values():
        for (a, na), (b, nb) in combinations(fillers, 2):
            pair_weight[frozenset((a, b))] += min(na, nb)
            glyph_weight[a] += min(na, nb)
            glyph_weight[b] += min(na, nb)
    total = sum(pair_weight.values())
    rows = sorted(((round(w * 2 * total / (glyph_weight[a] * glyph_weight[b]), 2), "/".join(sorted((a, b))), w)
                   for pair, w in pair_weight.items() if len(pair) == 2 for a, b in [sorted(pair)]
                   if w >= MIN_COUNT), reverse=True)
    ratio_table("glyph swaps in minimal pairs: O/E, pair, weight", rows)
    ratio_table("strongest swaps by weight", sorted(((w, p) for _, p, w in rows), reverse=True))


def codas():
    observed = Counter(pairs())
    by_coda, onsets = defaultdict(Counter), sorted({o for o, _ in observed})
    for (o, c), n in observed.items():
        by_coda[c][o] += n
    total = sum(observed.values())
    print("\nword-ending shares:", ", ".join(f"{c} {100 * sum(v.values()) / total:.0f}%"
                                         for c, v in sorted(by_coda.items(), key=lambda x: -sum(x[1].values()))))

    def cosine(a, b):
        dot = sum(a[o] * b[o] for o in onsets)
        return dot / math.sqrt(sum(a[o] ** 2 for o in onsets) * sum(b[o] ** 2 for o in onsets))

    names = sorted(by_coda, key=lambda c: -sum(by_coda[c].values()))
    print("onset-profile similarity of endings (pairs by place share an onset profile)\n      " +
          " ".join(f"{c:>5}" for c in names))
    for a in names:
        print(f"{a:5} " + " ".join(f"{cosine(by_coda[a], by_coda[b]):5.2f}" for b in names))


if __name__ == "__main__":
    template()
    particles()
    swaps()
    codas()
