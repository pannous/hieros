"""Two forms of one letter, or two letters? If the writer picks either sign freely, the word around it must not matter.
Frame = the word with that sign blanked. The spread of the pair's share over frames (chi-square) is compared with the
same words after shuffling the pair inside each page; the same is done for the neighbour signs. Started with f/p, which
share place 9 of the f57v ring; k/t is the control for two real letters. Then every pair that the key might join."""
import random
import re
import sys
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

from bath_homophones import TEXTS
from entropy_languages import body
from freq_candidates import setup
from isomorph_cribs import FUZZY_VARIETIES
from sequence_fit import HAN
from voynich_corpus import tokens

UNIT = re.compile(r"ch|sh|e+|i+n|i+|.")  # the signs a pen group forms; cfh stays c f h, so that f/p and k/t are found there too
ANYWHERE, FINAL, INSIDE = "anywhere", "at the word end", "inside the word"
RING_PAIR, CONTROL = ("f", "p"), ("k", "t")
JOIN_PAIRS = ((("r", "s"), ANYWHERE), (("r", "s"), FINAL), (("ch", "sh"), ANYWHERE), (("l", "r"), FINAL), (("e", "ee"), ANYWHERE),
              (("ee", "eee"), ANYWHERE), (("in", "iin"), ANYWHERE), (("a", "o"), INSIDE))
ROUNDS = 1000
MIN_FRAME = 5
SHOWN = 14
SEED = 17
GAP = "_"
NEXT_SIGNS = ("a", "o", "y", "ch", "sh", "q", "s", "d", "k", "t", "p", "f", "l", "r", "line end")
SAMPLE_SIZE = 1867  # words with one f or p in paragraph text: every pair is also judged on that many words
SAMPLES = 100
SAMPLE_ROUNDS = 200
CLEAR = 0.05
ONE_TALL = re.compile(r"(q?o|y)?([^kt]*)([kt])([^kt]*)")  # front mark, rest before, the sign, rest after
FRONTS = ("o", "qo", "y", "", "inside")
FRONT_LEAST, RING_LEAST, PARAGRAPH_LINES, SHOWN_LINES = 5, 5, 4, 6
SAID_TWICE = {"the same word": None, "k and t": ("k", "t"), "ch and sh": ("ch", "sh"), "qo- and o-": ("^qo", "^o"), "-edy and -ey": ("edy$", "ey$"), "l and r at the end": ("l$", "r$"),
              "-ain and -aiin": ("ain$", "aiin$"), "-eey and -ey": ("(?<!e)eey$", "(?<!e)ey$")}  # a word said again right away with one part exchanged
T_OR_K_OUT = Path(__file__).with_name("gallows_frames_t_or_k.out")  # written by --t-or-k
WORDS_OUT = Path(__file__).with_name("gallows_frames_words.out")  # written by --words


def occurrences(pair, first_lines_only=False, position=ANYWHERE):
    """(page, kind of page, frame, sign before, sign after, sign) for words holding exactly one of the pair"""
    rows = []
    for t in tokens():
        if t.locus != "P" or (first_lines_only and not t.para_start):
            continue
        units = UNIT.findall(t.word)
        places = [i for i, unit in enumerate(units) if unit in pair]
        if len(places) != 1:
            continue
        i = places[0]
        at_end = i == len(units) - 1
        if (position == FINAL and not at_end) or (position == INSIDE and (at_end or i == 0)):
            continue
        rows.append((t.folio, t.I + t.L + t.H, "".join(units[:i]) + GAP + "".join(units[i + 1:]),
                     units[i - 1] if i else "^", "$" if at_end else units[i + 1], units[i]))
    return rows


def spread(keys, signs, target, share):
    seen, hits = Counter(keys), Counter(k for k, s in zip(keys, signs) if s == target)
    return sum((hits[k] - n * share) ** 2 / (n * share * (1 - share)) for k, n in seen.items() if n >= MIN_FRAME)


def shuffled_in_groups(groups, signs, rng):
    by_group = defaultdict(list)
    for i, group in enumerate(groups):
        by_group[group].append(i)
    result = list(signs)
    for places in by_group.values():
        values = [signs[i] for i in places]
        rng.shuffle(values)
        for i, value in zip(places, values):
            result[i] = value
    return result


def compare(keys, signs, shuffles, target, share):
    """(share of shuffles as uneven, effect size: 0 = the key decides nothing, 1 = it decides everything)"""
    real = spread(keys, signs, target, share)
    chance = [spread(keys, s, target, share) for s in shuffles]
    counted = sum(n for n in Counter(keys).values() if n >= MIN_FRAME)
    excess = max(0.0, real - sum(chance) / len(chance))
    return sum(c >= real for c in chance) / len(chance), (excess / counted) ** 0.5


def visible_in_small_samples(rows, target, rng):
    """In how many samples of SAMPLE_SIZE words the frame effect is still clear"""
    if len(rows) <= SAMPLE_SIZE:
        return "too few words to cut down"
    found = 0
    for _ in range(SAMPLES):
        pages, _, frames, _, _, signs = zip(*rng.sample(rows, SAMPLE_SIZE))
        shuffles = [shuffled_in_groups(pages, signs, rng) for _ in range(SAMPLE_ROUNDS)]
        found += compare(frames, signs, shuffles, target, signs.count(target) / len(signs))[0] < CLEAR
    return f"clear in {found} of {SAMPLES} samples of {SAMPLE_SIZE} words"


def report(pair, first_lines_only=False, position=ANYWHERE):
    rng = random.Random(SEED)
    rows = occurrences(pair, first_lines_only, position)
    pages, kinds, frames, before, after, signs = zip(*rows)
    target = pair[0]
    share = signs.count(target) / len(signs)
    text = "paragraph-first lines" if first_lines_only else "all paragraph text"
    print(f"\n## {pair[0]} or {pair[1]} {position}, {text}: {len(signs)} words, {target} {share:.0%}")
    shuffles = [shuffled_in_groups(pages, signs, rng) for _ in range(ROUNDS)]
    for name, keys in (("frame", frames), ("sign before", before), ("sign after", after)):
        as_uneven, effect = compare(keys, signs, shuffles, target, share)
        print(f"  {name}: effect {effect:.2f}, shuffles as uneven {as_uneven:.3f}")
        seen, hits = Counter(keys), Counter(k for k, s in zip(keys, signs) if s == target)
        print("    " + ", ".join(f"{k} {hits[k]}/{n} {hits[k] / n:.0%}" for k, n in seen.most_common(SHOWN)))
    # Forms ruled by their neighbours (like long and round s) also show a frame effect; it must vanish once both neighbours are fixed
    neighbours = list(zip(kinds, before, after))
    as_uneven, effect = compare(frames, signs, [shuffled_in_groups(neighbours, signs, rng) for _ in range(ROUNDS)], target, share)
    print(f"  frame with both neighbours and the kind of page fixed: effect {effect:.2f}, shuffles as uneven {as_uneven:.3f}")
    if not first_lines_only:
        print("  frame effect " + visible_in_small_samples(rows, target, rng))


def across_space(pair):
    """Words that open with the pair, by the last sign of the word before in the same line: a pen effect needs contact, a sound effect does not"""
    rng = random.Random(SEED)
    rows, previous = [], None
    for t in tokens():
        if t.locus == "P" and t.word[0] in pair and previous and (previous.folio, previous.line) == (t.folio, t.line) and not t.after_gap:
            rows.append((t.folio, previous.word[-1], t.word[0]))
        previous = t
    pages, endings, signs = zip(*rows)
    target = pair[0]
    share = signs.count(target) / len(signs)
    print(f"\n## {pair[0]} or {pair[1]} at the word start, by the end of the word before: {len(rows)} words, {target} {share:.0%}")
    seen, hits = Counter(endings), Counter(e for e, s in zip(endings, signs) if s == target)
    shuffles = [Counter(e for e, s in zip(endings, shuffled_in_groups(pages, signs, rng)) if s == target) for _ in range(ROUNDS)]
    for ending, n in seen.most_common(SHOWN):
        if n >= MIN_FRAME:
            as_large = sum(c[ending] >= hits[ending] for c in shuffles) / ROUNDS
            print(f"  after {ending}: {hits[ending]}/{n} {hits[ending] / n:.0%}, shuffled {sum(c[ending] for c in shuffles) / ROUNDS / n:.0%}, share as large {as_large:.3f}")


WORD_PAIRS = (("al", "ol"), ("ar", "or"), ("al", "ar"), ("ol", "or"), ("ol", "qol"), ("ain", "aiin"), ("chedy", "shedy"), ("chey", "shey"), ("qokain", "qokaiin"),
              ("qokeey", "qokeedy"), ("okaiin", "otaiin"), ("al", "aiin"), ("ol", "aiin"), ("ol", "chedy"), ("al", "chedy"))
PLACES = {"ending before": lambda w, k: UNIT.findall(w[k - 1])[-1] if k else "line start", "start after": lambda w, k: UNIT.findall(w[k + 1])[0] if k + 1 < len(w) else "line end",
          "place in line": lambda w, k: min(4, 5 * k // len(w))}


def choice_spread(rows, name, rng):
    """rows (group, first of the two?, {place: key}): spread of the choice over the keys of one place, against the same choices dealt again inside each group: (ratio, chance)"""
    keys, marks, groups = [r[2][name] for r in rows], [r[1] for r in rows], defaultdict(list)
    for i, r in enumerate(rows):
        groups[r[0]].append(i)
    share = sum(marks) / len(marks)

    def unrest(values):
        found = defaultdict(list)
        for key, v in zip(keys, values):
            found[key].append(v)
        return sum((sum(v) - len(v) * share) ** 2 / (len(v) * share * (1 - share)) for v in found.values())
    real, dealt = unrest(marks), []
    for _ in range(ROUNDS):
        moved = marks[:]
        for group in groups.values():
            values = [marks[i] for i in group]
            rng.shuffle(values)
            for i, v in zip(group, values):
                moved[i] = v
        dealt.append(unrest(moved))
    return real / (sum(dealt) / ROUNDS), sum(d >= real for d in dealt) / ROUNDS


def whole_words():
    """are two whole words one word? inside one page the choice between them must then not follow the neighbours or the place in the line"""
    lines = defaultdict(list)
    for t in tokens():
        if t.L == "B" and t.locus_type[0] == "P" and t.word.isalpha():
            lines[t.folio, t.line].append(t.word)
    rng = random.Random(SEED)
    out = ["whole words, Currier B: spread of the choice over the neighbours against the same words dealt again inside their page (1.0 = one word in two spellings), chance",
           f"  {'':22}{'places':>14}" + "".join(f"{name:>20}" for name in PLACES)]
    for a, b in WORD_PAIRS:
        rows = [(page, w[k] == a, {name: place(w, k) for name, place in PLACES.items()}) for (page, _), w in lines.items() for k in range(len(w)) if w[k] in (a, b)]
        cells = []
        for name in PLACES:
            ratio, chance = choice_spread(rows, name, rng)
            cells.append(f"{ratio:12.2f} ({chance:.3f})")
        out.append(f"  {a + ' / ' + b:22}{sum(r[1] for r in rows):6} + {sum(not r[1] for r in rows):5}" + "".join(f"{c:>20}" for c in cells))
        if {a, b} <= {"al", "ol", "ar", "or"}:
            for name in ("ending before", "start after"):
                seen = {w: Counter(r[2][name] for r in rows if r[1] == (w == a)) for w in (a, b)}
                out.append(f"      {name}: " + "; ".join(f"{w} " + ", ".join(f"{k} {n / c.total():.0%}" for k, n in c.most_common(9)) for w, c in seen.items()))
    return out


def small_words():
    """al, ar, ol, or: share of o by the sign before, share of l by the sign after, in the stars, the baths and Currier A"""
    lines = defaultdict(list)
    for t in tokens():
        if t.locus_type[0] == "P" and t.word.isalpha():
            lines[t.folio, t.line, "A" if t.L == "A" else {"S": "stars", "B": "baths"}.get(t.I, "other B")].append(t.word)
    out = ["", "al, ar, ol, or as one small word: share written with o by the sign before; share written with l by the sign after (cases)"]
    groups = ("stars", "baths", "other B", "A")
    for title, place, hit in (("o- after", "ending before", lambda w: w[0] == "o"), ("-l before", "start after", lambda w: w[1] == "l")):
        found = defaultdict(list)
        for (_, _, group), w in lines.items():
            for k, word in enumerate(w):
                if word in ("al", "ar", "ol", "or"):
                    for key in (PLACES[place](w, k), "all"):
                        found[key, group].append(hit(word))
        out.append(f"  {title:14}" + "".join(f"{g:>14}" for g in groups))
        keys = Counter()
        for (key, _), v in found.items():
            keys[key] += len(v)
        out += [f"  {key:14}" + "".join(f"{f'{sum(v) / len(v):.0%} ({len(v)})':>14}" if (v := found[key, g]) else f"{'-':>14}" for g in groups) for key, n in keys.most_common(13) if n >= 40]
    return out


def q_before_small_word():
    """does ol take q- where other o- words take it? share with q by the sign before"""
    lines = defaultdict(list)
    for t in tokens():
        if t.L == "B" and t.locus_type[0] == "P" and t.word.isalpha():
            lines[t.folio, t.line, {"S": "stars", "B": "baths"}.get(t.I, "other B")].append(t.word)
    groups, kinds = ("stars", "baths", "other B"), {"ol": ("ol", "qol"), "or": ("or", "qor"), "ok-, ot-": None}
    found = defaultdict(list)
    for (_, _, group), w in lines.items():
        for k, word in enumerate(w):
            kind = next((name for name, forms in kinds.items() if forms and word in forms), "ok-, ot-" if re.match("q?o[kt]", word) else None)
            if kind:
                before = PLACES["ending before"](w, k)
                for key in (before if before in ("y", "line start") else "other sign", "all"):
                    found[kind, key, group].append(word[0] == "q")
    out = ["", "share written with q-, by the sign before (cases)", f"  {'':26}" + "".join(f"{g:>14}" for g in groups)]
    return out + [f"  {kind:10}{'after ' + key if key != 'all' else key:16}" + "".join(f"{f'{sum(v) / len(v):.0%} ({len(v)})' if (v := found[kind, key, g]) else '-':>14}" for g in groups)
                  for kind in kinds for key in ("y", "line start", "other sign", "all")]


SMALL_WORDS = ("al", "ar", "ol", "or")
SMALL_CHARACTERS = {"之": "之", "而": "而", "也": "也", "者": "者", "all four": "之而也者", "而 + 也": "而也"}
SMALL_BOOKS = ("黃帝內經", "傷寒論", "本草")
LINE_CHARACTERS = 9  # a Chinese text without marks cut into lines as long as the Voynich's
LEAN_ROUNDS = 100


def beside_each_other(lines, chosen, rng):
    """rate per 1,000 and how often two of the chosen stand 1, 2, 3 places apart, against the same line stirred; opens and closes the line likewise"""
    marks = [[w in chosen for w in line] for line in lines]

    def counted(rows):
        return [sum(a and b for r in rows for a, b in zip(r, r[gap:])) for gap in (1, 2, 3)] + [sum(r[0] for r in rows), sum(r[-1] for r in rows)]
    real, stirred = counted(marks), []
    for _ in range(LEAN_ROUNDS):
        stirred.append(counted([rng.sample(r, len(r)) for r in marks]))
    means = [sum(column) / LEAN_ROUNDS for column in zip(*stirred)]
    rate = 1000 * sum(map(sum, marks)) / sum(map(len, marks))
    return f"{rate:8.1f}" + "".join(f"{f'{a / m:.2f} ({a})' if m else '-':>14}" for a, m in zip(real, means))


def small_characters():
    """之 而 也 者 taken as one word beside al, ar, ol, or: how common, and do they stand next to each other?"""
    rng = random.Random(SEED)
    groups = defaultdict(lambda: defaultdict(list))
    for t in tokens():
        if t.locus_type[0] == "P" and t.word.isalpha():
            groups["A" if t.L == "A" else {"S": "stars", "B": "baths"}.get(t.I, "other B")][t.folio, t.line].append(t.word)
    out = ["", "small words: per 1,000; two of them 1, 2, 3 places apart, first and last in the line, against the same line stirred (cases)",
           f"  {'':28}{'rate':>8}" + "".join(f"{h:>14}" for h in ("1 apart", "2 apart", "3 apart", "opens", "closes"))]
    for name, lines in groups.items():
        for label, chosen in (("al ar ol or", SMALL_WORDS), ("al ar", SMALL_WORDS[:2]), ("ol or", SMALL_WORDS[2:])):
            out.append(f"  {name + ', ' + label:28}" + beside_each_other(list(lines.values()), chosen, rng))
    for book in SMALL_BOOKS:
        text = "".join(HAN.findall(body(TEXTS[book])))
        lines = [text[i:i + LINE_CHARACTERS] for i in range(0, len(text) - LINE_CHARACTERS, LINE_CHARACTERS)]
        out += [f"  {book + ', ' + label:24}" + beside_each_other(lines, chosen, rng) for label, chosen in SMALL_CHARACTERS.items()]
    before = Counter()
    for t_lines in groups.values():
        for w in t_lines.values():
            for a, b in zip(w, w[1:]):
                if b in SMALL_WORDS:
                    before[b, UNIT.findall(a)[-1]] += 1
    out += ["", "sign at the end of the word before (all texts)"] + [f"  {w}: " + ", ".join(f"{sign} {n / total:.0%}" for (_, sign), n in rows[:8]) for w in SMALL_WORDS
            for rows in [sorted(((k, n) for k, n in before.items() if k[0] == w), key=lambda x: -x[1])] for total in [sum(n for _, n in rows)]]
    out += ["", "their sounds: " + "; ".join(f"{c} " + " ".join(f"{v}:{s}" for v, (s, _) in setup()[1][c].items() if v in FUZZY_VARIETIES) for c in "之而也者")]
    return out


BENCH_TALL = re.compile("[cs]he?c[kt]he*d?y")   # chckhy, shecthy ...
PLACE_ROUNDS = 300


def paragraph_places():
    """ol, or and 而, 也: how often first and last in a paragraph, and how often doubled, against the paragraph's own words stirred; then chckhy words: how many in one line, and what stands before them"""
    rng = random.Random(SEED)
    paragraphs, lines, current, page = [], defaultdict(list), None, None
    for t in tokens():
        if t.L == "B" and t.locus_type[0] == "P" and t.word.isalpha():
            if t.para_start and t.line_pos in ("first", "only") or current is None or t.folio != page:
                current = []
                paragraphs.append(current)
            page = t.folio
            current.append(t.word)
            if t.I in "SB":
                lines[t.folio, t.line].append(t.word)

    def places(texts, chosen):
        marks = [[w in chosen for w in text] for text in texts if len(text) > 3]

        def counted(rows):
            return sum(r[0] for r in rows), sum(r[-1] for r in rows), sum(a and b for r in rows for a, b in zip(r, r[1:]))
        real, stirred = counted(marks), [counted([rng.sample(r, len(r)) for r in marks]) for _ in range(PLACE_ROUNDS)]
        return f"{len(marks):8}{sum(map(sum, marks)):8}" + "".join(f"{f'{a} / {sum(v) / PLACE_ROUNDS:.1f}':>16}" for a, v in zip(real, zip(*stirred)))
    out = ["", "places in the paragraph, Currier B and Chinese books: found / expected", f"  {'':24}{'texts':>8}{'places':>8}{'first':>16}{'last':>16}{'doubled':>16}"]
    for chosen in (("ol",), ("or",), ("ol", "or", "qol", "qor"), ("al", "ar"), ("aiin", "ain"), ("chey", "shey"), ("dal", "dar"), ("chedy",), ("oly", "aly", "ory", "ary")):
        out.append(f"  {' '.join(chosen):24}" + places(paragraphs, chosen))
    for book in SMALL_BOOKS[:2]:
        texts = ["".join(HAN.findall(row)) for row in body(TEXTS[book]).splitlines()]
        out += [f"  {book + ' ' + c:20}" + places(texts, c) for c in "而也"]
    marks = [[bool(BENCH_TALL.fullmatch(w)) for w in line] for line in lines.values()]
    seen, sizes = Counter(sum(r) for r in marks), [len(r) for r in marks]
    dealt = Counter()
    by_page = defaultdict(list)
    for (page, _), r in zip(lines, marks):
        by_page[page].append(r)
    for _ in range(PLACE_ROUNDS):
        for rows in by_page.values():
            pool = [m for r in rows for m in r]
            rng.shuffle(pool)
            for r in rows:
                dealt[sum(pool.pop() for _ in r)] += 1
    out += ["", f"chckhy words in one line, stars and baths ({len(sizes)} lines): found / expected when the page is dealt again: " + ", ".join(f"{k}: {seen[k]} / {dealt[k] / PLACE_ROUNDS:.0f}" for k in range(5))]
    before, every, after = Counter(), Counter(), Counter()
    for w in lines.values():
        family = [re.sub("^q?o(?=[kt])", "o", re.sub("e+", "e", re.sub("i+", "i", x))).replace("t", "k") for x in w]
        every.update(family)
        for k, x in enumerate(w):
            if BENCH_TALL.fullmatch(x):
                before[family[k - 1] if k else "(line start)"] += 1
                after[family[k + 1] if k + 1 < len(w) else "(line end)"] += 1
    total = before.total()
    for label, c in (("before", before), ("after", after)):
        out.append(f"  {label} chckhy ({total}): " + ", ".join(f"{w} {n}" + (f" ({n / (total * every[w] / every.total()):.1f}x)" if every[w] else "") for w, n in c.most_common(12)))
    return out


def t_share(rows):
    return f"{100 * sum(r[1] for r in rows) / len(rows):3.0f} % of {len(rows):4}" if rows else f"{'-':>13}"


def tall_rows():
    """(token, is it t, front mark, word with the sign blanked) for every word with exactly one k or t"""
    rows = []
    for t in tokens():
        if m := ONE_TALL.fullmatch(t.word):
            front = "inside" if m[2] else m[1] or ""
            rows.append((t, m[3] == "t", front, (m[1] or "") + m[2] + GAP + m[4]))
    return rows


def t_or_k():
    """Share of t among k and t: by section and hand with the front mark held fixed, zodiac circle text against labels, down the rings, by line of the paragraph"""
    rng, rows = random.Random(SEED), tall_rows()
    book = Counter(r[2] for r in rows)
    out = ["share of t among k and t", f"  {'section, hand':16}{'all':>14}" + "".join(f"{(f or 'bare') + ('-' if f in ('o', 'qo', 'y') else ''):>15}" for f in FRONTS) + "   front marks mixed as in the whole book"]
    for kind in sorted({(r[0].I, r[0].H) for r in rows}):
        here = [r for r in rows if (r[0].I, r[0].H) == kind]
        if len(here) < 100:
            continue
        parts = {f: [r for r in here if r[2] == f] for f in FRONTS}
        known = {f: sum(r[1] for r in p) / len(p) for f, p in parts.items() if len(p) >= FRONT_LEAST}
        level = sum(book[f] * v for f, v in known.items()) / sum(book[f] for f in known)
        out.append(f"  {' '.join(kind):16}{t_share(here):>14}" + "".join(f"{t_share(p):>15}" for p in parts.values()) + f"   {100 * level:.0f} %")
    inside, outside = defaultdict(list), defaultdict(list)
    for r in rows:
        (inside if r[0].I == "Z" else outside)[r[3]].append(r[1])
    both = [f for f in inside if len(outside[f]) >= FRONT_LEAST]
    out += ["", f"zodiac words with the same rest as at least {FRONT_LEAST} words elsewhere: {sum(len(inside[f]) for f in both)}, with t {sum(sum(inside[f]) for f in both)}, "
            f"expected {sum(len(inside[f]) * sum(outside[f]) / len(outside[f]) for f in both):.0f}", "", "zodiac pages: circle text, labels"]
    zodiac = [r for r in rows if r[0].I == "Z"]
    for page in dict.fromkeys(r[0].folio for r in zodiac):
        out.append(f"  {page:8}" + "".join(f"{t_share([r for r in zodiac if r[0].folio == page and r[0].locus == c]):>16}" for c in "CL"))
    rings = defaultdict(list)
    for r in zodiac:
        if r[0].locus == "C":
            rings[r[0].folio, r[0].line].append(r[1])
    rings = {k: v for k, v in rings.items() if len(v) >= RING_LEAST}

    def halves(units):
        first, second = [x for u in units for x in u[:len(u) // 2]], [x for u in units for x in u[(len(u) + 1) // 2:]]
        return sum(first) / len(first), sum(second) / len(second)
    a, b = halves(rings.values())
    stirred = [halves([rng.sample(u, len(u)) for u in rings.values()]) for _ in range(ROUNDS)]
    out += ["", f"zodiac rings ({len(rings)}): first half {100 * a:.0f} % t, second half {100 * b:.0f} %; as large a drop in stirred rings {sum(x - y >= a - b for x, y in stirred) / ROUNDS:.3f}"]
    out += [f"  {page:6} line {line:3}  " + "".join("kt"[x] for x in u) for (page, line), u in rings.items()]
    lines_of, number, start = {}, 0, None
    for t in tokens():
        if t.locus == "P":
            if t.folio != start or (t.para_start and t.line_pos in ("first", "only")):
                number, start = number + 1, t.folio
            lines_of[t.folio, t.line] = number
    paragraphs = defaultdict(list)
    for (page, line), n in lines_of.items():
        paragraphs[n].append((page, line))
    place = {}
    for lines in paragraphs.values():
        if len(lines) >= PARAGRAPH_LINES:
            place |= {line: "last" if i == len(lines) - 1 else str(min(i + 1, SHOWN_LINES)) for i, line in enumerate(lines)}
    out += ["", f"by line of the paragraph (paragraphs of {PARAGRAPH_LINES} lines or more; {SHOWN_LINES} = this line and all later ones but the last)"]
    for language in "AB":
        counted = defaultdict(list)
        for r in rows:
            if r[0].locus == "P" and r[0].L == language and (r[0].folio, r[0].line) in place:
                counted[place[r[0].folio, r[0].line]].append(r)
        out.append(f"  Currier {language}: " + ", ".join(f"{k}: {t_share(v).strip()}" for k, v in sorted(counted.items())))
    return out


def exchanged(a, b, parts):
    """1 when b is a with the first part turned into the second, -1 the other way round, 0 for neither"""
    if parts is None:
        return int(a == b)
    first, second = parts
    plain = [re.sub(r"[$^]|\(.*?\)", "", p) for p in parts]
    for before, after, way in ((first, plain[1], 1), (second, plain[0], -1)):
        if len(re.findall(before, a)) == 1 and re.sub(before, after, a) == b:
            return way
    return 0


def said_twice():
    """a word followed by itself with one part exchanged (qotchy qokchy), against stirred lines, both directions; every place with t and k"""
    rng, lines = random.Random(SEED), defaultdict(list)
    for t in tokens():
        if t.locus == "P":
            lines[t.folio, t.line].append(t.word)
    out = ["", "a word said again right away with one part exchanged: found / in stirred lines; first form first, second form first (stirred)"]

    def ways(rows, parts):
        return Counter(way for row in rows for a, b in zip(row, row[1:]) if (way := exchanged(a, b, parts)))
    stirred = [[rng.sample(row, len(row)) for row in lines.values()] for _ in range(SAMPLES)]
    for name, parts in SAID_TWICE.items():
        real, chance = ways(lines.values(), parts), [ways(rows, parts) for rows in stirred]
        mean = {way: sum(c[way] for c in chance) / SAMPLES for way in (1, -1)}
        total = real.total()
        as_many = sum(c.total() >= total for c in chance) / SAMPLES
        out.append(f"  {name:20}{total:4} / {sum(mean.values()):5.1f} = {total / sum(mean.values()):.2f}  as many {as_many:.2f}   {real[1]} ({mean[1]:.1f}), {real[-1]} ({mean[-1]:.1f})")
    out.append("  places with k and t:")
    for (page, line), row in lines.items():
        for i, (a, b) in enumerate(zip(row, row[1:])):
            if exchanged(a, b, SAID_TWICE["k and t"]):
                out.append(f"    {page}.{line:<4}{' '.join(row[max(i - 2, 0):i])} [{a} {b}] {' '.join(row[i + 2:i + 5])}")
    return out


JOINING = "而以與及"
JOIN_LEAST = 60        # places a word needs to be compared


def family(word):
    """front mark, k/t, vowel length and strokes ignored"""
    return re.sub("^(qo|o|y|l|ol|qol)(?=[ktcs])", "", re.sub("e+", "e", re.sub("i+", "i", word)).replace("t", "k").replace("sh", "ch")).replace("edy", "ey")


def sides(lines, wanted, unit=lambda w: w):
    """do the same kinds of words stand on both sides of a word? likeness of the two sides (1 = the same mixture), its rank among all words as common, and how often the very same word stands on both"""
    before, after, twice, seen = defaultdict(Counter), defaultdict(Counter), Counter(), Counter()
    every = Counter(unit(w) for line in lines for w in line)
    size = every.total()
    for line in lines:
        for a, w, b in zip(line, line[1:], line[2:]):
            seen[w] += 1
            before[w][unit(a)] += 1
            after[w][unit(b)] += 1
            twice[w] += unit(a) == unit(b)

    def alike(w):
        x, y, n = before[w], after[w], seen[w]
        lean = [(x[u] / n - every[u] / size, y[u] / n - every[u] / size, every[u] / size) for u in x.keys() | y.keys()]
        top = sum(p * q / e for p, q, e in lean)
        return top / (sum(p * p / e for p, _, e in lean) * sum(q * q / e for _, q, e in lean)) ** .5
    table = {w: alike(w) for w, n in seen.items() if n >= JOIN_LEAST}
    chance = {w: sum(before[w][u] * after[w][u] for u in before[w]) / seen[w] for w in table}
    out = []
    for w in wanted:
        if w in table:
            near = [v for v in table if seen[w] / 2 <= seen[v] <= 2 * seen[w]]
            out.append(f"  {w:8}{seen[w]:7}{table[w]:+10.3f}{sum(table[v] <= table[w] for v in near) / len(near):9.0%} of {len(near):3}{twice[w]:8} / {chance[w]:.1f}")
    return out


def joining_lines():
    """ol, or beside 而 以 與 及: do they join like with like?"""
    head = f"  {'':8}{'places':>7}{'alike':>10}{'rank':>16}{'same on both sides / expected':>31}"
    lines = defaultdict(list)
    for t in tokens():
        if t.L == "B" and t.locus_type[0] == "P" and t.word.isalpha():
            lines[t.folio, t.line].append(t.word)
    out = ["", "both sides of a word, Currier B, word families", head] + sides(list(lines.values()), ("ol", "or", "al", "ar", "qol", "aiin", "daiin", "dal", "dar", "chedy", "shedy", "qokain"), family)
    out += ["", "same family on both sides, inside one section: ol, or against all other words"]
    section = {(t.folio, t.line): {"S": "stars", "B": "baths"}.get(t.I, "other B") for t in tokens()}
    for name in ("baths", "stars", "other B"):
        found = {True: [], False: []}
        for place, w in lines.items():
            if section[place] == name:
                for a, b, c in zip(w, w[1:], w[2:]):
                    found[b in ("ol", "or")].append(family(a) == family(c))
        out.append(f"  {name:10}" + ", ".join(f"{label} {sum(v) / len(v):.1%} ({sum(v)} of {len(v)})" for label, v in (("ol, or", found[True]), ("others", found[False]))))
    for book in SMALL_BOOKS[:2]:
        out += ["", f"both sides of a character, {book}, inside a phrase", head] + sides(HAN.findall(body(TEXTS[book])), JOINING + "之也者")
    return out


ENDING = re.compile(r"(.*?)(e*o?dy|e*o[lr]?|a?i*[nrlm]|a[lrm]|e*y|)")
# the last four are controls: certainly two endings
ENDING_PAIRS = (("edy", "eedy"), ("edy", "eody"), ("edy", "ody"), ("eedy", "eeody"), ("eody", "ody"), ("ain", "aiin"), ("ey", "eey"), ("edy", "ey"), ("eedy", "eey"), ("edy", "ain"), ("edy", "al"))
SECTION_NAMES = {"B": "baths", "S": "stars", "P": "pharma", "A": "sky", "C": "cosmos", "Z": "zodiac", "T": "text"}
DY_ENDINGS = ("dy", "edy", "eedy", "ody", "eody", "eeody")
CONTROL_SAMPLES = 20
O_BEFORE = ("l", "lk", "lch", "lsh", "k", "t", "ch", "sh", "a", "r", "e")
LAST_SIGNS = ("l", "r", "iin", "in", "ir", "iir", "m", "s", "d", "y", "dy", "o")
LEAST_IN_PLAY = 60
FRONT_BEFORE = ("l", "lk", "lch", "k", "t", "r", "p", "ch", "sh", "d", "a", "e")
ENDING_KINDS = {"-dy": "dy$", "other -y": "y$", "-n": "n$", "-r": "r$", "-l": "l$", "-o": "o$"}
ENDINGS_OUT = Path(__file__).with_name("gallows_frames_endings.out")  # written by --endings


def ending_of(word):
    return ENDING.fullmatch(word)[2]


def section_of(t):
    return f"herbal {t.L}" if t.I == "H" else SECTION_NAMES.get(t.I, t.I)


def text_lines():
    lines = defaultdict(list)
    for t in tokens():
        if t.locus_type[0] == "P" and t.word.isalpha():
            lines[t.folio, t.line, section_of(t)].append(t.word)
    return lines


NEAR = {"ending before": lambda w, k: ending_of(w[k - 1]) if k else "line start", "start after": PLACES["start after"], "place in line": PLACES["place in line"]}


def choice_rows(a, b, split, lines):
    """the words that differ only in a or b, on pages where the same rest of the word has both"""
    rows = [((page, rest), form == a, {n: place(w, k) for n, place in NEAR.items()})
            for (page, _, _), w in lines.items() for k, word in enumerate(w) for rest, form in [split(word, a, b)] if form in (a, b)]
    seen = defaultdict(set)
    for group, mark, _ in rows:
        seen[group].add(mark)
    return rows, [r for r in rows if len(seen[r[0]]) == 2]


def small_controls(lines):
    """would so few words show two different endings at all? the controls cut down to the words in play of -edy / -eody: in how many samples is the chance below .05"""
    rng = random.Random(SEED)
    size = len(choice_rows("edy", "eody", split_ending, lines)[1])
    out = ["", f"controls cut down to {size} words in play: samples of {CONTROL_SAMPLES} with chance below .05, middle ratio"]
    for a, b in ENDING_PAIRS[-4:]:
        in_play = choice_rows(a, b, split_ending, lines)[1]
        groups = defaultdict(list)
        for row in in_play:
            groups[row[0]].append(row)
        cells = []
        for name in NEAR:
            results = []
            for _ in range(CONTROL_SAMPLES):
                order, taken = rng.sample(list(groups), len(groups)), []
                while order and len(taken) < size:
                    taken += groups[order.pop()]
                results.append(choice_spread(taken, name, rng))
            cells.append(f"{name} {sum(c < .05 for _, c in results)}, {sorted(x for x, _ in results)[CONTROL_SAMPLES // 2]:.2f}")
        out.append(f"  {a} / {b}: " + "; ".join(cells))
    return out


def o_by_ending_before(lines):
    """share with o by the ending of the word before"""
    endings = ("line start", "edy", "eedy", "ey", "eey", "y", "dy", "ain", "aiin", "al", "ar", "ol", "or")
    out = ["", "share with o by the ending of the word before (words)", " " * 14 + "".join(f"{e:>12}" for e in endings)]
    for sign in ("l", "lk", "lch", "k", "t", "r"):
        rows = choice_rows("o", "", lambda w, a, b, sign=sign: split_o(w, a, sign + ("(?![kct]|sh)" if sign == "l" else "")), lines)[0]
        found = defaultdict(list)
        for _, mark, near in rows:
            found[near["ending before"]].append(mark)
        out.append(f"  before {sign:5}" + "".join(f"{f'{sum(v) / len(v):.0%} ({len(v)})' if (v := found[e]) else '-':>12}" for e in endings))
    return out


def front_by_ending_before(lines):
    """qo-, o- or neither in front of the same sign, by the kind of ending before: does o drop out after -y, or does qo- take its place?"""
    out = ["", "front mark by the ending of the word before: qo- / o- / neither (words)", " " * 14 + "".join(f"{name:>26}" for name in ENDING_KINDS)]
    for sign in FRONT_BEFORE:
        shape = re.compile(f"(qo|o|){sign}" + ("(?![kct]|sh)" if sign == "l" else ""))
        found = defaultdict(Counter)
        for words in lines.values():
            for before, word in zip(words, words[1:]):
                kind = next((name for name, last in ENDING_KINDS.items() if re.search(last, before)), None)
                if kind and (hit := shape.match(word)):
                    found[kind][hit[1]] += 1
        out.append(f"  before {sign:5}" + "".join(
            f"{' / '.join(f'{found[kind][front] / max(1, found[kind].total()):.0%}' for front in ('qo', 'o', '')) + f' ({found[kind].total()})':>26}" for kind in ENDING_KINDS))
    return out


def o_by_section_and_ending(lines):
    """is o before l rarer in the stars only because other endings stand before it?"""
    out = ["", "share with o after -n, -r / after -y, by section (words)", " " * 14 + "".join(f"{n:>24}" for n in ("stars", "baths", "herbal B", "herbal A", "pharma"))]
    for sign in ("l", "lk", "lch", "k", "t", "r"):
        cells = []
        for section in ("stars", "baths", "herbal B", "herbal A", "pharma"):
            own = {key: w for key, w in lines.items() if key[2] == section}
            rows = choice_rows("o", "", lambda w, a, b, sign=sign: split_o(w, a, sign + ("(?![kct]|sh)" if sign == "l" else "")), own)[0]
            halves = [[mark for _, mark, near in rows if near["ending before"] != "line start" and near["ending before"][-1:] in last] for last in (("n", "r"), ("y",))]
            cells.append(" / ".join(f"{sum(v) / len(v):.0%} ({len(v)})" if v else "-" for v in halves))
        out.append(f"  before {sign:5}" + "".join(f"{c:>24}" for c in cells))
    return out


def choice_table(title, pairs, split, lines):
    """for every pair (a, b): words that differ only in a or b, the choice dealt again inside the same page and the same rest of the word"""
    rng = random.Random(SEED)
    out = ["", title, f"  {'':16}{'words':>14}{'in play':>9}" + "".join(f"{n:>18}" for n in NEAR)]
    for a, b in pairs:
        rows, in_play = choice_rows(a, b, split, lines)
        counts = f"{sum(r[1] for r in rows)} + {sum(not r[1] for r in rows)}"
        cells = [choice_spread(in_play, n, rng) for n in NEAR] if len(in_play) >= MIN_FRAME else []
        out.append(f"  {(a or 'bare') + ' / ' + (b or 'bare'):16}{counts:>14}{len(in_play):9}" + "".join(f"{f'{ratio:.2f} ({chance:.3f})':>18}" for ratio, chance in cells))
    return out


def by_section(title, counted, lines):
    """counted: section words → {label: text}"""
    sections = defaultdict(list)
    for (_, _, section), w in lines.items():
        sections[section] += w
    names = sorted(sections, key=lambda n: -len(sections[n]))
    cells = {n: counted(sections[n]) for n in names}
    return ["", title, " " * 14 + "".join(f"{n:>13}" for n in names)] + [f"  {label:12}" + "".join(f"{cells[n][label]:>13}" for n in names) for label in cells[names[0]]]


def ending_rates(words):
    found = Counter(map(ending_of, words))
    rate = {e: 1000 * found[e] / len(words) for e in DY_ENDINGS}
    sums = {"e: edy+eody": rate["edy"] + rate["eody"], "ee: +o": rate["eedy"] + rate["eeody"], "none: dy+ody": rate["dy"] + rate["ody"], "all": sum(rate.values())}
    return {k: f"{v:.0f}" for k, v in (rate | sums).items()}


def o_shares(words):
    found = {}
    for sign in O_BEFORE:
        rest = sign + ("(?![kct]|sh)" if sign == "l" else "")
        with_o, bare = (sum(bool(re.match(f"{o}{rest}", w)) for w in words) for o in ("o", ""))
        found["o before " + sign] = f"{with_o / (with_o + bare):.0%} ({with_o + bare})" if with_o + bare else "-"
    return found


def split_ending(word, a, b):
    m = ENDING.fullmatch(word)
    return m[1], m[2]


def split_o(word, a, b):
    rest = word[1:] if word[0] == "o" else word
    return rest, ("o" if word[0] == "o" else "") if re.match(b, rest) else None


def split_last(word, a, b):
    return word[:-1], word[-1]


def last_l_or_r(lines):
    """-l or -r: does the next word choose in longer words too (qokal, qokar), as it does in al, ar, ol, or? also without joints that are written as one word elsewhere (or aiin, oraiin)"""
    small, known = ("al", "ar", "ol", "or"), {w for words in lines.values() for w in words}
    kinds = {"small words": lambda w: w in small, "longer words": lambda w: w not in small and len(w) > 2 and w[-2] in "ao"}
    out, shares = [], {}
    for part, wanted in {"A": lambda s: s in ("herbal A", "pharma"), "B": lambda s: s in ("herbal B", "baths", "stars")}.items():
        for kind, chosen in kinds.items():
            for joints, kept in {"all joints": lambda w, k: True, "never joined": lambda w, k: k + 1 == len(w) or w[k] + w[k + 1] not in known}.items():
                own = {key: [x if x[-1] not in "lr" or (chosen(x) and kept(w, k)) else x + "|" for k, x in enumerate(w)] for key, w in lines.items() if wanted(key[2])}
                title = f"{part} {kind}, {joints}"
                table = choice_table("", [("l", "r")], split_last, own)
                out.append(f"  {title:32}" + table[3][18:])
                found = shares[title] = defaultdict(list)
                for _, mark, near in choice_rows("l", "r", split_last, own)[0]:
                    found[near["start after"]].append(mark)
    starts = ("a", "o", "q", "d", "ch", "sh", "s", "k", "t", "l", "y", "line end")
    head = ["", "-l or -r on the same stem and page: spread over the neighbours against the choice dealt again, chance", f"  {'':32}{'l + r':>14}{'in play':>9}" + "".join(f"{n:>18}" for n in NEAR)]
    return head + out + ["", "share of -l by the start of the next word (words)", " " * 34 + "".join(f"{x:>11}" for x in starts)] + [
        f"  {title:32}" + "".join(f"{f'{sum(v) / len(v):.0%} ({len(v)})' if (v := found[x]) else '-':>11}" for x in starts) for title, found in shares.items()]


def l_or_r_by_next_sign(lines):
    """Korean speaks its one liquid as r before a vowel, l before a consonant and in a pause: does -l / -r after a or o follow that inside the word as well as over the space?"""
    out = ["", "l or r after a or o: share of l by the sign that follows (cases); a rule of sound must hold inside the word too",
           " " * 28 + "".join(f"{x:>12}" for x in NEXT_SIGNS)]
    parts = {"A": ("herbal A", "pharma"), "B": ("herbal B", "baths", "stars")}
    for part, sections in parts.items():
        found = {"inside the word": defaultdict(list), "over the space": defaultdict(list)}
        for (_, _, section), words in lines.items():
            if section not in sections:
                continue
            for k, word in enumerate(words):
                units = UNIT.findall(word)
                following = UNIT.match(words[k + 1])[0] if k + 1 < len(words) else "line end"
                for i in range(1, len(units)):
                    if units[i] in ("l", "r") and units[i - 1] in ("a", "o"):
                        place, sign = ("inside the word", units[i + 1]) if i + 1 < len(units) else ("over the space", following)
                        found[place][sign].append(units[i] == "l")
        for place, shares in found.items():
            out.append(f"  {part + ' ' + place:26}" + "".join(f"{f'{sum(v) / len(v):.0%} ({len(v)})' if (v := shares[x]) else '-':>12}" for x in NEXT_SIGNS))
    return out


def split_last_unit(word, a, b):
    m = re.fullmatch(r"(.+?)(dy|i+n|i+r|.)", word)
    return (m[1], m[2]) if m else (word, None)


def every_last_sign(lines):
    """which last signs are forms of one ending, chosen by the next word? every pair on the same stem and page; joints also written as one word left out"""
    known = {w for words in lines.values() for w in words}
    out = []
    for part, wanted in {"A": lambda s: s in ("herbal A", "pharma"), "B": lambda s: s in ("herbal B", "baths", "stars")}.items():
        own = {key: [w[k] + ("|" if k + 1 < len(w) and w[k] + w[k + 1] in known else "") for k in range(len(w))] for key, w in lines.items() if wanted(key[2])}
        out += ["", f"{part}: two last signs on the same stem and page, joints never written as one word: spread over the neighbours (chance), and share of the first before vowel signs a o y / other signs / at the line end",
                f"  {'':12}{'in play':>9}" + "".join(f"{n:>18}" for n in NEAR) + f"{'vowel':>9}{'other':>7}{'end':>6}"]
        rng = random.Random(SEED)
        for a, b in combinations(LAST_SIGNS, 2):
            in_play = choice_rows(a, b, split_last_unit, own)[1]
            if len(in_play) < LEAST_IN_PLAY:
                continue
            sides_of = defaultdict(list)
            for _, mark, near in in_play:
                sides_of["end" if near["start after"] == "line end" else "vowel" if near["start after"] in ("a", "o", "y") else "other"].append(mark)
            cells = [choice_spread(in_play, n, rng) for n in NEAR]
            out.append(f"  {a + ' / ' + b:12}{len(in_play):9}" + "".join(f"{f'{ratio:.2f} ({chance:.3f})':>18}" for ratio, chance in cells)
                       + "".join(f"{f'{sum(v) / len(v):.0%}' if (v := sides_of[x]) else '-':>{w}}" for x, w in (("vowel", 9), ("other", 7), ("end", 6))))
    return out


def endings_and_o():
    lines = text_lines()
    out = by_section("endings with d, per 1,000 words", ending_rates, lines)
    out += choice_table("two endings on the same stem and page: spread over the neighbours against the choice dealt again (1.0 = free choice, one ending in two spellings), chance", ENDING_PAIRS, split_ending, lines)
    out += small_controls(lines)
    out += by_section("share written with o at the word start, of o and bare together (words)", o_shares, lines)
    for sign in O_BEFORE:
        table = choice_table("the same for o or no o at the word start", [("o", "")], lambda w, a, b, sign=sign: split_o(w, a, sign + ("(?![kct]|sh)" if sign == "l" else "")), lines)
        out += (table[:3] if sign == O_BEFORE[0] else []) + [f"  o before {sign:7}" + table[3][18:]]
    return out + o_by_ending_before(lines) + front_by_ending_before(lines) + o_by_section_and_ending(lines) + last_l_or_r(lines) + l_or_r_by_next_sign(lines) + every_last_sign(lines)


def main():
    if "--t-or-k" in sys.argv:
        text = "\n".join(t_or_k() + said_twice())
        T_OR_K_OUT.write_text(text + "\n", encoding="utf8")
        print(text)
        return
    if "--endings" in sys.argv:
        text = "\n".join(endings_and_o())
        ENDINGS_OUT.write_text(text + "\n", encoding="utf8")
        print(text)
        return
    if "--words" in sys.argv:
        text = "\n".join(whole_words() + small_words() + q_before_small_word() + small_characters() + paragraph_places() + joining_lines())
        WORDS_OUT.write_text(text + "\n", encoding="utf8")
        print(text)
        return
    for pair in (RING_PAIR, CONTROL):
        for first_lines_only in (True, False):
            report(pair, first_lines_only)
        across_space(pair)
    for pair, position in JOIN_PAIRS:
        report(pair, position=position)


if __name__ == "__main__":
    sys.exit(main())
