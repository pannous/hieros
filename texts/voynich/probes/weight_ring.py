#!/usr/bin/env python3
"""User's weight reading of the f57v innermost ring (line 5): 17 single signs + aiin, read with the outer ring places
(o = 1, s = 12). Doubling row 1 2 4 8 16 and tripling row 1 3 9 appear in order. How often does a shuffle of the same
17 numbers give that, and how often its tighter form (2 4 8 adjacent, 1 first)? Every number 1-15 is a sum of 1 2 4 8,
so only the order can carry evidence.
"rows" (user's wish for more structures of this kind, 2026-12-31): every row of single signs in the book (inner ring, f49v and f66r columns,
f76r edge signs), read with the ring places, against famous number rows, equal steps and rounds; each against the same row stirred.
"end" (user's question, 2026-12-31): what makes the last five signs of the f49v column, d y c k y, special, and does a margin sign say
anything about its text line (word count, signs, first sign, likeness of lines with the same margin sign)?
"loops": does any other row (first or last signs of lines, words, labels) go round with a fixed period?
"sizes": how many words and signs has every ring; does a long text (ring, page) repeat its signs at one fixed distance; do the paragraphs of
the star pages (opening sign, lines, words) go round?
"endings": the row opens o v l r m aiin, and l r m aiin are the four endings after a and o in the text; how often does a stirred row do that?
"wheels": the labels of the month and sky wheels with the ring numbers put in, printed for reading by eye.
"builders": two or more single signs before a word: does the word hold the last two again (o d okeeod)? Against the same words dealt again.
"closers": words like ary, saly, arar: how often last in their label, ring text or line, against their share of the places?
"twins": do neighbours like chol chor and strings like chol s aiin okol = chor s aiin okor gather when -l and -r are one sound?
"refrains": strings of four words that return with other endings (sheol qokaiin shckhy lchey = sheol qokain shckhey lchedy).
"column": the f66r column with the ring numbers (@195 = @172 = 17, seen by the user 2026-12-31), and how often it holds the start of the inner row, o ? l r, when stirred.
"spells": side words of f66r in our Chinese reading (sa-li, ra-ri …): which two-character pieces of real Chinese spells sound so, and are
such pieces commoner there than in sutras and medical books of the same length?
usage: PYTHONPATH=. python3 weight_ring.py [rows|end|loops|sizes|endings|wheels|builders|column|spells|closers|twins|refrains] > weight_ring[_rows].out"""
import random
import re
import sys
from collections import Counter, defaultdict

from voynich_corpus import tokens

RING = [1, 5, 2, 4, 8, 3, 13, 16, 9, 12, 15, 2, 7, 6, 2, 4, 14]   # aiin left out
DOUBLING, TRIPLING, PARTIAL_SUMS = (1, 2, 4, 8, 16), (1, 3, 9), (1, 3, 7, 15)
SHUFFLES, SEED = 200_000, 17
INNER_SIGNS, TEXT_ENDINGS = "o v l r m aiin d @170 c f s y l k x l r @171".split(), {"l", "r", "m", "aiin"}
WEIGHED_PAGES = ("f103r", "f99r", "f88r")  # recipes and jars, printed for reading by eye
WHEELS = ("f67r1", "f67r2", "f67v1", "f67v2", "f68r3", "f68v1", "f68v2", "f68v3")
SPELL_CHARACTERS = dict(zip("囉唎哩嚧娑皤跢怛伽迦馱醯", "羅利里盧沙婆多旦加加陀兮"))  # used only where the dialect table lacks the spell character
OPEN_A, OPEN_O, THEN_LI = "[aɑɐ]+", "[oɔuə]+", " [lr]ˠ?[ieəj]+"
SIDE_SHAPES = {  # side word: the two syllables as sound classes, r and l as one sound
    "rary": f"[lr]ˠ?{OPEN_A}{THEN_LI}", "dary": f"[mnŋ]{OPEN_A}{THEN_LI}", "saly": f"[sʃɕʂ]{OPEN_A}{THEN_LI}",
    "fary": f"[pbfv]ʰ?{OPEN_A}{THEN_LI}", "ykaly": f"[kgɡ]ʰ?{OPEN_A}{THEN_LI}", "doly": f"[mnŋ]{OPEN_O}{THEN_LI}",
    "raral": f"[lr]ˠ?{OPEN_A} [lr]ˠ?{OPEN_A}", "qolsa": f"[kgɡ]ʰ?{OPEN_O} [sʃɕʂ]{OPEN_A}"}
SAMPLES, DEALS = 300, 40
ENDING = r"(aiin|ain|al|ar|ol|or|am|eey|ey|eedy|edy|dy|y|s)$"
PLACE = dict(o=1, l=2, d=3, r=4, v=5, x=6, k=7, m=8, f=9, p=9, i=10, n=10, t=11, s=12, y=15, c=16, q=17)  # numbers.md, i and n = 10
A_AND_E = ((2, 0), (0, 0), (1, 1), (0, 16))  # values tried for the two signs outside the ring


def in_order(values, row):
    """row appears as a subsequence (first occurrences may be skipped: any matching occurrence counts)"""
    at = 0
    for v in values:
        if at < len(row) and v == row[at]:
            at += 1
    return at == len(row)


def adjacent(values, run):
    return any(tuple(values[i:i + len(run)]) == run for i in range(len(values) - len(run) + 1))


TESTS = {"doubling 1 2 4 8 16 in order": lambda v: in_order(v, DOUBLING),
         "tripling 1 3 9 in order": lambda v: in_order(v, TRIPLING),
         "both rows in order": lambda v: in_order(v, DOUBLING) and in_order(v, TRIPLING),
         "both, and 2 4 8 side by side": lambda v: in_order(v, DOUBLING) and in_order(v, TRIPLING) and adjacent(v, (2, 4, 8)),
         "partial sums 1 3 7 15 in order": lambda v: in_order(v, PARTIAL_SUMS),
         "1 first": lambda v: v[0] == 1}

FAMOUS = {"doubling 1 2 4 8 16": DOUBLING, "tripling 1 3 9": TRIPLING, "Fibonacci 1 2 3 5 8 13": (1, 2, 3, 5, 8, 13), "squares 1 4 9 16": (1, 4, 9, 16),
          "triangles 1 3 6 10 15": (1, 3, 6, 10, 15), "odd 1 3 5 7 9": (1, 3, 5, 7, 9), "primes 2 3 5 7 11": (2, 3, 5, 7, 11)}
PLACES = 17
PERIODS = range(3, 18)
SHORTEST = 9
LOOP_SHUFFLES = 2000
LOOPS_SHOWN = 30
HABIT_PAGES = 50_000
DISTANCE_SHUFFLES = 200
LONGEST_DISTANCE = 120
UNIT = re.compile(r"ch|sh|qo|.")
SIGN = re.compile(r"ch|sh|@\d+;|.")
CLOSE = 5  # the first four of a row within this many neighbours
F76R_SIGNS = "s d q o l k r s".split()  # beside the text lines 4 to 37; the ninth and last, s, follows the first eight
ROUND = "p o r y c @140; k s".split()  # the loop read from the f49v column, f and p taken as one sign as at ring place 9


def close(values, row):
    return any(in_order(values[i:i + CLOSE], row[:4]) for i in range(len(values) - CLOSE + 1))


def equal_steps(values):
    """most neighbours that lie the same way apart on the ring"""
    return max(Counter((b - a) % PLACES for a, b in zip(values, values[1:]) if b != a).values())


def repeated_joints(row):
    """neighbours whose pair of signs comes back in the row"""
    pairs = Counter(zip(row, row[1:]))
    return sum(n for n in pairs.values() if n > 1)


def rows():
    from ring_column import COLUMN_SIGNS, F49V_SIGNS, SIGN_RING
    alike = {"p": "f", "sh": "s", "@195;": "@172;", "@192;": "r"}
    place = {sign: n for n, (sign, _) in enumerate(SIGN_RING[:PLACES], 1)}
    written = {"inner ring": "o v l r m aiin d @170; c f s y l k x l r @171;".split(), "f49v column": F49V_SIGNS,
               "f66r column": [s for s, _ in COLUMN_SIGNS], "f76r edge": [*F76R_SIGNS, "s"]}
    rng = random.Random(SEED)
    for name, row in written.items():
        row = [alike.get(x, x) for x in row]
        values = [place[x] for x in row if x in place]
        tests = {f"{n}, in order": lambda r, v, w=w: in_order(v, w) for n, w in FAMOUS.items()}
        tests |= {f"{n}, first four within {CLOSE}": lambda r, v, w=w: close(v, w) for n, w in FAMOUS.items() if len(w) > 3}
        tests |= {"same step on the ring": lambda r, v: equal_steps(v), "joints that come back": lambda r, v: repeated_joints(r)}
        real = {n: t(row, values) for n, t in tests.items()}
        reached = Counter()
        for _ in range(SHUFFLES // 10):
            r = rng.sample(row, len(row))
            v = [place[x] for x in r if x in place]
            reached.update(n for n, t in tests.items() if t(r, v) >= real[n])
        print(f"\n## {name}: {' '.join(row)}\n   ring places {values}")
        for n in tests:
            if real[n]:
                print(f"   {n:46} {'yes' if real[n] is True else real[n]:>4}   stirred as good {reached[n] / (SHUFFLES // 10):8.3%}")
    column = [alike.get(x, x) for x in F49V_SIGNS]
    loop = [alike.get(x, x) for x in ROUND]
    follows = dict(zip(loop, loop[1:] + loop[:1]))
    kept = [follows.get(a) == b for a, b in zip(column, column[1:])]
    print(f"\nf49v as one loop of eight ({' '.join(loop)}): {sum(kept)} of {len(kept)} steps kept; broken at "
          + ", ".join(f"{a} {b}" for (a, b), k in zip(zip(column, column[1:]), kept) if not k))


def rank_link(xs, ys):
    """rank correlation, equal values share their mean rank"""
    from statistics import correlation

    def ranks(v):
        return [sum(x < y for x in v) + sum(x == y for x in v) / 2 for y in v]
    return abs(correlation(ranks(xs), ranks(ys)))


def end():
    from itertools import combinations
    from ring_column import F49V_SIGNS, SIGN_RING
    from voynich_corpus import glyphs, tokens
    alike = {"p": "f"}
    margin = [alike.get(x, x) for x in F49V_SIGNS]
    lines = {}
    for t in tokens():
        if t.folio == "f49v" and t.locus_type[0] == "P":
            lines.setdefault(t.line, []).append(t.word)
    lines = list(lines.values())
    assert len(lines) == len(margin)
    ring = {alike.get(sign, sign): n for n, (sign, _) in enumerate(SIGN_RING[:PLACES], 1)} | {"@140;": 5}
    first_run = {sign: n for n, sign in enumerate("o r y c @140; k s f".split(), 1)} | {"d": 9}
    signs = [Counter(c for w in line for c in glyphs(w)) for line in lines]
    facts = {"words in the line": [len(line) for line in lines], "signs in the line": [sum(c.values()) for c in signs],
             "tall signs k t p f": [sum(c[x] for x in "ktpf") for c in signs]}

    def share(a, b):
        return len(set(a) & set(b)) / len(set(a) | set(b))
    tests = {f"{fact} by {name}": lambda m, v=v, number=number: rank_link([number[x] for x in m], v)
             for fact, v in facts.items() for name, number in (("ring number", ring), ("f49v number", first_run))}
    tests["margin sign opens its line"] = lambda m: sum(alike.get(glyphs(line[0])[0], glyphs(line[0])[0]) == x for x, line in zip(m, lines))
    tests["how often the margin sign stands in its line"] = lambda m: sum(c[x] for x, c in zip(m, signs))
    pairs = {(i, j): share(lines[i], lines[j]) for i, j in combinations(range(len(lines)), 2)}
    tests["same words in lines with the same margin sign"] = lambda m: sum(v for (i, j), v in pairs.items() if m[i] == m[j])
    rng = random.Random(SEED)
    print("Does the margin sign of f49v say anything about its line? stirred = margin signs dealt among the lines")
    for name, test in tests.items():
        real = test(margin)
        print(f"   {name:50} {real:6.2f}   stirred as high {sum(test(rng.sample(margin, len(margin))) >= real for _ in range(2000)) / 2000:6.1%}")
    tail = margin[-5:]
    print(f"\nend {' '.join(tail)}: ring numbers {[ring[x] for x in tail]}, f49v numbers (d is not in the loop, shown as 9) {[first_run[x] for x in tail]}")
    full, weights = {1, 3, 7, 15}, set(DOUBLING)
    others = [n for x, n in ring.items() if x in "oldrkmfts" and len(x) == 1]
    drawn = list(combinations(others, 2))
    print(f"y c = 15 16 also stand in the loop; the two other signs, d k = 3 7, are both full sums 1 3 7: {sum(set(p) <= full for p in drawn) / len(drawn):.1%} "
          f"of pairs of the common signs {sorted(others)}; both a weight or a full sum: {sum(set(p) <= full | weights for p in drawn) / len(drawn):.1%}")


def best_period(row):
    """(excess over chance, period, signs equal to the one a period earlier, places) of the best period"""
    share = sum((row.count(x) / len(row)) ** 2 for x in set(row))
    fits = []
    for period in PERIODS:
        places = len(row) - period
        if places >= period:
            same = sum(row[i] == row[i + period] for i in range(places))
            fits.append(((same - share * places) / (places * share * (1 - share) + 1e-9) ** 0.5, period, same, places))
    return max(fits, default=(0, 0, 0, 0))


def loops():
    """does any other row of the book go round like the f49v column? first and last signs of the lines, of the words in a line, of the labels"""
    rng, rows_of = random.Random(SEED), defaultdict(list)
    for t in tokens():
        signs = UNIT.findall(t.word) if t.word.isalpha() else []
        if not signs:
            continue
        kind = "text" if t.locus_type[0] == "P" else "labels"
        if kind == "labels" or t.line_pos in ("first", "only"):
            rows_of[t.folio, f"{kind}: first signs"].append(signs[0])
        if kind == "labels" or t.line_pos in ("last", "only"):
            rows_of[t.folio, f"{kind}: last signs"].append(signs[-1])
        if kind == "text":
            rows_of[f"{t.folio}.{t.line}", "words of one line: first signs"].append(signs[0])
    rows_of["f49v", "margin column"] = "p o r y c @140; k s p o r y c @140; s p o r y c @140; d y c k y".split()
    found, tried = [], Counter()
    for (place, kind), row in rows_of.items():
        if len(row) < SHORTEST or len(set(row)) < 3:
            continue
        tried[kind] += 1
        best = best_period(row)
        chance = sum(best_period(rng.sample(row, len(row)))[0] >= best[0] for _ in range(LOOP_SHUFFLES)) / LOOP_SHUFFLES
        found.append((chance, place, kind, best, row))
    for kind, n in tried.items():
        print(f"{kind:32} {n:5} rows, chance below 1 %: {sum(f[0] < .01 and f[2] == kind for f in found):3} ({n / 100:.1f} expected)")
    for chance, place, kind, (_, period, same, places), row in sorted(found, key=lambda f: (f[0], -f[3][0]))[:LOOPS_SHOWN]:
        print(f"{chance:.4f} {place:9} {kind:31} period {period:2}, {same} of {places} the same: {' '.join(row)}")


def steady_steps(places):
    """(times in a row, step) of the longest run of equal distances"""
    steps = [b - a for a, b in zip(places, places[1:])]
    best, length = (0, 0), 0
    for i, step in enumerate(steps):
        length = length + 1 if i and steps[i - 1] == step else 1
        best = max(best, (length, step))
    return best


def steady_qo_lines():
    """pages whose qo- lines come at one steady distance; control: as many qo- lines dealt over the same page, never two running where the page has none"""
    rng, opens = random.Random(SEED), defaultdict(dict)
    for t in tokens():
        if t.locus_type[0] == "P" and t.line_pos in ("first", "only"):
            opens[t.folio][t.line] = t.word
    pages = {}
    for folio, lines in opens.items():
        pages[folio] = ([i for i, word in enumerate(lines.values(), 1) if word.startswith("qo")], len(lines))
    found = sorted(((steady_steps(at), folio) for folio, (at, _) in pages.items()), reverse=True)

    def dealt(at, lines):
        if any(b - a == 1 for a, b in zip(at, at[1:])):
            return sorted(rng.sample(range(1, lines + 1), len(at)))
        return [x + i for i, x in enumerate(sorted(rng.sample(range(1, lines - len(at) + 2), len(at))))]
    longest = [sorted((steady_steps(dealt(*page))[0] for page in pages.values()), reverse=True)[:2] for _ in range(LOOP_SHUFFLES)]
    print(f"\nsteady distance between lines that open with qo-: longest on one page in the dealt book {found[0][0][0]} or more: {sum(x[0] >= found[0][0][0] for x in longest) / LOOP_SHUFFLES:.2%}; "
          f"second page {found[1][0][0]} or more: {sum(x[1] >= found[1][0][0] for x in longest) / LOOP_SHUFFLES:.1%}")
    for (times, step), folio in found[:6]:
        at = pages[folio][0]
        print(f"  {folio:7} step {step}, {times} times running; qo- lines {at} of {pages[folio][1]}: {' '.join(word for word in opens[folio].values() if word.startswith('qo'))}")


def pair_habit_pages():
    """can the habit "each opening is chosen by the opening above" write the steady qo- lines by itself? baths and f76r, the judged page left out of the table"""
    rng, pages = random.Random(SEED), defaultdict(list)
    for t in tokens():
        if t.locus_type[0] == "P" and t.line_pos in ("first", "only") and (t.I == "B" or t.folio == "f76r"):
            pages[t.folio].append(UNIT.findall(t.word)[0])

    def table(left_out):
        after = defaultdict(list)
        for folio, row in pages.items():
            if folio not in left_out:
                for above, below in zip(row, row[1:]):
                    after[above].append(below)
        return after

    def written(row, after):
        out = [row[0]]
        while len(out) < len(row):
            out.append(rng.choice(after.get(out[-1]) or after["o"]))
        return out

    def longest(row):
        return steady_steps([i for i, x in enumerate(row) if x == "qo"])[0]
    print(f"\npages written with the pair habit only (each opening drawn from what stands under the same opening elsewhere in the baths), {HABIT_PAGES} each")
    for folio in ("f78v", "f76r"):
        row, after = pages[folio], table({"f78v", "f76r"})
        single = {x: sum(pages.values(), []) for x in after}
        for name, source in {"pair habit": after, "openings alone": single}.items():
            drawn = [written(row, source) for _ in range(HABIT_PAGES)]
            alike = [d for d in drawn if abs(d.count("qo") - row.count("qo")) <= 1]
            print(f"  {folio} {name:15} run of {longest(row)} steps or more: {sum(longest(d) >= longest(row) for d in drawn) / HABIT_PAGES:.2%}; "
                  f"among pages with as many qo- lines ({len(alike)}): {sum(longest(d) >= longest(row) for d in alike) / len(alike):.2%}")
    after = table({"f78v", "f76r"})
    books = [sorted((longest(written(row, after)) for row in pages.values()), reverse=True) for _ in range(LOOP_SHUFFLES)]
    first, second = sorted((longest(row) for row in pages.values()), reverse=True)[:2]
    print(f"  all {len(pages)} pages written so: one page with {first} or more {sum(b[0] >= first for b in books) / LOOP_SHUFFLES:.1%}, two pages with {second} or more {sum(b[1] >= second for b in books) / LOOP_SHUFFLES:.1%}, "
          f"both {sum(b[0] >= first and b[1] >= second for b in books) / LOOP_SHUFFLES:.2%}")
    print("  under qo- stands:", dict(Counter(after["qo"]).most_common(8)))
    print("  qo- stands under:", {x: f"{v.count('qo')} of {len(v)}" for x, v in sorted(after.items(), key=lambda kv: -len(kv[1]))[:9]})


def fixed_distance(signs):
    """(excess over chance, distance) of the distance at which most signs stand again"""
    share = sum((n / len(signs)) ** 2 for n in Counter(signs).values())
    fits = []
    for distance in range(8, min(LONGEST_DISTANCE, len(signs) // 2) + 1):
        places = len(signs) - distance
        same = sum(a == b for a, b in zip(signs, signs[distance:]))
        fits.append(((same - share * places) / (places * share * (1 - share)) ** 0.5, distance))
    return max(fits)


def chance_of(value, row, measure, rounds):
    rng = random.Random(SEED)
    return sum(measure(rng.sample(row, len(row))) >= value for _ in range(rounds)) / rounds


def sizes():
    rings, pages, paragraphs = defaultdict(list), defaultdict(lambda: defaultdict(list)), defaultdict(list)
    for t in tokens():
        if t.locus_type[0] == "C":
            rings[t.folio, t.line].append(t.word)
        elif t.locus_type[0] == "P" and t.word.isalpha():
            pages[t.folio][t.line].append(t.word)
            if t.I == "S":
                if t.para_start and t.line_pos in ("first", "only"):
                    paragraphs[t.folio].append([])
                if paragraphs[t.folio]:
                    paragraphs[t.folio][-1].append((t.line, t.word))
    print("## rings: words, signs (ch and sh one sign), letters")
    for (folio, line), words in rings.items():
        print(f"  {folio:7} ring line {line:3}: {len(words):3} words {len(SIGN.findall(''.join(words))):4} signs {sum(map(len, words)):4} letters")

    def spelled(lines):
        return UNIT.findall("".join(word for line in lines for word in line))
    texts = {f"{folio} ring {line}": [words] for (folio, line), words in rings.items()} | {folio: list(lines.values()) for folio, lines in pages.items()}
    found, rng = [], random.Random(SEED)
    for name, lines in texts.items():
        if len(spelled(lines)) >= 60:
            excess, distance = fixed_distance(spelled(lines))
            as_good = sum(fixed_distance(spelled([rng.sample(line, len(line)) for line in lines]))[0] >= excess for _ in range(DISTANCE_SHUFFLES))
            found.append((as_good / DISTANCE_SHUFFLES, -excess, distance, name))
    print(f"\n## the same sign again at one fixed distance (8 to {LONGEST_DISTANCE} signs), words stirred inside their line as control: {len(found)} texts, "
          f"chance below 1 %: {sum(f[0] < .01 for f in found)} ({len(found) / 100:.1f} expected)")
    for chance, excess, distance, name in sorted(found)[:15]:
        print(f"  {chance:.3f} {name:16} distance {distance:3}, excess {-excess:.1f}")
    print("\n## star pages: the paragraphs as a row (opening sign; lines; words)")
    rows = {"opening sign": lambda p: UNIT.findall(p[0][1])[0], "lines": lambda p: len({line for line, _ in p}), "words": len}
    whole = {name: [value(p) for page in paragraphs.values() for p in page] for name, value in rows.items()}
    for folio, page in paragraphs.items():
        cells = []
        for name, value in rows.items():
            row = [value(p) for p in page]
            best = best_period(row)
            chance = chance_of(best[0], row, lambda r: best_period(r)[0], LOOP_SHUFFLES) if len(row) >= SHORTEST else None
            cells.append(f"{name} {' '.join(map(str, row))}" + (f" [period {best[1]}, {best[2]} of {best[3]}, chance {chance:.2f}]" if chance is not None else ""))
        print(f"  {folio:6} {len(page):3} paragraphs | " + " | ".join(cells))
    for name, row in whole.items():
        best = best_period(row)
        print(f"  whole section, {name}: {len(row)} paragraphs, period {best[1]}, {best[2]} of {best[3]}, chance {chance_of(best[0], row, lambda r: best_period(r)[0], LOOP_SHUFFLES):.3f}")


def endings():
    """the four endings of the text side by side in the inner row, against the row stirred; and how much of the text they close"""
    rng = random.Random(SEED)
    found = Counter()
    for _ in range(SHUFFLES):
        row = rng.sample(INNER_SIGNS, len(INNER_SIGNS))
        at = [i for i in range(len(row) - 3) if set(row[i:i + 4]) == TEXT_ENDINGS]
        found["side by side anywhere"] += bool(at)
        found["at places 3 to 6, as in the ring"] += 2 in at
    for name, n in found.items():
        print(f"{name}: {n} of {SHUFFLES} stirred rows")
    words = [t.word for t in tokens() if t.locus == "P" and t.word.isalpha()]
    closed = Counter(m[0] for w in words if (m := re.search(r"[oa](?:[lrm]|i*n)$", w)))
    print(f"words ending in o or a + l, r, m or strokes with n: {sum(closed.values()) / len(words):.0%}: " + ", ".join(f"{e} {n}" for e, n in closed.most_common()))


    lines, turns = defaultdict(list), Counter()
    for t in tokens():
        if t.locus == "P":
            lines[t.folio, t.line].append(t)
    for (folio, line), row in lines.items():
        weights = [ending_weight(t.word) for t in row]
        known = [w for w in weights if w]
        turns.update("rising" if b > a else "falling" if b < a else "same again" for a, b in zip(known, known[1:]))
        if folio in WEIGHED_PAGES:
            print(f"{folio} {'¶' if row[0].para_start else ' '}{line:>3}  {' '.join(str(w or '.') for w in weights):50} sum {sum(known)}")
    print("next weight in the line, whole book:", dict(turns))


def ending_weight(word):
    """-l 2, -r 4, -m 8, strokes with n: 2 for the a and 10 for each stroke (aiin 32); other words none"""
    end = re.search(r"(?:[lrm]|i*n)$", word)
    return end and ({"l": 2, "r": 4, "m": 8}.get(end[0]) or 2 + 10 * len(end[0]))


def builders():
    lines, found = defaultdict(list), []
    for t in tokens():
        lines[t.folio, t.line, t.locus].append(t.word)
    for place, words in lines.items():
        for i in range(2, len(words)):
            if len(words[i]) > 1 and len(words[i - 1]) == len(words[i - 2]) == 1:
                found.append((place, words[i - 2] + words[i - 1], words[i]))

    def holds(signs, word):
        return re.search(".*".join(map(re.escape, signs)), word) is not None
    for (folio, line, _), signs, word in found:
        print(f"{folio}.{line} {' '.join(signs)} · {word}{'   <- holds them' if holds(signs, word) else ''}")
    rng, dealt, words = random.Random(SEED), 0, [word for *_, word in found]
    for _ in range(2000):
        rng.shuffle(words)
        dealt += sum(holds(signs, word) for (_, signs, _), word in zip(found, words))
    print(f"{sum(holds(s, w) for _, s, w in found)} of {len(found)} words hold the signs before them, dealt again {dealt / 2000:.1f}")


def column():
    signs = [t.word for t in tokens() if t.folio == "f66r" and t.locus == "L" and (len(t.word) == 1 or t.word in ("sh", "@169;", "@172;", "@195;"))]
    print(" ".join(f"{s}={ {**PLACE, 'sh': 16, '@169;': 10, '@172;': 17, '@195;': 17}.get(s, '?')}" for s in signs))

    def opens_like_the_ring(row):
        return any(row[i] == "o" and row[i + 2:i + 4] == ["l", "r"] for i in range(len(row) - 3))
    rng = random.Random(SEED)
    print(f"o ? l r in the column: {opens_like_the_ring(signs)}, stirred {sum(opens_like_the_ring(rng.sample(signs, len(signs))) for _ in range(SHUFFLES))} of {SHUFFLES}")


def wheels():
    labels = defaultdict(list)
    for t in tokens():
        if t.folio in WHEELS and t.locus in "RL":
            labels[t.folio, t.locus, t.line].append(t.word)
    print("label: ring numbers (a = 2, e left out); sums with a, e = " + ", ".join(map(str, A_AND_E)))
    for (folio, locus, line), words in labels.items():
        signs = re.findall(r"[cs]h|.", re.sub(r"c([ktpf])h", r"ch\1", "".join(words)))
        if all(u.isalpha() for u in signs):
            numbers = [[{**PLACE, "a": a, "e": e, "ch": 16, "sh": 16}.get(u, 0) for u in signs] for a, e in A_AND_E]
            print(f"{folio} {locus}{line:>3} {' '.join(words)}: {' '.join(str(n) for n in numbers[0] if n)}; {' '.join(str(sum(n)) for n in numbers)}")


def closers():
    def like_side_word(word):
        return re.search(r"[ao][lr](y|s|f|sa|al|ar)$", word) and not re.search("[cs]h", word) and word[0] != "o" and len(word) <= 6
    lines = defaultdict(list)
    for t in tokens():
        lines[t.locus, t.folio, t.line].append(t.word)
    for locus, longest in (("L", 4), ("R", 9), ("P", 99)):
        chosen = {key: words for key, words in lines.items() if key[0] == locus and 2 <= len(words) <= longest}
        places = [(i, len(words)) for words in chosen.values() for i, word in enumerate(words) if like_side_word(word)]
        print(f"{locus}: {len(places)} words, last {sum(i == n - 1 for i, n in places)}, first {sum(i == 0 for i, _ in places)}, "
              f"by chance {sum(1 / n for _, n in places):.1f}")
        if locus != "P":
            print("  " + "; ".join(f"{folio}.{line} {' '.join(words)}" for (_, folio, line), words in chosen.items() if any(map(like_side_word, words))))


def twins():
    """neighbours and longer strings that become equal when -l and -r are one sound, beside other pairs of endings"""
    merged = {"l = r": ("r$", "l"), "aiin = ain": ("aiin$", "ain"), "eedy = edy": ("ee?dy$", "edy"), "aiin = al": ("aiin$", "al"),
              "ar = y": ("ar$", "y"), "eey = ey": ("ee?y$", "ey")}
    lines = defaultdict(list)
    for t in tokens():
        if t.locus == "P":
            lines[t.folio, t.line].append(t.word)
    rng = random.Random(SEED)

    def near_doubles(rows, same):
        return [(a, b) for row in rows for a, b in zip(row, row[1:]) if a != b and same(a) == same(b)]

    def inner_stirred(row):
        return row[:1] + rng.sample(row[1:-1], len(row) - 2) + row[-1:] if len(row) > 2 else row
    for name, (old, new) in merged.items():
        def same(word, old=old, new=new):
            return re.sub(old, new, word)
        found = near_doubles(lines.values(), same)
        chance = [len(near_doubles(map(inner_stirred, lines.values()), same)) for _ in range(SAMPLES)]
        print(f"{name}: {len(found)} near doubles, stirred {sum(chance) / SAMPLES:.1f}, as many in {sum(c >= len(found) for c in chance)} of {SAMPLES}")
        for length in (4, 3):
            strings = defaultdict(list)
            for (folio, line), row in lines.items():
                for i in range(len(row) - length + 1):
                    strings[tuple(map(same, row[i:i + length]))].append(f"{folio}.{line} {' '.join(row[i:i + length])}")
            new_ones = [s for s in strings.values() if len({x.split(" ", 1)[1] for x in s}) > 1]
            print(f"  strings of {length} that match only now: {len(new_ones)}" + ("" if length == 3 else "  " + " | ".join("; ".join(s) for s in new_ones)))


def refrains():
    """strings of four words that return with other endings, against lines whose words are dealt again among the same places of the page,
    kept by last sign and next first sign (so the joining rules stay)"""
    def stem(word):
        return re.sub(ENDING, "", word)
    lines = defaultdict(list)
    for t in tokens():
        if t.locus == "P":
            lines[t.folio, t.line].append(t.word)

    def returning(rows):
        strings = defaultdict(list)
        for key, row in rows.items():
            for i in range(len(row) - 3):
                four = row[i:i + 4]
                stems = tuple(map(stem, four))
                if sum(len(x) > 1 for x in stems) >= 3 and len(set(stems)) >= 3:
                    strings[stems].append((key, four))
        return {s: v for s, v in strings.items() if len({tuple(four) for _, four in v}) > 1}

    def dealt_again(rng):
        rows, pools = {k: list(v) for k, v in lines.items()}, defaultdict(list)
        for (folio, line), row in rows.items():
            for i, word in enumerate(row):
                pools[folio, word[0], word[-1]].append((folio, line, i))
        for places in pools.values():
            words = [rows[f, n][i] for f, n, i in places]
            for (f, n, i), word in zip(places, rng.sample(words, len(words))):
                rows[f, n][i] = word
        return rows
    rng, found = random.Random(SEED), returning(lines)
    chance = [len(returning(dealt_again(rng))) for _ in range(DEALS)]
    print(f"{len(found)} strings of four return with other endings; words dealt inside the page, first and last sign kept: "
          f"mean {sum(chance) / DEALS:.1f}, highest {max(chance)}")
    hand = {(t.folio, t.line): t.L for t in tokens()}

    def tails_crossed(rng):
        """lines change their tails where they hold the same stem: every pair of neighbouring stems stays, longer phrases break"""
        rows, places = {k: list(v) for k, v in lines.items()}, defaultdict(list)
        for key, row in rows.items():
            for i, word in enumerate(row):
                places[hand[key], stem(word)].append(key)
        for (_, shared), keys in places.items():
            for one in keys:
                other = rng.choice(keys)
                if one != other:
                    here, there = ([i for i, w in enumerate(rows[k]) if stem(w) == shared] for k in (one, other))
                    if here and there:
                        i, j = rng.choice(here), rng.choice(there)
                        rows[one], rows[other] = rows[one][:i] + rows[other][j:], rows[other][:j] + rows[one][i:]
        return rows
    chance = [len(returning(tails_crossed(rng))) for _ in range(DEALS)]
    print(f"with every pair of neighbouring stems kept: mean {sum(chance) / DEALS:.1f}, {min(chance)} to {max(chance)}, "
          f"as many in {sum(c >= len(found) for c in chance)} of {DEALS}")
    for places in sorted(found.values(), key=lambda v: -min(sum(map(len, four)) for _, four in v)):
        print("  " + "; ".join(f"{folio}.{line} {' '.join(four)}" for (folio, line), four in places))


def side_shape_hits(characters, sounds):
    """side word -> pieces of two characters that sound like it"""
    heard = [sounds.get(c) or sounds.get(SPELL_CHARACTERS.get(c), "") for c in characters]
    hits = defaultdict(Counter)
    for i, (a, b) in enumerate(zip(heard, heard[1:])):
        for word, shape in SIDE_SHAPES.items():
            hits[word][characters[i:i + 2]] += bool(a and b and re.fullmatch(shape, f"{a} {b}"))
    return {word: +pieces for word, pieces in hits.items()}


def spells():
    from homonyms import dialects
    from sequence_fit import HAN, genre_text
    texts = {genre: "".join(HAN.findall(genre_text(genre))) for genre in ("dharani", "buddhist", "medical")}
    spell, rng = texts.pop("dharani"), random.Random(SEED)
    size = min(len(spell), len(texts["buddhist"]))
    print(f"{len(spell)} spell characters, compared at {size}; hits (different side words) per text, other texts as mean of {SAMPLES} pieces")

    def total(found):
        return sum(sum(c.values()) for c in found.values()), sum(bool(c) for c in found.values())

    for dialect, sounds in dialects().items():
        found = side_shape_hits(spell, sounds)
        row = [f"spells {total(side_shape_hits(spell[:size], sounds))}"]
        for name, text in texts.items():
            starts = [rng.randrange(len(text) - size + 1) for _ in range(SAMPLES)]
            sums = [total(side_shape_hits(text[i:i + size], sounds)) for i in starts]
            row.append(f"{name} {sum(h for h, _ in sums) / SAMPLES:.1f} ({sum(d for _, d in sums) / SAMPLES:.1f})")
        print(f"\n{dialect}: {', '.join(row)}")
        for word, pieces in found.items():
            print(f"  {word:6}", " ".join(f"{piece}{n}" for piece, n in pieces.most_common(8)) or "-")


def main():
    for mode in (endings, wheels, builders, column, spells, closers, twins, refrains):
        if mode.__name__ in sys.argv:
            return mode()
    if "sizes" in sys.argv:
        return sizes()
    if "loops" in sys.argv:
        loops()
        steady_qo_lines()
        return pair_habit_pages()
    if "end" in sys.argv:
        return end()
    if "rows" in sys.argv:
        return rows()
    rng = random.Random(SEED)
    counts = dict.fromkeys(TESTS, 0)
    for _ in range(SHUFFLES):
        v = rng.sample(RING, len(RING))
        for name, test in TESTS.items():
            counts[name] += test(v)
    for name, test in TESTS.items():
        share = counts[name] / SHUFFLES
        print(f"{name:34} ring: {'yes' if test(RING) else 'no ':3}  shuffles: {100 * share:6.2f} %  (1 in {1 / share if share else float('inf'):.0f})")


if __name__ == "__main__":
    main()
