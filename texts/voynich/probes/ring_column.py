#!/usr/bin/env python3
"""f57v rings against the f66r margin column: shared words and signs with their places, and what chance gives.
Places were read by eye on the Yale scans (C, 2026-12-31): column = y in pixels of f66r.jpg; rings = degrees clockwise from
12 o'clock around (1722, 1458) in f57v.jpg, about +-1 degree. Uncertain spaces (ZL comma) count both ways: sal,y gives sal, y and saly."""
import random
import re
from collections import Counter, defaultdict
from itertools import permutations
from math import log2

from voynich_corpus import CORPUS, LINE, PAGE_HEADER, PAGE_VARIABLE, clean, glyphs

SHUFFLES, SEED = 20000, 1
RINGS_PAGE, COLUMN_PAGE = "f57v", "f66r"
COLUMN_WORDS = [("rary", 365), ("sals", 495), ("qor", 640), ("dary", 805), ("ykeol", 935), ("saly", 1120), ("salf", 1285),
                ("fary", 1465), ("qotesy", 1630), ("ykaly", 1795), ("doly", 1965), ("saiin", 2090), ("qokal", 2247),
                ("qolsa", 2407), ("raral", 2550)]
COLUMN_SIGNS = list(zip(
    "y o s sh y d o f @169; x air d sh y f f y o d s f c @172; x t o @195; l r t o x p d".split(),
    [370, 431, 485, 557, 627, 677, 742, 785, 865, 916, 995, 1067, 1130, 1235, 1302, 1380, 1442, 1530, 1607, 1675, 1732, 1802,
     1872, 1942, 2010, 2072, 2130, 2177, 2232, 2315, 2385, 2432, 2500, 2580]))
TEXT_LINES = list(zip(
    "p s y sh q y d t d q sh q o p d d sh p s t t s s y y t d q d sh d l".split(),
    [350, 430, 485, 560, 620, 675, 740, 820, 882, 932, 1010, 1070, 1127, 1250, 1317, 1390, 1460, 1585, 1662, 1732, 1815, 1880,
     1965, 2045, 2115, 2202, 2282, 2345, 2412, 2480, 2550, 2612]))
SIGN_RING = list(zip(
    ("o l d r v x k m f @169; t s @170; @171; y c @172; " * 4).split(),
    [309.4, 314, 319.3, 324.9, 330, 335.8, 341.4, 345.9, 350.8, 357, 4, 10.7, 16.7, 23.4, 30, 35.7, 42,
     47.5, 52, 57.2, 61.4, 65.5, 71.2, 76.3, 80.2, 85.1, 90.4, 95.4, 100.1, 106.3, 114.2, 120.9, 126.3, 131.3,
     136, 140.2, 146, 150.6, 154.7, 160.1, 165.6, 169.9, 174.9, 180.4, 186, 190.2, 194.6, 200.6, 206.8, 211.3, 216.2,
     220.3, 222.6, 226.3, 230.7, 235.1, 239.2, 244.1, 248, 254.6, 260.4, 266.6, 273, 278.6, 284.6, 291, 294.7, 299]))
RING_WORDS = {  # ring: [(word, degrees)]; loose signs that could close up to a word are joined (d o l), see report
    1: [("saly", 316.5), ("soeos", 327.2), ("vs", 334.5), ("ar", 339.8), ("okees", 347), ("soefchees", 2.5), ("sos", 18.6),
        ("okey", 24.6), ("defo", 33), ("rkedam", 48.4), ("ofol", 64.7), ("sar", 72.2), ("ddal", 81.8), ("yty", 92),
        ("daiir", 108), ("otey", 117.4), ("dshdy", 126.6), ("dkals", 137.4), ("oty", 145.5), ("pchchy", 152.3),
        ("opaiin", 170), ("dal", 178), ("karody", 187), ("okeey", 205.5), ("daram", 215.5), ("qokar", 226.5), ("okal", 236),
        ("okal", 243), ("dol", 252), ("shkeal", 263.3), ("dy", 271.5), ("das", 276.6), ("sher", 293), ("saiin", 301.5)],
    3: [("daiin", 310.3), ("otey", 321.6), ("ofchey", 336), ("shes", 349), ("okeeod", 14.6), ("lkeeol", 39.6), ("dkedar", 57),
        ("yf", 71), ("aros", 83), ("chedaiin", 111), ("eeety", 136.5), ("deeodal", 161.6), ("vo", 176), ("tchor", 188.6),
        ("kedar", 213.4), ("dal", 226.5), ("daiin", 247.5), ("aiin", 260), ("otal", 272.6), ("daro", 284.6)],
    4: [("aiin", 343), ("ar", 90), ("dar", 166), ("teodar", 187), ("otodal", 212.6), ("sheky", 236), ("oteeody", 259)],
}
# f49v left column read from the scan, one sign per text line: @192 = r with a flat foot, @140 = open mirrored c, @164 = s-like (y over c)
F49V_SIGNS = "f o r y c @140; k s p o r y c @140; s p o r y c @140; d y c k y".split()
START_LINE = {1: (844, 790), 2: (978, 950), 3: (1106, 1067), 4: (1198, 1194)}  # page pixels, middle of the stroke in each band
CENTRE, PIXELS_PER_MM = (1722, 1458), 13.7


def page_words():
    """folio -> words, uncertain spaces both ways; folio -> Currier language"""
    words, language, page = defaultdict(list), {}, {}
    for raw in CORPUS.read_text().splitlines():
        if header := PAGE_HEADER.match(raw):
            page = dict(PAGE_VARIABLE.findall(header.group(2)))
        elif line := LINE.match(raw):
            folio, language[line.group(1)] = line.group(1), page.get("L", "?")
            for group in re.split(r"[.\s|]+", clean(line.group(6))):
                parts = [p for p in group.split(",") if p]
                words[folio] += parts + (["".join(parts)] if len(parts) > 1 else [])
    return words, language


def one_off(a, b):
    a, b = glyphs(a), glyphs(b)
    if a == b or abs(len(a) - len(b)) > 1:
        return False
    if len(a) == len(b):
        return sum(x != y for x, y in zip(a, b)) == 1
    long, short = (a, b) if len(a) > len(b) else (b, a)
    return any(long[:i] + long[i + 1:] == short for i in range(len(long)))


def near_words(column, count):
    """column word -> its one-letter-off partners in the whole book"""
    return {word: {w for w in count if len(w) > 2 and one_off(word, w)} for word in column}


def match_bits(near_of, others, count, total):
    """(bits of exact matches, bits of one-letter-off matches): each column word pays by how rare its partners are"""
    exact = near = 0
    for word, partners in near_of.items():
        if word in others:
            exact += log2(total / count[word])
        elif partners & others:
            near += log2(total / sum(count[w] for w in partners))
    return exact, near


def rank(value, others):
    return f"{sum(o >= value for o in others)} of {len(others)} as good or better"


def report_shared_words(words, count):
    print("## 1. column words and their partners on the rings")
    for word, y in COLUMN_WORDS:
        partners = [(w, ring, angle) for ring, row in RING_WORDS.items() for w, angle in row if w == word or one_off(word, w)]
        shown = ", ".join(f"{'=' if w == word else '~'}{w}(×{count[w]}) ring {r} at {a:.0f}°" for w, r, a in partners)
        print(f"  {word:7} ×{count[word]:<4} y {y:5}: {shown or '-'}")


def report_pages(words, language, count, rng):
    print("\n## 2. the same column against other pages (samples as large as f57v, words of 2+ signs)")
    total, near_of = sum(count.values()), near_words([w for w, _ in COLUMN_WORDS], count)
    long_words = {f: [w for w in ws if len(glyphs(w)) > 1] for f, ws in words.items() if f != COLUMN_PAGE}
    size = len(long_words[RINGS_PAGE])
    own = match_bits(near_of, set(long_words[RINGS_PAGE]), count, total)
    scores = {f: [match_bits(near_of, set(rng.sample(ws, size)), count, total) for _ in range(20)]
              for f, ws in long_words.items() if len(ws) >= size and f != RINGS_PAGE}
    for name, keep in (("all pages", scores), ("Currier B pages", [f for f in scores if language[f] == "B"])):
        for i, kind in enumerate(("exact", "one letter off")):
            print(f"  {kind:14} f57v {own[i]:.1f} bits; {name}: {rank(own[i], [sum(s[i] for s in scores[f]) / 20 for f in keep])}"
                  f" (page means), {rank(own[i], [s[i] for f in keep for s in scores[f]])} (single samples)")
    rare = {w for w in words[RINGS_PAGE] if len(glyphs(w)) > 1 and 2 <= count[w] <= 20}
    hits = {f: sum(log2(20 / count[w]) + 1 for w in rare & set(ws)) / len(ws) ** .5 for f, ws in words.items() if f != RINGS_PAGE}
    for left_out in ("saly", "saiin"):
        rest = {w: p for w, p in near_of.items() if w != left_out}
        value = match_bits(rest, set(long_words[RINGS_PAGE]), count, total)[0]
        others = [match_bits(rest, set(rng.sample(ws, size)), count, total)[0] for f, ws in long_words.items() if f in scores for _ in range(20)]
        print(f"  exact without {left_out}: {value:.1f} bits, {rank(value, others)}")
    print("  rare f57v words (2-20×) on other pages, per root of page length:",
          " ".join(f"{f} {v:.2f}" for f, v in sorted(hits.items(), key=lambda x: -x[1])[:8]),
          f"| f66r place {sorted(hits.values(), reverse=True).index(hits[COLUMN_PAGE]) + 1} of {len(hits)}")


def report_rare_signs(words):
    print("\n## 3. rare ring signs outside f57v")
    for sign in ("@169;", "@170;", "@171;", "@172;", "v", "x"):
        alone = Counter(f for f, ws in words.items() for w in ws if w == sign and f != RINGS_PAGE)
        inside = Counter(f for f, ws in words.items() for w in ws if sign in w and w != sign and f != RINGS_PAGE)
        print(f"  {sign:6} alone {dict(alone)}  inside words {dict(inside)}")
    loose = Counter({f: sum(len(glyphs(w)) == 1 for w in ws) for f, ws in words.items() if f != RINGS_PAGE})
    share = loose[COLUMN_PAGE] / sum(loose.values())
    print(f"  f66r holds {loose[COLUMN_PAGE]} of {sum(loose.values())} single signs ({share:.1%}): two rare ones both there by chance {share ** 2:.2%}")
    print("  pages with most single signs:", loose.most_common(6))


def report_order(rng):
    print("\n## 4. order of the matched words: column against angle from the start line")
    pairs = {"exact + doly, qokal, qotesy to nearest": [("saly", 316.5), ("qotesy", 117.4), ("doly", 252), ("saiin", 301.5), ("qokal", 236)],
             "same, qotesy to otey of ring 3": [("saly", 316.5), ("qotesy", 321.6), ("doly", 252), ("saiin", 301.5), ("qokal", 236)]}
    for name, chosen in pairs.items():
        turned = [(a - 306) % 360 for _, a in chosen]
        def steps(row):
            return sum(b > a for i, a in enumerate(row) for b in row[i + 1:])

        real = steps(turned)
        every = [steps(p) for p in permutations(turned)]
        print(f"  {name}: angles {[round(t) for t in turned]}, {real} of {max(every)} pairs run forwards; "
              f"stirred orders as good {sum(e >= real for e in every) / len(every):.0%}")


def nearest(places, value, circle=None):
    distance = (lambda p: min(abs(p - value) % circle, circle - abs(p - value) % circle)) if circle else (lambda p: abs(p - value))
    return min(places, key=lambda s: distance(s[1]))[0]


def report_neighbours(rng):
    print("\n## 5. the single sign beside the word, in the column and on the 17-sign ring")
    chosen = [("saly", 316.5), ("salf", 316.5), ("qotesy", 117.4), ("qotesy", 321.6), ("doly", 252), ("saiin", 301.5), ("qokal", 236), ("qokal", 243)]
    column_y = dict(COLUMN_WORDS)
    for word, angle in chosen:
        print(f"  {word:7} column: {nearest(COLUMN_SIGNS, column_y[word]):6} ring at {angle:5.1f}°: {nearest(SIGN_RING, angle, 360)}")
    def same(shift):
        return sum(nearest(COLUMN_SIGNS, column_y[w]) == nearest(SIGN_RING, a + shift, 360) for w, a in chosen)

    turned = [same(rng.uniform(0, 360)) for _ in range(2000)]
    print(f"  equal signs: {same(0)} of {len(chosen)}; ring turned at random: mean {sum(turned) / len(turned):.2f}")

    def in_word(signs):
        return sum(any(s in glyphs(w) for s in [nearest(signs, y)]) for w, y in COLUMN_WORDS)

    signs, ys = zip(*COLUMN_SIGNS)
    real = in_word(COLUMN_SIGNS)
    shuffled = [in_word(list(zip(rng.sample(signs, len(signs)), ys))) for _ in range(SHUFFLES)]
    print(f"  column word contains the sign beside it: {real} of {len(COLUMN_WORDS)} "
          f"({', '.join(w + ' ' + nearest(COLUMN_SIGNS, y) for w, y in COLUMN_WORDS if nearest(COLUMN_SIGNS, y) in glyphs(w))}); "
          f"stirred signs mean {sum(shuffled) / SHUFFLES:.1f}, as many in {sum(s >= real for s in shuffled) / SHUFFLES:.1%}")
    for ring, row in RING_WORDS.items():
        def inside(shift):
            return sum(nearest(SIGN_RING, a + shift, 360) in glyphs(w) for w, a in row)

        turned = [inside(rng.uniform(0, 360)) for _ in range(2000)]
        print(f"  ring {ring} word contains the ring sign at its angle: {inside(0)} of {len(row)}; "
              f"turned mean {sum(turned) / len(turned):.1f}, as many in {sum(t >= inside(0) for t in turned) / 2000:.0%}")


def fit(ys):
    n, mean_i, mean_y = len(ys), (len(ys) - 1) / 2, sum(ys) / len(ys)
    slope = sum((i - mean_i) * (y - mean_y) for i, y in enumerate(ys)) / sum((i - mean_i) ** 2 for i in range(n))
    spread = (sum((y - mean_y - slope * (i - mean_i)) ** 2 for i, y in enumerate(ys)) / n) ** .5
    return slope, spread


def report_column_layout(rng):
    print("\n## 6. how the column was laid out")
    for name, row in (("single signs", COLUMN_SIGNS), ("words", COLUMN_WORDS), ("text lines", TEXT_LINES)):
        slope, spread = fit([y for _, y in row])
        print(f"  {name:12} {len(row)}: step {slope:.1f} px, scatter {spread:.0f} px")
    pairs = [(s, y, min(TEXT_LINES, key=lambda t: abs(t[1] - y))) for s, y in COLUMN_SIGNS]
    print("  sign -> nearest text line (its first sign), offset px:")
    print("   ", " ".join(f"{s}:{TEXT_LINES.index(t) + 1}{t[0]}{y - t[1]:+d}" for s, y, t in pairs))
    real = sum(s == t[0] for s, _, t in pairs)
    signs = [s for s, _ in COLUMN_SIGNS]
    shuffled = [sum(s == t[0] for s, (_, _, t) in zip(rng.sample(signs, len(signs)), pairs)) for _ in range(SHUFFLES)]
    print(f"  sign = first sign of its text line: {real}; stirred mean {sum(shuffled) / SHUFFLES:.1f}, as many in {sum(x >= real for x in shuffled) / SHUFFLES:.0%}")
    half = len(signs) // 2
    print(f"  first 17 against second 17 signs, same place same sign: {sum(a == b for a, b in zip(signs, signs[half:]))}")


def report_sign_order(rng):
    print("\n## 7. column signs in ring order (next sign = next ring place; sh = s, p = f)")
    ring = [s for s, _ in SIGN_RING[:17]]
    place = {s: i for i, s in enumerate(ring)} | {"p": ring.index("f"), "sh": ring.index("s")}
    signs = [s for s, _ in COLUMN_SIGNS]
    for step in (1, -1, 2, -2, 3, -3):
        def steps(row):
            return [(a, b) for a, b in zip(row, row[1:]) if a in place and b in place and (place[b] - place[a]) % 17 == step % 17]

        real = steps(signs)
        shuffled = [len(steps(rng.sample(signs, len(signs)))) for _ in range(5000)]
        print(f"  step {step:+d}: {len(real)} {' '.join(a + b for a, b in real)}; stirred mean {sum(shuffled) / 5000:.1f}, as many in {sum(s >= len(real) for s in shuffled) / 5000:.0%}")
    def pair(row):
        before = dict(zip(row[1:], row))
        return before.get("@169;") in ("f", "p"), before.get("@172;") == "c"

    stirred = [pair(rng.sample(signs, len(signs))) for _ in range(SHUFFLES)]
    print(f"  both f/p before @169 and c before @172, as on the ring: stirred columns {sum(all(p) for p in stirred) / SHUFFLES:.1%}; c before @172 alone {sum(p[1] for p in stirred) / SHUFFLES:.1%}")
    counts = Counter(signs)
    print("  on the ring, not in the column:", " ".join(s for s in ring if s not in counts and not (s == "f")), "| in the column, not on the ring:",
          " ".join(s for s in counts if s not in place))


def report_third_list(rng):
    print("\n## 9. the f49v column (26 signs on 26 text lines) beside the ring and the f66r column (sh = s, p = f, disputed @169 = o)")
    alike = {"p": "f", "sh": "s", "@169;": "o"}
    third, column, ring = ([alike.get(x, x) for x in row] for row in (F49V_SIGNS, [s for s, _ in COLUMN_SIGNS], [s for s, _ in SIGN_RING[:17]]))
    ring[9] = "@169;"
    print("  in all three:", " ".join(sorted(set(third) & set(column) & set(ring))), "| only ring + f66r:", " ".join(sorted(set(column) & set(ring) - set(third))),
          "| only ring + f49v:", " ".join(sorted(set(third) & set(ring) - set(column))), "| only f49v:", " ".join(sorted(set(third) - set(ring) - set(column))))

    def shared_steps(row, order):
        steps = set(zip(order, order[1:]))
        return [a + b for a, b in zip(row, row[1:]) if (a, b) in steps]

    for name, row, order in (("f66r in f49v order", column, third), ("f49v in ring order", third, ring + ring[:1]), ("f66r in ring order", column, ring + ring[:1])):
        real = shared_steps(row, order)
        stirred = [len(shared_steps(rng.sample(row, len(row)), order)) for _ in range(SHUFFLES)]
        print(f"  {name}: {len(real)} steps {' '.join(real)}; stirred mean {sum(stirred) / SHUFFLES:.1f}, as many in {sum(x >= len(real) for x in stirred) / SHUFFLES:.1%}")


def report_start_line():
    print("\n## 8. the start line through the four rings")
    (x1, y1), (x2, y2) = START_LINE[1], START_LINE[4]
    length = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5
    def off(p):
        return ((x2 - x1) * (p[1] - y1) - (y2 - y1) * (p[0] - x1)) / length / PIXELS_PER_MM

    print("  distance of each stroke from the line through the outer and inner stroke, mm:", {r: round(off(p), 1) for r, p in START_LINE.items()})
    print(f"  the line passes the centre at {abs(off(CENTRE)):.0f} mm")


def main():
    rng = random.Random(SEED)
    words, language = page_words()
    count = Counter(w for ws in words.values() for w in ws)
    report_shared_words(words, count)
    report_pages(words, language, count, rng)
    report_rare_signs(words)
    report_order(rng)
    report_neighbours(rng)
    report_column_layout(rng)
    report_sign_order(rng)
    report_start_line()
    report_third_list(rng)


if __name__ == "__main__":
    main()
