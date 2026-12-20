#!/usr/bin/env python3
"""Four sound-free angles on Voynich phonetics, each looking for a Chinese-shaped regularity.
1. template(): herbal entries in Chinese materia medica follow name, 味 taste, 性 temperature, 毒 toxicity, 主治 …:
   words that recur near the start of many herbal pages are candidates for such fixed words.
2. particles(): words bound to line or paragraph ends (candidates for 也 矣) or starts (曰 夫 …).
3. swaps(): glyphs that replace each other in otherwise identical words; frequent swaps = close sounds.
4. codas(): shares of the word-ending classes, and which endings share an onset profile (Middle Chinese pairs
   -m/-p, -n/-t, -ng/-k by place).
5. verse(): fixed words per line (5- or 7-syllable verse) and rhyme on alternate lines (lines i, i+2) per section.
6. label_heads(): Chinese plant names end in few heads (草 花 根 子 葉): are herbal/pharma label endings or starts
   more concentrated than those of text words?
7. formulas(): recipe formulas (上為細末 … 每服三十丸 溫酒下) recur at the same place in every recipe: word pairs and
   triples shared by many paragraph openings or closings of one section."""
import math
from collections import Counter, defaultdict
from itertools import combinations, groupby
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


def paragraph_lines():
    """[(section, paragraph id, line words)] for running text, in order."""
    out, paragraph = [], 0
    for (folio, _), line in groupby((t for t in tokens() if t.locus == "P"), key=lambda t: (t.folio, t.line)):
        line = list(line)
        if line[0].para_start:
            paragraph += 1
        out.append((line[0].I, paragraph, [t.word for t in line], line[0].para_end))
    return out


def verse():
    lines = paragraph_lines()
    print("\nwords per line by section: lines, mean, share of the commonest count, rhyme i/i+1 vs i/i+2")
    for section in sorted({s for s, *_ in lines}):
        rows = [l for l in lines if l[0] == section]
        counts = Counter(len(words) for _, _, words, _ in rows)
        n = sum(counts.values())
        mode, top = counts.most_common(1)[0]
        ends = [(p, glyphs(words[-1])[-2:]) for _, p, words, _ in rows]
        rhyme = [sum(ends[i][1] == ends[i + d][1] for i in range(len(ends) - d) if ends[i][0] == ends[i + d][0]) /
                 max(1, sum(ends[i][0] == ends[i + d][0] for i in range(len(ends) - d))) for d in (1, 2)]
        mean = sum(k * v for k, v in counts.items()) / n
        print(f"  {section} {n:5} {mean:5.1f}  {mode:2} words in {100 * top / n:4.1f}%   "
              f"rhyme {rhyme[0]:.2f} / {rhyme[1]:.2f}")


def concentration(items, top=5):
    counts = Counter(items)
    return sum(n for _, n in counts.most_common(top)) / sum(counts.values()), counts.most_common(top)


def label_heads():
    print("\nshare of the 5 commonest 2-glyph endings / starts: labels vs running text of the same sections")
    for section in ("H", "P"):
        labels = [glyphs(t.word) for t in tokens() if t.I == section and t.locus == "L"]
        text = [glyphs(t.word) for t in tokens() if t.I == section and t.locus == "P"]
        for name, part in (("ending", lambda g: "".join(g[-2:])), ("start", lambda g: "".join(g[:2]))):
            lab, top = concentration(map(part, labels))
            txt, _ = concentration(map(part, text))
            print(f"  {section} {name:6} labels {100 * lab:4.1f}% (n={len(labels)})  text {100 * txt:4.1f}%  {top}")


def formulas(size=2, min_paragraphs=6):
    lines = paragraph_lines()
    print(f"\nword {size}-grams shared by ≥{min_paragraphs} paragraph openings (first line) or closings (last line)")
    for section in sorted({s for s, *_ in lines}):
        opening, closing, anywhere = defaultdict(set), defaultdict(set), Counter()
        for i, (sec, paragraph, words, last) in enumerate(lines):
            if sec != section:
                continue
            grams = {tuple(words[k:k + size]) for k in range(len(words) - size + 1)}
            anywhere.update(grams)
            first = i == 0 or lines[i - 1][1] != paragraph
            for g in grams:
                if first:
                    opening[g].add(paragraph)
                if last:
                    closing[g].add(paragraph)
        for name, table in (("opening", opening), ("closing", closing)):
            hits = sorted(((len(p), " ".join(g), anywhere[g]) for g, p in table.items() if len(p) >= min_paragraphs),
                          reverse=True)[:8]
            if hits:
                print(f"  {section} {name}: " + "; ".join(f"{g} {n} paragraphs ({a} in all lines)" for n, g, a in hits))


if __name__ == "__main__":
    template()
    particles()
    swaps()
    codas()
    verse()
    label_heads()
    formulas()
