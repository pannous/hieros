#!/usr/bin/env python3
"""Grammar without a key (user 2026-12-23: "is there anything we can learn from the grammar at all? … dig deeper").
Everything is measured on the Voynich and on three calibration texts: Latin words, classical Tibetan syllables, Chinese
classics (characters; Hakka readings where sounds matter), cut into chunks of 10 units where they have no lines.
1 junctions: the last letter of a unit predicts the first of the next (Tibetan sandhi: pa/ba, gyi/kyi), excess over shuffled
2 allomorph pairs: one-letter pairs whose preceding endings are disjoint (pa/ba 0.62, gyi/kyi 0.98)
3 word order: how one-sided frequent adjacent pairs are (A B against B A), excess over shuffled lines
4 repetition: a unit followed by itself, against chance
5 slots inside the word: does the start of a word predict its ending (agglutinative paradigm vs fused stems)?
6 word classes from neighbours alone (k-means on left/right context), each class's spread over sections and line positions
7 class order: which class precedes which, beyond shuffling
8 positions: words and endings that favour the start or end of a line or paragraph
9 okar (一箇, numeral + classifier): where it stands
10 line rhythm (--lines): do two kinds of line really take turns (A B A B), or does a line only avoid the opening of the line above?
usage: PYTHONPATH=. python3 grammar.py > grammar.out; PYTHONPATH=. python3 grammar.py --lines > line_rhythm.out"""
import math
import random
import sys
from collections import Counter, defaultdict

import numpy as np

from bath_homophones import TEXTS
from chinese_varieties import CORE, readings
from entropy_languages import HAN, body, latin, tibetan
from voynich_corpus import tokens

SEED = 1
CHUNK = 10  # units per pseudo-line for texts without lines
SHUFFLES = 5
CHINESE_TEXTS = ("黃帝內經", "傷寒論", "本草")
SKIPPED_FOLIOS = ("f57v", "f49v", "f66r")  # the ring, the numeral column, the single-letter column: lists, not running text
ORDER_MIN_PAIR = 10  # adjacent pairs seen at least this often (both orders together) count for the order test
ALLOMORPH_MIN = 80
CLASS_WORDS = 300  # most frequent words clustered
CONTEXT_WORDS = 150  # neighbours used as features
CLASSES = 10
KMEANS_RESTARTS = 20
POSITION_MIN = 25
SHOWN = 10
LINE_DISTANCES = range(1, 9)
LINE_SHUFFLES = 200
SWAPS_PER_LINE = 20  # swaps per line until a shuffled page has forgotten its order
OPENING_LETTERS = ("y", "d", "s", "o", "qo", "t", "p", "k", "ch", "sh")
KNOWN_WORD = 5  # a remainder counts as a word of its own when seen at least this often away from line starts
BODY_SKIP = 1  # the body of a line leaves out its opening word
VOYNICH_ENDINGS = ("aiin", "ain", "iin", "eedy", "edy", "dy", "ey", "y", "ol", "al", "or", "ar", "am", "an", "l", "r", "s", "n", "m", "g", "o")
VOYNICH_STARTS = ("qo", "q", "o", "y", "d", "s", "ch", "sh", "k", "t", "p", "f", "a", "l", "r", "e")
LATIN_ENDINGS = ("ibus", "orum", "arum", "ione", "ere", "ari", "unt", "ant", "ent", "um", "us", "is", "es", "em", "am", "it", "at", "ur", "a", "e", "i", "o", "s", "t", "m")
random.seed(SEED)


def chunks(units):
    return [units[i:i + CHUNK] for i in range(0, len(units), CHUNK)]


def shuffled(lines):
    return [random.sample(line, len(line)) for line in lines]


def mutual_information(pairs):
    n = len(pairs)
    left, right, joint = Counter(x for x, _ in pairs), Counter(y for _, y in pairs), Counter(pairs)
    return sum(c / n * math.log2(c * n / (left[x] * right[y])) for (x, y), c in joint.items())


def neighbours(lines):
    return [(a, b) for line in lines for a, b in zip(line, line[1:])]


def against_shuffled(measure, lines):
    """(real, mean over shuffled lines)"""
    return measure(lines), sum(measure(shuffled(lines)) for _ in range(SHUFFLES)) / SHUFFLES


def first_letter(w):
    return "qo" if w.startswith("qo") else w[:2] if w[:2] in ("ch", "sh") else w[0]


def junction(lines, first=lambda w: w[0]):
    return mutual_information([(a[-1], first(b)) for a, b in neighbours(lines)])


def jensen_shannon(a, b):
    na, nb = sum(a.values()), sum(b.values())
    total = 0
    for k in set(a) | set(b):
        p, q = a[k] / na, b[k] / nb
        m = (p + q) / 2
        total += (p * math.log2(p / m) if p else 0) / 2 + (q * math.log2(q / m) if q else 0) / 2
    return total


def allomorph_pairs(lines):
    before = defaultdict(Counter)
    for a, b in neighbours(lines):
        before[b][a[-1]] += 1
    frequent = [w for w, c in before.items() if sum(c.values()) >= ALLOMORPH_MIN]
    found = sorted(((jensen_shannon(before[a], before[b]), a, b) for a in frequent for b in frequent
                    if a < b and len(a) == len(b) and sum(x != y for x, y in zip(a, b)) == 1), reverse=True)
    return found


def one_sidedness(lines):
    """mean |n(AB) − n(BA)| / (n(AB) + n(BA)) over frequent unordered pairs of different units"""
    counts = Counter(neighbours(lines))
    seen, values = set(), []
    for (a, b), n in counts.items():
        if a == b or (b, a) in seen:
            continue
        seen.add((a, b))
        m = counts[(b, a)]
        if n + m >= ORDER_MIN_PAIR:
            values.append(abs(n - m) / (n + m))
    return sum(values) / len(values) if values else 0


def repetition(lines):
    pairs = neighbours(lines)
    return sum(a == b for a, b in pairs) / len(pairs)


def segment(word, starts, endings):
    start = next((s for s in starts if word.startswith(s) and len(word) > len(s)), word[0])
    ending = next((e for e in endings if word.endswith(e) and len(word) > len(e)), "∅")
    return start, ending


def slot_dependence(words, starts, endings):
    """MI between a word's start and its ending, against starts and endings paired at random"""
    parts = [segment(w, starts, endings) for w in words if len(w) > 2]
    real = mutual_information(parts)
    ends = [e for _, e in parts]
    base = sum(mutual_information(list(zip((s for s, _ in parts), random.sample(ends, len(ends))))) for _ in range(SHUFFLES)) / SHUFFLES
    return real, base, len(parts)


def kmeans(x, k):
    best = None
    rng = np.random.default_rng(SEED)
    for _ in range(KMEANS_RESTARTS):
        centres = x[rng.choice(len(x), k, replace=False)]
        for _ in range(100):
            labels = np.argmax(x @ centres.T, axis=1)  # rows are unit vectors: cosine
            new = np.array([x[labels == j].mean(0) if (labels == j).any() else centres[j] for j in range(k)])
            new /= np.linalg.norm(new, axis=1, keepdims=True) + 1e-12
            if np.allclose(new, centres):
                break
            centres = new
        score = (x * centres[labels]).sum()
        if best is None or score > best[0]:
            best = (score, labels)
    return best[1]


def word_classes(lines):
    """frequent words → class, from positive PMI of left and right neighbours (line edges count as neighbours)"""
    counts = Counter(w for line in lines for w in line)
    words = [w for w, _ in counts.most_common(CLASS_WORDS)]
    context = [w for w, _ in counts.most_common(CONTEXT_WORDS)] + ["<edge>"]
    index, feature = {w: i for i, w in enumerate(words)}, {w: i for i, w in enumerate(context)}
    m = np.zeros((len(words), 2 * len(context)))
    for line in lines:
        padded = ["<edge>"] + line + ["<edge>"]
        for i in range(1, len(padded) - 1):
            w = padded[i]
            if w in index:
                for side, neighbour in ((0, padded[i - 1]), (1, padded[i + 1])):
                    if neighbour in feature:
                        m[index[w], side * len(context) + feature[neighbour]] += 1
    total = m.sum()
    pmi = np.log((m * total + 1e-12) / (m.sum(1, keepdims=True) * m.sum(0, keepdims=True) + 1e-12))
    ppmi = np.where(m > 0, np.maximum(pmi, 0), 0)
    ppmi /= np.linalg.norm(ppmi, axis=1, keepdims=True) + 1e-12
    return dict(zip(words, kmeans(ppmi, CLASSES)))


def entropy(counter):
    n = sum(counter.values())
    return -sum(c / n * math.log2(c / n) for c in counter.values() if c)


def class_table(classes, units, sections=None):
    """per class: tokens, members, section spread (1 = like the whole text), share line-first / line-last"""
    by_class = defaultdict(list)
    for u in units:
        if u["word"] in classes:
            by_class[classes[u["word"]]].append(u)
    base = Counter(u["section"] for u in units) if sections else None
    rows = []
    for c, us in sorted(by_class.items(), key=lambda kv: -len(kv[1])):
        members = Counter(u["word"] for u in us).most_common(8)
        spread = entropy(Counter(u["section"] for u in us)) / entropy(base) if sections else float("nan")
        first = sum(u["pos"] == "first" for u in us) / len(us)
        last = sum(u["pos"] == "last" for u in us) / len(us)
        rows.append((c, len(us), spread, first, last, members))
    return rows


def class_order(classes, lines):
    """class pairs most one-sided beyond shuffled lines: (ratio of A→B to B→A, real count, A, B)"""
    def table(ls):
        return Counter((classes[a], classes[b]) for a, b in neighbours(ls) if a in classes and b in classes)
    real = table(lines)
    found = []
    for (a, b), n in real.items():
        if a < b:
            m = real[(b, a)]
            if n + m >= 50:
                found.append(((n + 1) / (m + 1), a, b, n, m))
    return sorted(found, key=lambda r: -abs(math.log(r[0])))


def positional(units, key, min_count=POSITION_MIN):
    """units favouring each position: ratio of the unit's share in that position to its share overall"""
    overall = Counter(key(u) for u in units)
    total = len(units)
    found = {}
    for place, test in (("line-first", lambda u: u["pos"] == "first"), ("line-last", lambda u: u["pos"] == "last"),
                        ("paragraph-first", lambda u: u["para_start"] and u["pos"] == "first"),
                        ("paragraph-last", lambda u: u["para_end"] and u["pos"] == "last")):
        here = Counter(key(u) for u in units if test(u))
        n = sum(here.values())
        rows = sorted(((here[w] / n) / (overall[w] / total), w, here[w]) for w in here if overall[w] >= min_count and here[w] >= 5)
        found[place] = (n, rows[::-1][:SHOWN], [r for r in rows if r[0] < .5][:5])
    return found


def voynich():
    units = [{"word": t.word, "section": t.I, "pos": t.line_pos, "para_start": t.para_start, "para_end": t.para_end, "line": (t.folio, t.line)}
             for t in tokens() if t.folio not in SKIPPED_FOLIOS]
    lines = defaultdict(list)
    for u in units:
        lines[u["line"]].append(u["word"])
    return units, [line for line in lines.values() if len(line) > 1]


def chinese_characters():
    return [c for name in CHINESE_TEXTS for run in HAN.findall(body(TEXTS[name])) for c in run]


def pages_of_paragraphs(folios=None):
    """page → paragraphs → lines (words), paragraph-opening lines left out: their gallows opening is a rule of its own"""
    pages, previous = defaultdict(list), None
    lines = defaultdict(list)
    for t in tokens():
        if t.folio not in SKIPPED_FOLIOS and t.locus == "P" and (folios is None or t.folio in folios):
            lines[(t.folio, t.line)].append(t)
    for (folio, number), line in lines.items():
        if line[0].para_start or previous != (folio, number - 1) or not pages[folio]:
            pages[folio].append([])
        if not line[0].para_start:
            pages[folio][-1].append([t.word for t in line])
        previous = folio, number
    return [[p for p in paragraphs if p] for paragraphs in pages.values()]


def matches(pages, distance, same=lambda a, b: a == b):
    return sum(same(a, b) for paragraphs in pages for p in paragraphs for a, b in zip(p, p[distance:]))


def reordered(paragraphs, neighbours_equal=None):
    """the page's lines in random order, same paragraph lengths; with neighbours_equal, only orders with that many equal neighbours"""
    flat = [x for p in paragraphs for x in p]
    random.shuffle(flat)
    starts = {sum(len(p) for p in paragraphs[:i]) for i in range(len(paragraphs))}

    def equal(order):
        return sum(order[i] == order[i - 1] for i in range(1, len(order)) if i not in starts)
    if neighbours_equal is not None and len(flat) > 1:
        now = equal(flat)
        for _ in range(SWAPS_PER_LINE * len(flat)):
            i, j = random.sample(range(len(flat)), 2)
            flat[i], flat[j] = flat[j], flat[i]
            new = equal(flat)
            if abs(new - neighbours_equal) <= abs(now - neighbours_equal):
                now = new
            else:
                flat[i], flat[j] = flat[j], flat[i]
    rest = iter(flat)
    return [[next(rest) for _ in p] for p in paragraphs]


def rhythm(pages, keep_neighbours=False):
    """distance → (real / chance, z) of equal openings, against the lines of each page in random order"""
    equal = [matches([p], 1) if keep_neighbours else None for p in pages]
    controls = [[reordered(p, e) for p, e in zip(pages, equal)] for _ in range(LINE_SHUFFLES)]
    found = {}
    for d in LINE_DISTANCES:
        null = np.array([matches(c, d) for c in controls])
        real = matches(pages, d)
        found[d] = real / null.mean(), (real - null.mean()) / (null.std() or 1)
    return found


def keyed(pages, key):
    return [[[key(line) for line in p] for p in paragraphs] for paragraphs in pages]


def planted(pages, noise):
    """control: the same pages, with two kinds of line taking turns; `noise` of the lines keep their own opening"""
    def opening(line, i):
        letter = first_letter(line[0])
        return letter if random.random() < noise else ("qo", "o")[i % 2] if random.random() < .5 else ("d", "sh")[i % 2]
    return [[[opening(line, i) for i, line in enumerate(p)] for p in paragraphs] for paragraphs in pages]


def body_overlap(a, b):
    a, b = set(a[BODY_SKIP:]), set(b[BODY_SKIP:])
    return len(a & b) / math.sqrt(len(a) * len(b)) if a and b else 0


def opening_letters(pages):
    """per opening letter: how often it stands above itself against chance, and whether the rest of the word is a word"""
    openings = keyed(pages, lambda line: first_letter(line[0]))
    controls = [[reordered(p) for p in openings] for _ in range(LINE_SHUFFLES)]
    lines = [line for page in pages for p in page for line in p]
    firsts, inner = [line[0] for line in lines], [w for line in lines for w in line[1:]]
    known = {w for w, n in Counter(inner).items() if n >= KNOWN_WORD}
    print("letter | line-first | share there / inside | above itself: real, chance, z | rest is a word: line-first, inside")
    print("---|---|---|---|---")
    for letter in OPENING_LETTERS:
        def own(a, b, letter=letter):
            return a == b == letter
        null = np.array([matches(c, 1, own) for c in controls])
        real = matches(openings, 1, own)
        here, there = ([w for w in ws if first_letter(w) == letter] for ws in (firsts, inner))

        def rest_known(ws, letter=letter):
            return sum(w[len(letter):] in known for w in ws) / len(ws)
        print(f"{letter} | {len(here)} | {len(here) / len(firsts) / (len(there) / len(inner)):.1f}× | "
              f"{real}, {null.mean():.0f}, {(real - null.mean()) / null.std():+.1f} | {rest_known(here):.0%}, {rest_known(there):.0%}")


def line_rhythm():
    pages = pages_of_paragraphs()
    print(f"{sum(len(p) for page in pages for p in page)} lines on {len(pages)} pages, paragraph-first lines left out")
    print("each cell: real / chance (z); chance = the page's own lines in random order\n")
    head = "text | " + " | ".join(f"{d} apart" for d in LINE_DISTANCES) + "\n" + "---|" * (len(LINE_DISTANCES) + 1)

    def row(name, found):
        print(f"{name} | " + " | ".join(f"{r:.2f} ({z:+.1f})" for r, z in found.values()), flush=True)
    openings = keyed(pages, lambda line: first_letter(line[0]))
    print("## 10a Same opening letter\n" + head)
    row("Voynich openings", rhythm(openings))
    row("Voynich, chance keeps the neighbour avoidance", rhythm(openings, keep_neighbours=True))
    for noise in (0, .5, .8):
        row(f"control: two kinds in turn, {noise:.0%} noise", rhythm(planted(pages, noise)))
    print("\n## 10b Same first letter in the other places of the line\n" + head)
    for name, i in (("2nd word", 1), ("3rd word", 2), ("4th word", 3), ("last word", -1)):
        long_enough = [[[line for line in p if len(line) > 4] for p in page] for page in pages]
        row(name, rhythm(keyed(long_enough, lambda line, i=i: first_letter(line[i]))))
    row("last word, final letter", rhythm(keyed(pages, lambda line: line[-1][-1])))
    print("\n## 10c Shared words of the two lines, opening word left out\n" + head)
    controls = [[reordered(p) for p in pages] for _ in range(LINE_SHUFFLES)]
    found = {}
    for d in LINE_DISTANCES:
        null = np.array([matches(c, d, body_overlap) for c in controls])
        real = matches(pages, d, body_overlap)
        found[d] = real / null.mean(), (real - null.mean()) / null.std()
    row("Voynich bodies", found)
    print("\n## 10d Each opening letter")
    opening_letters(pages)
    print("\n## 10e Same opening letter by Currier language\n" + head)
    language = {t.folio: t.L for t in tokens()}
    for name in "AB":
        row(name, rhythm(keyed(pages_of_paragraphs({folio for folio, spoken in language.items() if spoken == name}), lambda line: first_letter(line[0]))))


def main():
    if "--lines" in sys.argv:
        line_rhythm()
        return
    units, vlines = voynich()
    latin_words = "".join(latin()).split()
    tibetan_syllables = "".join(tibetan()).replace("_", " ").split()
    characters = chinese_characters()
    hakka = readings(CORE["Hakka (Meixian, 1900s)"])
    texts = {"Latin words": chunks(latin_words), "Tibetan syllables": chunks(tibetan_syllables),
             "Chinese characters": chunks(characters), "Voynich words": vlines}
    sounds = {**texts, "Chinese characters": chunks([hakka[c] for c in characters if c in hakka])}
    out = [__doc__.split("\n")[0], ""]

    out += ["## 1 Junctions: MI(last letter → next first letter), bits", "text | real | shuffled | excess", "---|---|---|---"]
    for name, lines in sounds.items():
        real, base = against_shuffled(lambda ls: junction(ls, first_letter if name.startswith("Voynich") else lambda w: w[0]), lines)
        out.append(f"{name}{' (Hakka sounds)' if name.startswith('Chinese') else ''} | {real:.3f} | {base:.3f} | {real - base:+.3f}")

    out += ["", "## 2 Allomorph pairs (JSD of preceding endings: 0 same, 1 disjoint)"]
    for name in ("Tibetan syllables", "Voynich words"):
        found = allomorph_pairs(sounds[name])
        median = sorted(f[0] for f in found)[len(found) // 2]
        out.append(f"{name}: median {median:.3f} over {len(found)} pairs; top " + ", ".join(f"{a}/{b} {d:.2f}" for d, a, b in found[:6]))

    out += ["", "## 3–4 Word order and repetition", "text | one-sidedness real | shuffled | excess | repeats real | chance | ratio", "---|---|---|---|---|---|---"]
    for name, lines in texts.items():
        real, base = against_shuffled(one_sidedness, lines)
        rep, rep_base = against_shuffled(repetition, lines)
        out.append(f"{name} | {real:.3f} | {base:.3f} | {real - base:+.3f} | {rep:.4f} | {rep_base:.4f} | {rep / rep_base:.1f}×")

    out += ["", "## 5 Slots inside the word: MI(start, ending) in bits", "text | real | random pairing | excess | words", "---|---|---|---|---"]
    for name, words, starts, endings in (("Latin", latin_words, (), LATIN_ENDINGS),
                                         ("Voynich", [u["word"] for u in units], VOYNICH_STARTS, VOYNICH_ENDINGS)):
        real, base, n = slot_dependence(words, starts, endings)
        out.append(f"{name} | {real:.3f} | {base:.3f} | {real - base:+.3f} | {n}")

    for name, lines, calibration in (("Latin words", texts["Latin words"], True), ("Voynich words", vlines, False)):
        classes = word_classes(lines)
        if calibration:
            pseudo = [{"word": w, "section": None, "pos": "first" if i == 0 else "last" if i == len(line) - 1 else "mid"} for line in lines for i, w in enumerate(line)]
            rows = class_table(classes, pseudo)
        else:
            rows = class_table(classes, units, sections=True)
        out += ["", f"## 6 Word classes from neighbours alone: {name}", "class | tokens | section spread | line-first | line-last | members", "---|---|---|---|---|---"]
        for c, n, spread, first, last, members in rows:
            out.append(f"{c} | {n} | {spread:.2f} | {first:.0%} | {last:.0%} | " + " ".join(f"{w} {k}" for w, k in members))
        if not calibration:
            out += ["", "## 7 Class order (Voynich): most one-sided class pairs", "A → B | count A B | count B A | ratio"]
            out += [f"{a} → {b} | {n} | {m} | {r:.1f}" if r > 1 else f"{b} → {a} | {m} | {n} | {1 / r:.1f}" for r, a, b, n, m in class_order(classes, vlines)[:SHOWN]]

    for label, key in (("words", lambda u: u["word"]), ("endings", lambda u: segment(u["word"], VOYNICH_STARTS, VOYNICH_ENDINGS)[1] if len(u["word"]) > 2 else u["word"])):
        out += ["", f"## 8 Positions (Voynich {label}): ratio of the share there to the share overall"]
        for place, (n, top, avoided) in positional(units, key).items():
            out.append(f"{place} ({n} tokens): favours " + ", ".join(f"{w} {r:.1f}× ({k})" for r, w, k in top)
                       + ("; avoids " + ", ".join(f"{w} {r:.2f}×" for r, w, _ in avoided) if avoided else ""))

    by_line = defaultdict(list)
    for u in units:
        by_line[u["line"]].append(u["word"])
    before, after, place = Counter(), Counter(), []
    for line in by_line.values():
        for i, w in enumerate(line):
            if w == "okar":
                place.append(i / (len(line) - 1) if len(line) > 1 else .5)
                before.update(line[i - 1:i])
                after.update(line[i + 1:i + 2])
    out += ["", f"## 9 okar: {len(place)}×, mean place in the line {sum(place) / len(place):.2f} (0 start, 1 end)",
            f"before ({len(before)} distinct): {before.most_common(6)}", f"after ({len(after)} distinct): {after.most_common(6)}"]
    print("\n".join(out))


if __name__ == "__main__":
    main()
