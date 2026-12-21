#!/usr/bin/env python3
"""Quick tests of loose ideas under the Chinese-syllable reading (each can fail on its own):
A  prefixes (none / o- / qo-) mark tone classes: compare how prefix depends on the coda with how Cantonese tone
   class (level / rising / departing / entering) depends on the coda
B  word repetition (chedy chedy) as often as syllable reduplication in Chinese
C  a Voynich word is one toneless syllable: token coverage of the top types against Mandarin toneless syllables,
   Mandarin toned syllables and characters
D  variant letters (-l/-r, e/ee) keep homophones apart: do such minimal pairs share contexts like one word split in
   two halves (same word) or like unrelated words of the same frequency (different words)?
E  prefixes as grammar: is the prefix predicted better by its stem or by the neighbouring word (gain over shuffle)?
F  line-end m/g as sentence particles: few types? rate by section?
No dialect is assumed in D–F: the manuscript is its own yardstick."""
import math
import random
import re
from collections import Counter, defaultdict
from itertools import groupby

from entropy_languages import CHINESE, han, unihan
from sound_classes import CANTONESE, EVA_CODAS, SAMPLE_CHARACTERS, parts, strip_tones
from phonetic_angles import counter_cosine
from voynich_corpus import tokens

# Cantonese tone digit → Middle Chinese tone class (entering = stop coda, decided by the coda instead)
CANTONESE_TONE_CLASS = {"1": "level", "4": "level", "2": "rising", "5": "rising", "3": "departing", "6": "departing"}
STOP_CODAS = {"P", "T/L/R", "K"}
COVERAGE_TOPS = [10, 50, 100, 400, 1000]
PAIR_MIN = 30  # both words of a pair at least this often
VARIANTS = [("l", "r", "final"), ("ee", "e", "before dy/y")]
FREQUENCY_PEERS = 5  # words on each side in the frequency ranking
SEED = 1
LINE_END_SIGNS = ["m", "g"]


def cramers_v(table):
    rows, cols = list(table), sorted({c for r in table.values() for c in r})
    total = sum(sum(r.values()) for r in table.values())
    row_sum = {r: sum(table[r].values()) for r in rows}
    col_sum = {c: sum(table[r][c] for r in rows) for c in cols}
    chi2 = sum((table[r][c] - row_sum[r] * col_sum[c] / total) ** 2 / (row_sum[r] * col_sum[c] / total)
               for r in rows for c in cols if row_sum[r] and col_sum[c])
    return math.sqrt(chi2 / (total * (min(len(rows), len(cols)) - 1)))


def show(title, table, column_order):
    print(f"\n  {title}: Cramér's V {cramers_v(table):.3f}")
    for row, counts in table.items():
        total = sum(counts.values()) or 1
        print(f"    {row:8} n={total:6}  " + "  ".join(f"{c} {100 * counts[c] / total:3.0f}%" for c in column_order))


def eva_prefix(word):
    return "qo-" if word.startswith("qo") else "o-" if word.startswith("o") and len(word) > 2 else "none"


def eva_coda(word):
    return next(c for spelling, c in EVA_CODAS if word.endswith(spelling))


def idea_a(text):
    print("\n## A  prefix as tone mark: prefix by coda (EVA) against tone class by coda (Cantonese)")
    eva = {}
    for t in tokens():
        eva.setdefault(eva_coda(t.word), Counter())[eva_prefix(t.word)] += 1
    show("EVA prefix by coda", eva, ["none", "o-", "qo-"])
    readings, cantonese = unihan("kCantonese"), {}
    for character in text:
        if character in readings and (m := re.match(r"([a-z]+)(\d)", readings[character])):
            _, _, coda = parts(m.group(1), CANTONESE)
            tone = "entering" if coda in STOP_CODAS else CANTONESE_TONE_CLASS[m.group(2)]
            cantonese.setdefault(coda, Counter())[tone] += 1
    show("Cantonese tone class by coda", cantonese, ["level", "rising", "departing", "entering"])
    non_stop = Counter()
    for coda, counts in cantonese.items():
        if coda not in STOP_CODAS:
            non_stop.update(counts)
    total = sum(non_stop.values())
    print("    tone classes of non-stop syllables: " + "  ".join(f"{c} {100 * non_stop[c] / total:.0f}%"
                                                              for c in ["level", "rising", "departing"]))


def repeats(sequence):
    return sum(a == b for a, b in zip(sequence, sequence[1:])) / max(len(sequence) - 1, 1)


def idea_b(text, mandarin_syllables):
    print("\n## B  immediate repetition (same unit twice in a row)")
    lines = {}
    for t in tokens():
        lines.setdefault((t.folio, t.line), []).append(t.word)
    voynich = sum(sum(a == b for a, b in zip(w, w[1:])) for w in lines.values()) / sum(len(w) - 1 for w in lines.values())
    print(f"  Voynich words (within a line) {100 * voynich:.2f}%   Chinese characters {100 * repeats(text):.2f}%   "
          f"Mandarin toneless syllables {100 * repeats(mandarin_syllables):.2f}%")


def coverage(sequence):
    counts = sorted(Counter(sequence).values(), reverse=True)
    total = sum(counts)
    return f"{len(counts):6} types  " + "  ".join(f"top{k} {100 * sum(counts[:k]) / total:3.0f}%" for k in COVERAGE_TOPS)


def idea_c(text, mandarin_syllables, mandarin_toned):
    print("\n## C  token coverage by the most frequent types")
    print(f"  {'Voynich words':26}{coverage([t.word for t in tokens()])}")
    print(f"  {'Mandarin toneless syllables':26}{coverage(mandarin_syllables)}")
    print(f"  {'Mandarin toned syllables':26}{coverage(mandarin_toned)}")
    print(f"  {'Chinese characters':26}{coverage(list(text))}")


def lines():
    return [[t for t in line] for _, line in groupby(tokens(), key=lambda t: (t.folio, t.line))]


def context_vectors():
    """neighbour words of each word, kept apart for odd and even occurrences (half 0 / 1)"""
    vectors, seen = defaultdict(Counter), Counter()
    for line in lines():
        words = [t.word for t in line]
        for i, w in enumerate(words):
            half = seen[w] % 2
            seen[w] += 1
            for key in (("<" + words[i - 1]) if i else None, (">" + words[i + 1]) if i + 1 < len(words) else None):
                if key:
                    vectors[(w, half)][key] += 1
                    vectors[(w, None)][key] += 1
    return vectors, seen


def variant_pairs(count):
    pairs = []
    for a, b, where in VARIANTS:
        for w in count:
            if where == "final" and w.endswith(a):
                other = w[:-len(a)] + b
            elif where == "before dy/y" and re.search(f"(?<!e){a}(dy|y)$", w):
                other = re.sub(f"{a}(dy|y)$", lambda m: b + m.group(1), w)
            else:
                continue
            if count[w] >= PAIR_MIN and count[other] >= PAIR_MIN:
                pairs.append((f"{a}/{b}", w, other))
    return pairs


def half_cosine(vectors, a, b):
    """cosine between halves of two words (a's odd against b's even and vice versa): equally thin on every scale point"""
    return (counter_cosine(vectors[(a, 0)], vectors[(b, 1)]) + counter_cosine(vectors[(a, 1)], vectors[(b, 0)])) / 2


def idea_d():
    print("\n## D  variant letters: neighbour-context cosine of half samples, per pair on its own scale: "
          "1 = like each word with itself, 0 = like the first word with words as frequent as the second")
    vectors, count = context_vectors()
    ranked = sorted((w for w, n in count.items() if n >= PAIR_MIN), key=count.get)
    by_variant = defaultdict(list)
    for variant, a, b in variant_pairs(count):
        same = (half_cosine(vectors, a, a) + half_cosine(vectors, b, b)) / 2
        i = ranked.index(b)
        peers = [w for w in ranked[max(0, i - FREQUENCY_PEERS):i + FREQUENCY_PEERS + 1] if w not in (a, b)]
        different = sum(half_cosine(vectors, a, w) for w in peers) / len(peers)
        position = (half_cosine(vectors, a, b) - different) / ((same - different) or 1)
        by_variant[variant].append((position, a, b))
    for variant, rows in by_variant.items():
        rows.sort(reverse=True)
        median = rows[len(rows) // 2][0]
        print(f"  {variant:6} {len(rows):3} pairs  median position {median:.2f}   "
              + ", ".join(f"{a}/{b} {c:.2f}" for c, a, b in rows))


def conditional_entropy(pairs):
    joint, given = Counter(pairs), Counter(x for x, _ in pairs)
    total = len(pairs)
    return -sum(n / total * math.log2(n / given[x]) for (x, _), n in joint.items())


def gain(pairs, rng):
    """information the condition carries about the prefix, minus what a shuffled condition carries (small-sample bias)"""
    prefixes = [y for _, y in pairs]
    base = conditional_entropy([(0, y) for y in prefixes])
    shuffled = [x for x, _ in pairs]
    rng.shuffle(shuffled)
    return base - conditional_entropy(pairs) - (base - conditional_entropy(list(zip(shuffled, prefixes))))


def idea_e():
    print("\n## E  prefix (none / o- / qo-) predicted by: (bits of information beyond a shuffled condition)")
    rng = random.Random(SEED)
    rows = {"its stem": [], "previous word": [], "previous word's ending": [], "next word": [], "line position": []}
    for line in lines():
        words = [t.word for t in line]
        for i, t in enumerate(line):
            prefix = eva_prefix(t.word)
            stem = t.word[{"qo-": 2, "o-": 1, "none": 0}[prefix]:]
            rows["its stem"].append((stem, prefix))
            rows["line position"].append((t.line_pos, prefix))
            if i:
                rows["previous word"].append((words[i - 1], prefix))
                rows["previous word's ending"].append((words[i - 1][-2:], prefix))
            if i + 1 < len(words):
                rows["next word"].append((words[i + 1], prefix))
    base = conditional_entropy([(0, y) for _, y in rows["its stem"]])
    print(f"  prefix entropy {base:.3f} bits")
    for name, pairs in rows.items():
        print(f"  {name:24} {gain(pairs, rng):+.3f} bits")


def idea_f():
    print("\n## F  line-end signs as sentence particles")
    words = list(tokens())
    for sign in LINE_END_SIGNS:
        final = Counter(t.word for t in words if t.word.endswith(sign) and t.line_pos == "last")
        inner = Counter(t.word for t in words if t.word.endswith(sign) and t.line_pos == "mid")
        top = lambda c: 100 * sum(n for _, n in c.most_common(5)) / (sum(c.values()) or 1)
        print(f"  -{sign}: line-final {sum(final.values())} tokens, {len(final)} types, top 5 types {top(final):.0f}% "
              f"({', '.join(w for w, _ in final.most_common(5))}); mid-line top 5 {top(inner):.0f}%")
    print("  share of line-final words ending in m or g, by section and language:")
    for key in ("I", "L"):
        groups = defaultdict(Counter)
        for t in words:
            if t.line_pos == "last":
                groups[getattr(t, key)][t.word[-1] in LINE_END_SIGNS] += 1
        print("    " + "  ".join(f"{g} {100 * c[True] / sum(c.values()):.0f}% (n {sum(c.values())})"
                                  for g, c in sorted(groups.items()) if sum(c.values()) >= 50))


def main():
    text = han(CHINESE["西遊記"])[:SAMPLE_CHARACTERS]
    mandarin = unihan("kMandarin")
    toned = [mandarin[c] for c in text if c in mandarin]
    toneless = [strip_tones(r) for r in toned]
    idea_a(text)
    idea_b(text, toneless)
    idea_c(text, toneless, toned)
    idea_d()
    idea_e()
    idea_f()


if __name__ == "__main__":
    main()
