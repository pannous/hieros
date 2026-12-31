#!/usr/bin/env python3
"""-ain and -aiin (user 2026-12-30: "ian yan yuan or tone markers"): which first parts take which, which signs count the strokes,
and what Chinese rimes in -n do after the same kind of initial. Then every sign choice: does the whole page lean, as in no real text with
fixed spelling; does it in cookery books with free spelling; where does the habit change; what is left of the words without it.
usage: PYTHONPATH=. python3 page_habit.py   (writes page_habit.out)"""
import math
import random
import re
import statistics
import sys
from collections import Counter, defaultdict
from itertools import combinations, permutations
from pathlib import Path

from bath_homophones import TEXTS
from chinese_varieties import tones
from freq_candidates import VARIETIES, VARIETY_NAMES, setup
from genre_patterns import HAN, body, genre_text
from homonyms import glyphs
from recipe_repetition import RECIPES, recipe_book
from ring_syllables import LATIN_WORDS
from sound_similarity import plain_ipa
from tone_endings import OLD_VARIETIES
from voynich_corpus import tokens

STROKES = re.compile(r"(.*?)a(i+)([nr])")
MINIMUM = 15       # words with this first part before it is listed
ROUNDS = 300
SEED = 1
INITIALS = {"k": "k kh g", "t": "t th d", "ts/s": "ts tsh dz s z", "l": "l", "none": "", "p": "p ph b", "h": "h", "m/n": "m n ŋ"}
RIMES = {"ian": "i[aeɛæə]+[nŋ]", "yuan": "(y|iu|iw|ju)[aeɛæəoɔ]+[nŋ]", "uan": "[uw][aeɛæəoɔɑ]+[nŋ]", "an": "[aɑæɐʌ]+[nŋ]", "in": "[iy]+[nŋ]"}
TALL = ("k", "t")   # sign before a: pages are compared between these words and all others
PAGE_LEAST = 6     # -n words of either kind a page needs
LEVEL_TONES = {"N": "12", "W": "12", "T": "1", "C": "14", "K": "12", "n": "15"}  # 平: each table numbers the tones its own way
# sign choices: name → (pattern with the choice as its only group, the two spellings)
CHOICES = {"ain / aiin": (r".*a(i|ii)n", "i", "ii"), "air / aiir": (r".*a(i|ii)r", "i", "ii"), "in / ir (aiin/aiir, ain/air)": (r".*ai+([nr])", "n", "r"),
           "e / ee before y, dy": (r"[^e]*(?:e+[^e]+)*?(e|ee)d?y", "e", "ee"), "ee / eee before y": (r".*?[^e](ee|eee)y", "ee", "eee"),
           "ey / edy": (r".*e(d?)y", "", "d"), "l / r at the end": (r".*[ao]([lr])", "l", "r"), "al, ar / ol, or": (r".*([ao])[lr]", "a", "o"),
           "r / s at the end": (r".*([rs])", "r", "s"), "k / t": (r"[^kt]*([kt])[^kt]*", "k", "t"), "ch / sh": (r"(?:.*[^cs])?([cs])h.*", "c", "s"),
           "qo / o in front": (r"(q?)o[ktpf].*", "q", ""), "d / nothing before aiin": (r"(d?)ai+n", "d", ""), "ed / e.o (chedy/cheody)": (r".*e(o?)dy", "", "o")}
LATIN_CHOICES = {"-s/-m": (r".*([sm])", "s", "m"), "-a-/-u- m": (r".*([au])m", "a", "u"), "-t/-nt": (r".*[aeiu](n?)t", "", "n"),
                 "p/t first": (r"([pt]).*", "p", "t"), "-i/-o": (r".*([io])", "i", "o")}
SYLLABLE_CHOICES = {"k/t": (r"([kt]).*", "k", "t"), "-n/-ŋ": (r".*([nŋ])", "n", "ŋ"), "ian/uan": (r".*([iu])an", "i", "u"),
                    "l/s first": (r"([ls]).*", "l", "s"), "i/a": (r"[^aeiou]*([ia])", "i", "a")}
CONTROL_PAGE = 300 # words
GERMAN_CHOICES = {"i/y": (r"[^iy]*([iy])[^iy]*", "i", "y"), "u/v first": (r"([uv])[^aeiou].*", "u", "v"), "-n/-nn": (r".*[^n](n|nn)", "n", "nn"), "-s/-z": (r".*[^sz]([sz])", "s", "z"),
                  "k/ck": (r".*[^c](c?)k.*", "", "c"), "ai/ei": (r".*([ae])i.*", "a", "e"), "b/p first": (r"([bp]).*", "b", "p"), "f/ff": (r"[^f]+(f|ff)[^f]*", "f", "ff"),
                  "t/tt": (r"[^t]+(t|tt)[^t]*", "t", "tt"), "z/cz": (r"(c?)z.*", "", "c"), "ae/e end": (r".*[^e](e?)", "", "e")}
GERMAN_LEAST = 14_000  # words of a cookery manuscript worth cutting into pages
# what is joined, one step after the other, when the choices a page makes are taken out of the words
JOINED = [("as written", None, None), ("ain = aiin", r"i+", "i"), ("e = ee = eee", r"e+", "e"), ("qo- = o-", r"^qo", "o"), ("k = t, p = f", r"[tk]|[pf]", lambda m: "K" if m[0] in "tk" else "P"),
          ("ch = sh", r"[cs]h", "C"), ("l = r", r"[lr]", "L"), ("al = ol", r"[ao](?=L)", "a"), ("ey = edy = eody", r"eo?d?y", "ey")]
SPLITS = 40        # random halves of the words for one correlation
FRAME_LEAST = 5    # a word frame counts when both spellings occur and it has this many places
OUT = Path(__file__).with_suffix(".out")


def share(counts):
    """how many of the words have one stroke rather than more"""
    return counts[1] / counts.total() if counts else 0


def found():
    """[(first part, strokes, last sign, token)] of every word ending a + strokes + n or r"""
    return [(m[1], len(m[2]), m[3], t) for t in tokens() if (m := STROKES.fullmatch(t.word))]


def information(pairs):
    joint, xs, ys = Counter(pairs), Counter(x for x, _ in pairs), Counter(y for _, y in pairs)
    total = len(pairs)
    return sum(n / total * math.log2(n * total / (xs[x] * ys[y])) for (x, y), n in joint.items())


def above_chance(pairs, rng):
    """bits the first member tells about the second, less what shuffling gives"""
    xs, ys = [x for x, _ in pairs], [y for _, y in pairs]
    chance = 0
    for _ in range(ROUNDS):
        rng.shuffle(ys)
        chance += information(list(zip(xs, ys))) / ROUNDS
    return information(pairs) - chance


def initial_rime(reading):
    sound = plain_ipa(reading).replace("ʔ", "")
    m = re.match("(tsh|ts|dz|kh|th|ph|[^aeiouyɑæɐʌəɛɔwj]*)(.*)", sound)
    initial = next((name for name, members in INITIALS.items() if m[1] in members.split() or not m[1] and name == "none"), None)
    rime = next((name for name, shape in RIMES.items() if re.fullmatch(shape, m[2].replace("j", "i"))), None)
    return initial, rime


def correlation(pages):
    """how far the two kinds of words of a page lean the same way: [(share in tall-sign words, share in other words)]"""
    return statistics.correlation(*zip(*pages)) if len(pages) > 2 else float("nan")


def page_shares(nasal):
    """page → share of one stroke in k/t words and in all others, their numbers"""
    pages = defaultdict(lambda: ([], []))
    for first, strokes, t in nasal:
        pages[t.folio][first[-1:] not in TALL].append(strokes == 1)
    return {p: (statistics.mean(a), statistics.mean(b), len(a), len(b)) for p, (a, b) in pages.items() if min(len(a), len(b)) >= PAGE_LEAST}


def chinese_pages(text, label, sizes):
    """the same shares for a Chinese text cut into pages of the Voynich sizes; label: character → (stop initial or not, marked or not) or None"""
    marks = [m for c in text if (m := label(c))]
    pages, at = [], 0
    while at < len(marks):
        size = sizes[len(pages) % len(sizes)]
        kinds = [[mark for stop, mark in marks[at:at + size] if stop == wanted] for wanted in (True, False)]
        at += size
        if min(map(len, kinds)) >= PAGE_LEAST:
            pages.append(tuple(map(statistics.mean, kinds)))
    return pages


def page_lines(nasal, sounds):
    shares = page_shares(nasal)
    quire = {t.folio: t.I for _, _, t in nasal}
    hand = {t.folio: t.L for _, _, t in nasal}
    lines = ["", "does a page lean as a whole? correlation of the one-stroke share in k/t words with that in all other words"]
    for name, pages in {"Currier B": [p for p in shares if hand[p] == "B"], "baths": [p for p in shares if quire[p] == "B"],
                        "stars": [p for p in shares if quire[p] == "S" and hand[p] == "B"]}.items():
        lines.append(f"  Voynich {name:12}{correlation([shares[p][:2] for p in pages]):+.2f} ({len(pages)} pages)")
    sizes = [a + b for a, b in ((v[2], v[3]) for v in shares.values())]
    texts = {name: "".join(HAN.findall(body(TEXTS[name]))) for name in TEXTS}
    lines.append("  Chinese pages of the same sizes, words with initial k/t against the others: spread over the texts (lowest, middle, highest)")
    for v in OLD_VARIETIES:
        toned = tones(VARIETIES[v])
        parts = {c: initial_rime(sounds[c][v][0]) for c in sounds if v in sounds[c]}
        nasals = {c: (i in TALL, r) for c, (i, r) in parts.items() if r and i}
        labels = {"ian or uan": {c: (k, r == "uan") for c, (k, r) in nasals.items() if r in ("ian", "uan")},
                  "a wide vowel or i": {c: (k, r == "in") for c, (k, r) in nasals.items()},
                  "level or other tone": {c: (k, toned[c][:1] in LEVEL_TONES[v]) for c, (k, _) in nasals.items() if toned.get(c)}}
        for name, label in labels.items():
            values = []
            for text in texts.values():
                pages = chinese_pages(text, label.get, sizes)
                if len(pages) > 20 and all(len(set(side)) > 1 for side in zip(*pages)):
                    values.append(correlation(pages))
            if values:
                values.sort()
                lines.append(f"    {VARIETY_NAMES[v]:20}{name:22}{values[0]:+.2f} {values[len(values) // 2]:+.2f} {values[-1]:+.2f}")
    lines += ["", f"  {'page':7}{'k/t words':>12}{'others':>9}"]
    lines += [f"  {p:7}{a:8.0%} ({m:3}){b:6.0%} ({n})" for p, (a, b, m, n) in shares.items() if hand[p] == "B"]
    return lines


def choice_pages(words, pattern, first, second, rng=None):
    """page → [(word frame, 1 for the first spelling less that frame's own share)]; words: [(word, page)]; rng: pages dealt again"""
    places = [(w[:m.start(1)] + "_" + w[m.end(1):], m[1] == first, page) for w, page in words
              if (m := re.fullmatch(pattern, w)) and m[1] in (first, second)]
    if rng:
        dealt = [page for *_, page in places]
        rng.shuffle(dealt)
        places = [(frame, mark, page) for (frame, mark, _), page in zip(places, dealt)]
    seen = defaultdict(list)
    for frame, mark, _ in places:
        seen[frame].append(mark)
    own = {frame: statistics.mean(marks) for frame, marks in seen.items() if len(marks) >= FRAME_LEAST and len(set(marks)) == 2}
    pages = defaultdict(list)
    for frame, mark, page in places:
        if frame in own:
            pages[page].append((frame, mark - own[frame]))
    return pages, own


def page_lean(pages, frames, rng):
    """mean correlation over random halves of the word frames: does one half of a page's words lean as the other half does?"""
    found = []
    frames = sorted(frames)
    for _ in range(SPLITS):
        half = set(rng.sample(frames, len(frames) // 2))
        sides = [[[v for f, v in row if (f in half) == side] for side in (True, False)] for row in pages.values()]
        means = [tuple(map(statistics.mean, pair)) for pair in sides if min(map(len, pair)) >= PAGE_LEAST]
        if len(means) > 8 and all(len(set(side)) > 1 for side in zip(*means)):  # a half that never varies has no correlation; cells with too few splits show -
            found.append((correlation(means), len(means)))
    return (statistics.mean(c for c, _ in found), round(statistics.mean(n for _, n in found))) if len(found) > SPLITS // 2 else None


def lean_cell(words, choice, rng, shuffled=False):
    lean = page_lean(*choice_pages(words, *choice, rng if shuffled else None), rng)
    return f"{lean[0]:+.2f} ({lean[1]:2})" if lean else "-"


def choice_lines(rng, sounds):
    groups = {"Currier B": lambda t: t.L == "B", "baths": lambda t: t.I == "B", "stars": lambda t: t.I == "S" and t.L == "B", "Currier A": lambda t: t.L == "A"}
    words = {name: [(t.word, t.folio) for t in tokens() if wanted(t)] for name, wanted in groups.items()}
    lines = ["", "which sign choices does a whole page make? correlation between two random halves of the words of a page, each word against its own habit (pages)",
             f"  {'choice':34}" + "".join(f"{g:>14}" for g in groups) + f"{'B, dealt again':>16}"]
    for name, choice in CHOICES.items():
        lines.append(f"  {name:34}" + "".join(f"{lean_cell(w, choice, rng):>14}" for w in words.values()) + f"{lean_cell(words['Currier B'], choice, rng, True):>16}")
    lines += ["", "the same choices against each other: correlation of the page means"]
    for group in ("baths", "stars"):
        means = {name: {p: statistics.mean(v for _, v in row) for p, row in choice_pages(words[group], *choice)[0].items() if len(row) >= 2 * PAGE_LEAST}
                 for name, choice in CHOICES.items()}
        means = {name: m for name, m in means.items() if len(m) > 12}
        lines += [f"  {group}", f"  {'':34}" + "".join(f"{n.split(' (')[0].split(' at')[0].split(' bef')[0].split(' in f')[0]:>13}" for n in means)]
        for one, m in means.items():
            shared = [[p for p in m if p in other] for other in means.values()]
            lines.append(f"  {one:34}" + "".join(f"{correlation([(m[p], other[p]) for p in pages]):+13.2f}" for pages, other in zip(shared, means.values())))
    lines += ["", "real texts cut into pages of 300 words, their own choices of the same kind"]
    latin = [w.lower() for w in LATIN_WORDS]
    controls = {"Latin": (latin, LATIN_CHOICES)}
    for text in TEXTS:
        characters = "".join(HAN.findall(body(TEXTS[text])))[:CONTROL_PAGE * 60]
        controls[f"{text} in Min 1604"] = ([plain_ipa(sounds[c]["N"][0]) for c in characters if "N" in sounds.get(c, {})], SYLLABLE_CHOICES)
    for text, (written, choices) in controls.items():
        paged = [(w, i // CONTROL_PAGE) for i, w in enumerate(written[:CONTROL_PAGE * 60])]
        lines.append(f"  {text:24}" + "  ".join(f"{name} {lean_cell(paged, choice, rng)}" for name, choice in choices.items()))
    return lines


def german_lines(rng):
    lines = ["", "cookery manuscripts of the 14th to 17th century with free spelling, pages of 300 words",
             f"  {'manuscript':26}" + "".join(f"{name:>13}" for name in GERMAN_CHOICES)]
    for path in sorted(RECIPES.glob("*.xml")):
        date, written = recipe_book(path)
        if len(written) >= GERMAN_LEAST:
            paged = [(w, i // CONTROL_PAGE) for i, w in enumerate(written[:CONTROL_PAGE * 80])]
            lines.append(f"  {path.stem:5}{date[:20]:21}" + "".join(f"{lean_cell(paged, choice, rng):>13}" for choice in GERMAN_CHOICES.values()))
    return lines


def places_in_order(wanted):
    """[(token, number of its paragraph, number of its line)] in the order of the book, running text only"""
    out, paragraph, line, last = [], 0, 0, None
    for t in tokens():
        if t.locus_type[0] != "P" or not wanted(t):
            continue
        if (t.folio, t.line) != last:
            line += 1
            paragraph += t.para_start or last is None or last[0] != t.folio
            last = (t.folio, t.line)
        out.append((t, paragraph, line))
    return out


def relation(a, b, order, sheet):
    """how two lines lie to each other; a, b: (page, paragraph, line)"""
    if a[0] == b[0]:
        gap = b[2] - a[2]
        far = "same line" if not gap else "next line" if gap == 1 else "2-3 lines" if gap <= 3 else "4-8 lines" if gap <= 8 else "9+ lines"
        return far if not gap else f"{far}, {'same' if a[1] == b[1] else 'other'} paragraph"
    leaf_a, leaf_b = (re.match(r"f(\d+)", page)[1] for page in (a[0], b[0]))
    if leaf_a == leaf_b:
        return "front and back of a leaf"
    if order[b[0]] - order[a[0]] == 1:
        return "facing pages"
    return "two leaves of a sheet" if sheet and int(leaf_a) + int(leaf_b) == sheet else "other pages"


def habit_lines():
    """how alike are two words in their choices, both measured against their own habit, by the distance between them"""
    lines = ["", "where does the habit change? likeness of the choices of two different words (percent of a full match) by their distance"]
    table = {}
    for group, wanted, sheet in (("baths", lambda t: t.I == "B", 159), ("stars", lambda t: t.I == "S" and t.L == "B", 219)):
        placed = places_in_order(wanted)
        order = {page: i for i, page in enumerate(dict.fromkeys(t.folio for t, *_ in placed))}
        sums, weights = defaultdict(list), Counter()
        for pattern, first, second in CHOICES.values():
            rows, own, spread = [], defaultdict(list), []
            for t, paragraph, line in placed:
                if (m := re.fullmatch(pattern, t.word)) and m[1] in (first, second):
                    frame = t.word[:m.start(1)] + "_" + t.word[m.end(1):]
                    own[frame].append(m[1] == first)
                    rows.append((frame, m[1] == first, (t.folio, paragraph, line)))
            mean = {f: statistics.mean(v) for f, v in own.items() if len(v) >= FRAME_LEAST and len(set(v)) == 2}
            rows = [(f, mark - mean[f], at) for f, mark, at in rows if f in mean]
            if len(rows) < 200:
                continue
            spread = statistics.mean(v * v for _, v, _ in rows)
            found = defaultdict(list)
            for (f, v, a), (h, w, b) in combinations(rows, 2):
                if f != h:
                    found[relation(a, b, order, sheet)].append(v * w)
            for name, products in found.items():
                sums[name].append(100 * statistics.mean(products) / spread)
                weights[name] += len(products)
        table[group] = {name: (statistics.mean(v), weights[name]) for name, v in sums.items()}
    for name in ("same line", *(f"{far}, {side} paragraph" for far in ("next line", "2-3 lines", "4-8 lines", "9+ lines") for side in ("same", "other")),
                 "front and back of a leaf", "facing pages", "two leaves of a sheet", "other pages"):
        lines.append(f"  {name:30}" + "".join(f"{g}: {t[name][0]:+5.1f} ({t[name][1]:7} pairs)   " for g, t in table.items() if name in t))
    return lines


def pairings(leaves):
    """every way to join the leaves two by two"""
    if not leaves:
        yield []
        return
    for other in leaves[1:]:
        yield from ([(leaves[0], other), *rest] for rest in pairings([leaf for leaf in leaves[1:] if leaf != other]))


def sheet_lines():
    """do the two leaves of a sheet lean alike more than leaves joined two by two in any other way?"""
    lines = ["", "two leaves of one sheet: mean product of their leans over all choices (each choice scaled to spread 1), against every other pairing"]
    for group, wanted, sheet in (("baths", lambda t: t.I == "B", 159), ("stars", lambda t: t.I == "S" and t.L == "B", 219)):
        words = [(t.word, int(re.match(r"f(\d+)", t.folio)[1])) for t in tokens() if wanted(t) and t.locus_type[0] == "P"]
        leaves = sorted({leaf for _, leaf in words if sheet - leaf in {other for _, other in words}})
        likeness = Counter()
        for choice in CHOICES.values():
            rows = choice_pages(words, *choice)[0]
            if any(len(rows.get(leaf, [])) < 2 * PAGE_LEAST for leaf in leaves):
                continue
            lean = {leaf: statistics.mean(v for _, v in rows[leaf]) for leaf in leaves}
            middle, spread = statistics.mean(lean.values()), statistics.pstdev(lean.values())
            for a, b in combinations(leaves, 2):
                likeness[a, b] += (lean[a] - middle) * (lean[b] - middle) / spread ** 2
            likeness["choices"] += 1
        def score(pairs):
            return sum(likeness[pair] for pair in pairs) / len(pairs) / likeness["choices"]
        real = [(a, sheet - a) for a in leaves if a < sheet - a]
        every = [score(pairs) for pairs in pairings(leaves)]
        lines.append(f"  {group}: {score(real):+.2f}, all pairings {statistics.mean(every):+.2f}, as high or higher {sum(v >= score(real) - 1e-9 for v in every) / len(every):.3f} of {len(every)}"
                     f"   ({likeness['choices']} choices; " + ", ".join(f"{a}/{b} {score([(a, b)]):+.2f}" for a, b in real) + ")")
    return lines


PROPOSED = {"baths": {"Pelling": (76, 77, 79, 75, 78), "Davis & Layfield": (77, 78, 75, 76, 79), "bound book": (75, 76, 77, 78, 79)},   # first leaf of each sheet, from outside in
            "stars": {"Davis & Layfield": (105, 104, 106, 107, 108, 103), "bound book": (103, 104, 105, 106, 107, 108)}}


def order_lines(rng):
    """in what order were the sheets written? the chain of sheets in which neighbours lean most alike, and what the words themselves say"""
    lines = ["", "order of the sheets: length of the way from sheet to sheet through their leans (every choice scaled to spread 1), all orders; stirred = each choice dealt over the sheets by itself"]
    for group, wanted, total in (("baths", lambda t: t.I == "B", 159), ("stars", lambda t: t.I == "S" and t.L == "B", 219)):
        words = [(t.word, min(leaf := int(re.match(r"f(\d+)", t.folio)[1]), total - leaf)) for t in tokens() if wanted(t) and t.locus_type[0] == "P"]
        sheets = sorted({sheet for _, sheet in words})
        columns = []
        for choice in CHOICES.values():
            rows = choice_pages(words, *choice)[0]
            if all(len(rows.get(s, [])) >= 2 * PAGE_LEAST for s in sheets):
                lean = [statistics.mean(v for _, v in rows[s]) for s in sheets]
                middle, spread = statistics.mean(lean), statistics.pstdev(lean)
                columns.append([(v - middle) / spread for v in lean])
        orders = [o for o in permutations(range(len(sheets))) if o[0] < o[-1]]

        def way(order, table):
            return sum(math.dist([c[a] for c in table], [c[b] for c in table]) for a, b in zip(order, order[1:]))
        ways = {o: way(o, columns) for o in orders}
        ranked = sorted(orders, key=ways.get)
        stirred = []
        for _ in range(ROUNDS):
            table = [rng.sample(c, len(c)) for c in columns]
            stirred.append(min(way(o, table) for o in orders))
        lines.append(f"  {group} ({len(columns)} choices, {len(orders)} orders): shortest {ways[ranked[0]]:.2f}, stirred shortest {statistics.mean(stirred):.2f}, as short {sum(v <= ways[ranked[0]] for v in stirred) / ROUNDS:.2f}")
        lines += [f"    {ways[o]:6.2f}  " + " - ".join(f"{sheets[i]}/{total - sheets[i]}" for i in o) for o in ranked[:4]]
        lines.append("    share of the first sign of each choice along the shortest way (plain, not against the habit of the words)")
        for name, choice in CHOICES.items():
            marks = defaultdict(list)
            for word, sheet in words:
                if (m := re.fullmatch(choice[0], word)) and m[1] in choice[1:]:
                    marks[sheet].append(m[1] == choice[1])
            if all(len(marks[s]) >= 2 * PAGE_LEAST for s in sheets):
                lines.append(f"      {name:34}" + "".join(f"{statistics.mean(marks[sheets[i]]):6.0%}" for i in ranked[0]))
        for name, order in PROPOSED[group].items():
            places = tuple(sheets.index(s) for s in order)
            places = places if places in ways else places[::-1]
            lines.append(f"    {ways[places]:6.2f}  {name}, place {ranked.index(places) + 1} of {len(orders)}")
    return lines


DRIFT_WORDS = 250   # words a group of pages needs for the line through the whole book
DRIFT_ROUNDS = 200
OTHER_WORDS, OTHER_ROUNDS = 200, 200   # for the single sheets of the other Currier B pages


def drift_group(token):
    """sheet of the baths and stars, all other pages by picture, Currier language and hand"""
    leaf = re.match(r"f(\d+)", token.folio)
    for section, name, total in (("B", "baths", 159), ("S", "stars", 219)):
        if token.I == section and token.L == "B":
            low = min(int(leaf[1]), total - int(leaf[1]))
            return f"{name} {low}/{total - low}"
    name = {"H": "herbal", "P": "pharma"}.get(token.I)
    return name and f"{name} {token.L}"


def group_distances(words):
    """{(group, group): distance of their leans}, every choice scaled to spread 1"""
    leans = defaultdict(dict)
    for name, (pattern, first, second) in CHOICES.items():
        frames, rows = defaultdict(list), []
        for word, group in words:
            if (m := re.fullmatch(pattern, word)) and m[1] in (first, second):
                rows.append((word[:m.start(1)] + "_" + word[m.end(1):], m[1] == first, group))
                frames[rows[-1][0]].append(rows[-1][1])
        mean = {f: statistics.mean(v) for f, v in frames.items() if len(v) >= FRAME_LEAST and len(set(v)) == 2}
        marks = defaultdict(list)
        for frame, mark, group in rows:
            if frame in mean:
                marks[group].append(mark - mean[frame])
        found = {g: statistics.mean(v) for g, v in marks.items() if len(v) >= 2 * PAGE_LEAST}
        spread = statistics.pstdev(found.values())
        for g, v in found.items():
            leans[g][name] = v / spread
    return {(a, b): math.sqrt(statistics.mean((leans[a][n] - leans[b][n]) ** 2 for n in leans[a].keys() & leans[b].keys())) for a in leans for b in leans if a != b}


def shortest_line(groups, far):
    """the shortest way through all groups, start and end free"""
    ways = {(frozenset([g]), g): (0, (g,)) for g in groups}
    for _ in groups[1:]:
        longer = {}
        for (seen, last), (length, way) in ways.items():
            for g in groups:
                if g not in seen:
                    key, new = (seen | {g}, g), length + far[last, g]
                    if key not in longer or new < longer[key][0]:
                        longer[key] = (new, (*way, g))
        ways = longer
    return min(ways.values())[1]


def drift_lines(rng):
    """one line through the sheets of the baths and stars and the herbal pages: where do the parts of the book meet?"""
    words = [(t.word, g) for t in tokens() if t.locus_type[0] == "P" and t.word.isalpha() and (g := drift_group(t))]
    size = Counter(g for _, g in words)
    words = [(w, g) for w, g in words if size[g] >= DRIFT_WORDS]
    groups = sorted({g for _, g in words})
    far = group_distances(words)
    line = shortest_line(groups, far)
    line = line if line.index("herbal A") < len(line) / 2 else line[::-1]
    lines = ["", "one line through all sheets of baths and stars and the herbal and pharma pages, by the leans (shortest way, free ends)", "  " + " - ".join(line),
             "  distance of the baths sheets from the star sheets: " + "; ".join(f"{a}: " + ", ".join(f"{b.split()[1]} {far[a, b]:.2f}" for b in groups if b.startswith("stars")) for a in groups if a.startswith("baths")),
             "  distance from herbal A / herbal B: " + ", ".join(f"{g} {far[g, 'herbal A']:.2f} / {far[g, 'herbal B']:.2f}" for g in line if g[0] in "bs")]
    by_group = defaultdict(list)
    for w, g in words:
        by_group[g].append(w)
    joints, whole = Counter(), 0
    for _ in range(DRIFT_ROUNDS):
        drawn = [(w, g) for g, ws in by_group.items() for w in rng.choices(ws, k=len(ws))]
        way = shortest_line(groups, group_distances(drawn))
        joints.update(tuple(sorted(pair)) for pair in zip(way, way[1:]))
        kinds = [g.split()[0] for g in way if g[0] in "bs"]
        whole += sum(a != b for a, b in zip(kinds, kinds[1:])) == 1
    lines.append(f"  {DRIFT_ROUNDS} times with the words drawn again: baths and stars stay two unbroken stretches {whole / DRIFT_ROUNDS:.0%}; neighbours: "
                 + ", ".join(f"{a} ~ {b} {n / DRIFT_ROUNDS:.0%}" for (a, b), n in joints.most_common(16)))
    return lines


def other_sheet_lines(rng):
    """--sheets: every other Currier B sheet (herbal, rosettes, text pages) against the sheets of the line through the book"""
    def group(t):
        return f"{t.I} {t.Q}{t.B} hand {t.H}" if t.L == "B" and t.I not in "BS" else drift_group(t)
    folios, by_group = defaultdict(dict), defaultdict(list)
    for t in tokens():
        if t.locus_type[0] == "P" and t.word.isalpha() and (g := group(t)):
            by_group[g].append(t.word)
            folios[g][t.folio] = True
    by_group = {g: ws for g, ws in by_group.items() if len(ws) >= OTHER_WORDS}
    known = sorted(g for g in by_group if g.split()[0] in ("baths", "stars"))
    others = sorted(set(by_group) - set(known) - {"herbal A", "pharma A"})
    far = group_distances([(w, g) for g, ws in by_group.items() for w in ws])
    nearest = defaultdict(Counter)
    for _ in range(OTHER_ROUNDS):
        drawn = group_distances([(w, g) for g, ws in by_group.items() for w in rng.choices(ws, k=len(ws))])
        for g in others:
            nearest[g][min(known, key=lambda k: drawn[g, k])] += 1
    lines = [f"other Currier B sheets (picture, quire and sheet, hand): distance of their leans from the sheets of baths and stars; nearest sheet in {OTHER_ROUNDS} new draws of the words"]
    for g in others:
        lines += [f"  {g} ({len(by_group[g])} words; {', '.join(folios[g])})", "      " + ", ".join(f"{k} {far[g, k]:.2f}" for k in sorted(known, key=lambda k: far[g, k])[:5])
                  + "   nearest: " + ", ".join(f"{k} {n / OTHER_ROUNDS:.0%}" for k, n in nearest[g].most_common(3))]
    return lines


def twin_lines():
    """words that differ in one sign choice: does one take the place of the other from sheet to sheet, so that only their sum keeps still?"""
    words = [(t.word, g) for t in tokens() if t.locus_type[0] == "P" and t.word.isalpha() and (g := drift_group(t)) and g[0] in "bs"]
    size, seen = Counter(g for _, g in words), defaultdict(Counter)
    for w, g in words:
        seen[w][g] += 1
    common = [w for w, c in seen.items() if c.total() >= 40]

    def unrest(counts):
        total = counts.total()
        return sum((counts[g] - total * n / len(words)) ** 2 / (total * n / len(words)) for g, n in size.items()) / (len(size) - 1)

    def exchange(a, b):
        """under 1: the sum is calmer than two unrelated words would make it"""
        alone = (unrest(seen[a]) * seen[a].total() + unrest(seen[b]) * seen[b].total()) / (seen[a].total() + seen[b].total())
        return unrest(seen[a] + seen[b]) / alone
    lines = ["", "words that differ in one sign choice, over the sheets of baths and stars: unrest of each word, of their sum, and sum against parts (low = one takes the other's place)"]
    twins = {}
    for name, (pattern, first, second) in CHOICES.items():
        for a in common:
            if (m := re.fullmatch(pattern, a)) and m[1] == first and (b := a[:m.start(1)] + second + a[m.end(1):]) in common:
                twins[a, b] = name
    others = [exchange(a, b) for a, b in combinations(common, 2) if (a, b) not in twins and (b, a) not in twins]
    kinds = defaultdict(list)
    for (a, b), name in twins.items():
        kinds[name].append(exchange(a, b))
    lines.append(f"  any two common words: middle {statistics.median(others):.2f}")
    lines += [f"  {name:32} {statistics.median(v):.2f} ({len(v)} pairs)" for name, v in kinds.items()]
    lines.append("  lowest pairs: " + "; ".join(f"{a} {glyphs(a)} {unrest(seen[a]):.1f} + {b} {glyphs(b)} {unrest(seen[b]):.1f} = {unrest(seen[a] + seen[b]):.1f} ({exchange(a, b):.2f}, lower than {sum(v > exchange(a, b) for v in others) / len(others):.0%} of other pairs)"
                                               for a, b in sorted(twins, key=lambda p: exchange(*p))[:14]))
    return lines


def shared_word_lines():
    """do the two leaves of a sheet also share their words, once the spellings are joined?"""
    lines = ["", "words shared by the two leaves of a sheet, spellings joined (0 = as many as by the size of the leaves), against every other pairing"]
    for group, wanted, total in (("baths", lambda t: t.I == "B", 159), ("stars", lambda t: t.I == "S" and t.L == "B", 219)):
        leaves = defaultdict(Counter)
        for t in tokens():
            if wanted(t) and t.locus_type[0] == "P" and t.word.isalpha():
                leaves[int(re.match(r"f(\d+)", t.folio)[1])][joined(t.word)] += 1
        numbers = sorted(leaf for leaf in leaves if total - leaf in leaves)
        every_word = sum((leaves[leaf] for leaf in numbers), Counter())
        size = every_word.total()
        for label, chosen in (("rare, 2 to 10 times", lambda n: 2 <= n <= 10), ("common", lambda n: n > 10)):
            share = {w: n / size for w, n in every_word.items() if chosen(n)}

            def alike(a, b):
                x, y = leaves[a], leaves[b]
                return sum((x[w] - x.total() * p) * (y[w] - y.total() * p) / p for w, p in share.items()) / math.sqrt(x.total() * y.total())
            table = {pair: alike(*pair) for pair in combinations(numbers, 2)}
            real = [(a, total - a) for a in numbers if a < total - a]
            every = [sum(table[p] for p in pairs) / len(pairs) for pairs in pairings(numbers)]
            score = sum(table[p] for p in real) / len(real)
            lines.append(f"  {group}, {label:20} {score:+6.1f}, all pairings {statistics.mean(every):+6.1f}, as high {sum(v >= score - 1e-9 for v in every) / len(every):.3f}   (" + ", ".join(f"{a}/{b} {table[a, b]:+.0f}" for a, b in real) + ")")
    return lines


def joined(word):
    for _, pattern, new in JOINED:
        word = re.sub(pattern, new, word) if pattern else word
    return word


def entropy_and_kinds(units):
    counts = Counter(units)
    total = counts.total()
    top = sorted(counts.values(), reverse=True)
    return f"{len(counts):7}{-sum(n / total * math.log2(n / total) for n in top):9.2f}{sum(top[:400]) / total:10.0%}{sum(n for n in top if n == 1) / len(top):10.0%}"


def remaining_lines(rng, sounds):
    lines = ["", "who decides a choice, the word (its other signs) or the page? bits above chance, of the bits of the choice (Currier B)",
             f"  {'choice':34}{'bits':>6}{'word':>8}{'page':>8}"]
    words = [(t.word, t.folio) for t in tokens() if t.L == "B" and t.locus_type[0] == "P" and t.word.isalpha()]
    for name, (pattern, first, second) in CHOICES.items():
        rows = [(w[:m.start(1)] + "_" + w[m.end(1):], m[1] == first, page) for w, page in words if (m := re.fullmatch(pattern, w)) and m[1] in (first, second)]
        seen = Counter(f for f, *_ in rows)
        rows = [row for row in rows if seen[row[0]] >= FRAME_LEAST]
        if len(rows) < 200:
            continue
        ones = statistics.mean(mark for _, mark, _ in rows)
        bits = -sum(p * math.log2(p) for p in (ones, 1 - ones))
        lines.append(f"  {name:34}{bits:6.2f}{above_chance([(f, mark) for f, mark, _ in rows], rng):8.3f}{above_chance([(page, mark) for _, mark, page in rows], rng):8.3f}   ({len(rows)} words)")
    lines += ["", f"what is left of the words, {len(words)} of Currier B{'':12}{'kinds':>7}{'bits':>9}{'first 400':>10}{'once only':>10}"]
    left = [w for w, _ in words]
    for name, pattern, new in JOINED:
        left = [re.sub(pattern, new, w) for w in left] if pattern else left
        lines.append(f"  {'+ ' * (name != 'as written') + name:48}{entropy_and_kinds(left)}")
    characters = "".join(HAN.findall(genre_text("medical")))
    for v in OLD_VARIETIES:
        toned = tones(VARIETIES[v])
        for label, spell in (("", lambda c: sounds[c][v]), (" with tones", lambda c: (*sounds[c][v], toned.get(c, "")))):
            syllables = [spell(c) for c in characters if v in sounds.get(c, {})][:len(words)]
            lines.append(f"  {'medical books, ' + VARIETY_NAMES[v] + label:48}{entropy_and_kinds(syllables)}")
    return lines


def neighbour_lines(rng):
    """does the word before or after decide the stroke count inside one page? shuffled among the same first part of the same page"""
    rows = defaultdict(list)
    for t in tokens():
        rows[t.folio, t.line, t.locus].append(t)
    places = []
    for row in rows.values():
        for i, t in enumerate(row):
            if (m := STROKES.fullmatch(t.word)) and m[3] == "n":
                places.append(((t.folio, m[1]), len(m[2]) == 1, row[i - 1].word if i else "", row[i + 1].word if i + 1 < len(row) else ""))
    signs = {"first sign": lambda w: re.match("qo|[cs]h|.|", w)[0], "ending": lambda w: re.search("(ai+n|ai+r|e?dy|[eo]*y|[ao][lr]|.|)$", w)[0],
             "length": len, "strokes": lambda w: len(m[2]) if (m := STROKES.fullmatch(w)) else 0}
    lines = ["", "does the neighbour decide the strokes? bits told, less chance inside the same page and first part (z)"]
    cells = defaultdict(list)
    for i, (cell, *_) in enumerate(places):
        cells[cell].append(i)
    marks = [mark for _, mark, _, _ in places]
    dealt = []
    for _ in range(ROUNDS):
        new = marks[:]
        for members in cells.values():
            values = [marks[i] for i in members]
            rng.shuffle(values)
            for i, value in zip(members, values):
                new[i] = value
        dealt.append(new)
    for side, at in (("word before", 2), ("word after", 3)):
        for name, sign in signs.items():
            keys = [(sign(p[at]), i) for i, p in enumerate(places) if p[at]]
            real = information([(k, marks[i]) for k, i in keys])
            chance = [information([(k, new[i]) for k, i in keys]) for new in dealt]
            lines.append(f"  {side:12}{name:11}{real - statistics.mean(chance):+.4f}  z {(real - statistics.mean(chance)) / statistics.stdev(chance):+.1f}   ({len(keys)} places)")
    return lines


JOINT = (103, 79)      # first leaves of the star sheet and the bath sheet that lie nearest by spelling
JOINT_ROUNDS = 100


def joint_lines(rng):
    """wording that each star sheet shares with each bath sheet: runs of 2 and 3 words, spellings joined, against the same lines stirred; then the shared runs of the joint"""
    sheets = {"S": defaultdict(lambda: defaultdict(list)), "B": defaultdict(lambda: defaultdict(list))}
    for t in tokens():
        if t.I in sheets and t.L == "B" and t.locus_type[0] == "P" and t.word.isalpha():
            leaf = int(re.match(r"f(\d+)", t.folio)[1])
            sheets[t.I][min(leaf, (219 if t.I == "S" else 159) - leaf)][t.folio, t.line].append(t.word)
    stars, baths = ({k: v for k, v in sorted(sheets[i].items()) if sum(map(len, v.values())) > 300} for i in "SB")

    def runs(lines, n, stir=False):
        found = Counter()
        for w in lines.values():
            w = [joined(x) for x in (rng.sample(w, len(w)) if stir else w)]
            found.update(tuple(w[i:i + n]) for i in range(len(w) - n + 1))
        return found

    def shared(a, b):
        return sum(min(n, b[r]) for r, n in a.items())
    lines = []
    for n in (1, 2, 3):
        real = {k: runs(v, n) for group in (stars, baths) for k, v in group.items()}
        stirred = [{k: runs(v, n, True) for group in (stars, baths) for k, v in group.items()} for _ in range(JOINT_ROUNDS if n > 1 else 0)]
        lines += ["", f"runs of {n} shared by a star sheet and a bath sheet" + (", times the number when each line is stirred (cases)" if n > 1 else ", per 100 words of the smaller sheet"),
                  "  " + " " * 8 + "".join(f"{f'{b}/{159 - b}':>14}" for b in baths)]
        for a in stars:
            cells = []
            for b in baths:
                k = shared(real[a], real[b])
                cells.append(f"{k / (sum(shared(r[a], r[b]) for r in stirred) / len(stirred)):.2f} ({k})" if stirred else f"{100 * k / min(real[a].total(), real[b].total()):.0f}")
            lines.append(f"  {f'{a}/{219 - a}':8}" + "".join(f"{c:>14}" for c in cells))
    a, b = (defaultdict(list), defaultdict(list))
    for where, group in ((a, stars[JOINT[0]]), (b, baths[JOINT[1]])):
        for (page, line), w in group.items():
            for i in range(len(w) - 2):
                where[tuple(map(joined, w[i:i + 3]))].append(f"{page}.{line} {' '.join(w[i:i + 3])}")
    lines += ["", "runs of three words in both sheets of the joint, spellings joined"]
    return lines + [f"  {' '.join(r)}: " + "; ".join(a[r]) + "  |  " + "; ".join(b[r]) for r in a if r in b]


FRAME_PARTS = (re.compile("(ol|qol|o|l)?[cs]he*d?y"), re.compile("q?o[kt]a.*"), re.compile("[cs]he?c[kt]he*y"))   # shey qokain chckhy
FRAME_ROUNDS = 1000


def frame_lines(rng):
    """the frame shey + qokain + chckhy on every sheet of stars and baths: its parts, the whole, and the whole when each line is stirred"""
    sheets = defaultdict(lambda: defaultdict(list))
    for t in tokens():
        if t.I in "SB" and t.L == "B" and t.locus_type[0] == "P" and t.word.isalpha():
            leaf, total = int(re.match(r"f(\d+)", t.folio)[1]), 219 if t.I == "S" else 159
            sheets[f"{min(leaf, total - leaf)}/{max(leaf, total - leaf)}"][t.folio, t.line].append(t.word)

    def whole(w):
        return [i for i in range(len(w) - 2) if all(part.fullmatch(x) for part, x in zip(FRAME_PARTS, w[i:]))]
    out = ["", "shey + qokain + chckhy: parts per 1,000 words, whole frame, expected when each line is stirred, as many by chance",
           f"  {'':10}{'words':>7}{'shey':>7}{'qokain':>8}{'chckhy':>8}{'frame':>7}{'stirred':>9}{'chance':>8}"]
    for name, group in sorted(sheets.items(), key=lambda x: int(x[0].split("/")[0])):
        words = [x for w in group.values() for x in w]
        real = sum(len(whole(w)) for w in group.values())
        stirred = [sum(len(whole(rng.sample(w, len(w)))) for w in group.values()) for _ in range(FRAME_ROUNDS)]
        out.append(f"  {name:10}{len(words):7}" + "".join(f"{1000 * sum(bool(part.fullmatch(x)) for x in words) / len(words):{n}.0f}" for part, n in zip(FRAME_PARTS, (7, 8, 8)))
                   + f"{real:7}{sum(stirred) / FRAME_ROUNDS:9.1f}{sum(s >= real for s in stirred) / FRAME_ROUNDS:8.3f}")
        out += [f"      {page}.{line} {' '.join(w[i:i + 3])}" for (page, line), w in group.items() for i in whole(w)]
    return out


BATH_LEAST = 12      # places in the baths a bath word needs
BATH_TIMES = 1.7     # and so many times as common there as on the other star sheets
BATH_EXAMPLES = 5


def bath_word_lines():
    """words of the baths, spellings joined, that the other star sheets hardly have: how common are they on each star sheet?"""
    stars, baths, forms = defaultdict(Counter), Counter(), defaultdict(Counter)
    places = defaultdict(list)
    for t in tokens():
        if t.I in "SB" and t.L == "B" and t.locus_type[0] == "P" and t.word.isalpha():
            leaf, unit = int(re.match(r"f(\d+)", t.folio)[1]), joined(t.word)
            forms[unit][t.word] += 1
            if t.I == "B":
                baths[unit] += 1
            else:
                stars[min(leaf, 219 - leaf)][unit] += 1
                places[min(leaf, 219 - leaf), unit].append(f"{t.folio}.{t.line} {t.word}")
    out = ["", f"bath words on each star sheet: words {BATH_TIMES}+ times as common in the baths as on the other five star sheets; times their rate on those five", f"  {'':10}{'bath words':>12}{'found':>8}{'expected':>10}{'times':>7}{'without chckhy':>16}"]
    listed = []
    for sheet, words in sorted(stars.items()):
        others = sum((c for k, c in stars.items() if k != sheet), Counter())

        def rate(counts, w, more=0.5):
            return (counts[w] + more) / counts.total()
        chosen = [w for w, n in baths.items() if n >= BATH_LEAST and rate(baths, w) >= BATH_TIMES * rate(others, w)]
        plain = [w for w in chosen if "cK" not in w and "CK" not in w and "Kh" not in w]
        cells = [(sum(words[w] for w in some), sum(rate(others, w) for w in some) * words.total()) for some in (chosen, plain)]
        out.append(f"  {f'{sheet}/{219 - sheet}':10}{len(chosen):12}{cells[0][0]:8}{cells[0][1]:10.1f}{cells[0][0] / cells[0][1]:7.2f}{cells[1][0] / cells[1][1]:16.2f}")
        if sheet == JOINT[0]:
            listed = sorted(((words[w] / (rate(others, w) * words.total()), w, 1000 * words[w] / words.total(), 1000 * baths[w] / baths.total(), 1000 * others[w] / others.total()) for w in chosen), reverse=True)
    out += ["", f"bath words, on {JOINT[0]}/{219 - JOINT[0]} against the other star sheets (per 1,000: this sheet, baths, other stars)"]
    return out + [f"  {w:12}{times:6.1f}x {a:7.1f}{b:7.1f}{c:7.1f}   {', '.join(f for f, _ in forms[w].most_common(4)):44} " + "; ".join(places[JOINT[0], w][:BATH_EXAMPLES]) for times, w, a, b, c in listed]


def bath_word_pages():
    """the bath words on every star page and in every paragraph of the joint sheet, against the star pages outside it (1.0)"""
    pages, baths, paragraphs, page = defaultdict(Counter), Counter(), [], None
    for t in tokens():
        if t.I in "SB" and t.L == "B" and t.locus_type[0] == "P" and t.word.isalpha():
            if t.I == "B":
                baths[joined(t.word)] += 1
                continue
            if t.para_start and t.line_pos in ("first", "only") or t.folio != page:
                paragraphs.append((t.folio, t.line, []))
            page = t.folio
            pages[page][joined(t.word)] += 1
            paragraphs[-1][2].append(joined(t.word))
    sheet = [f"f{leaf}{side}" for leaf in (JOINT[0], 219 - JOINT[0]) for side in "rv"]
    others = sum((c for p, c in pages.items() if p not in sheet), Counter())

    def rate(counts, w):
        return (counts[w] + 0.5) / counts.total()
    chosen = {w for w, n in baths.items() if n >= BATH_LEAST and rate(baths, w) >= BATH_TIMES * rate(others, w)}
    usual = sum(rate(others, w) for w in chosen)

    def times(words):
        return sum(w in chosen for w in words) / len(words) / usual
    out = ["", "bath words by star page (1.0 = star pages outside the joint sheet; baths " + f"{times(list(baths.elements())):.2f})", "  " + ", ".join(f"{p} {times(list(c.elements())):.2f}" for p, c in pages.items() if c.total() > 100)]
    return out + [f"  {p}, by paragraph (first line): " + ", ".join(f"{line} {times(w):.1f}" for q, line, w in paragraphs if q == p and len(w) >= 15) for p in sheet if p in pages]


SPELLING_PAIRS = {"olk- (olkain, olkeedy)": "q?olk.*", "lk- (lkain, lkeedy)": "lk.*", "dal dar dol dor": "d[ao][lr]", "al ar": "a[lr]", "ol or qol": "q?o[lr]", "dy": "dy", "-dal -dar joined": ".+d[ao][lr]", "daiin dain dair": "da+i+[nr]",
                  "sol sar sal sor, line start": "s[ao][lr]", "sol sar sal sor, later": "s[ao][lr]"}


def spelling_pair_lines():
    """bath words and star words that may be one word in two spellings: per 1,000 words on every sheet and section"""
    groups = defaultdict(list)
    for t in tokens():
        if t.locus_type[0] == "P" and t.word.isalpha():
            leaf = int(re.search(r"\d+|$", t.folio)[0] or 0)   # the rosettes have no leaf number
            total = {"S": 219, "B": 159}.get(t.I)
            groups[f"{min(leaf, total - leaf)}/{max(leaf, total - leaf)}" if total and t.L == "B" else {"P": "pharma"}.get(t.I, "herbal " + t.L if t.I == "H" else "rest")].append(t)
    names = [n for n in sorted(groups, key=lambda n: (not n[0].isdigit(), int(n.split("/")[0]) if n[0].isdigit() else 0, n)) if len(groups[n]) > 300]
    out = ["", "one word in two spellings? per 1,000 words", " " * 30 + "".join(f"{n:>10}" for n in names)]
    for label, pattern in SPELLING_PAIRS.items():
        row = []
        for n in names:
            hits = sum(bool(re.fullmatch(pattern, t.word)) and ("line start" not in label or t.line_pos == "first") and ("later" not in label or t.line_pos != "first") for t in groups[n])
            row.append(f"{1000 * hits / len(groups[n]):10.1f}")
        out.append(f"  {label:28}" + "".join(row))
    return out


def main():
    if "--joint" in sys.argv:
        text = "\n".join(joint_lines(random.Random(SEED)) + frame_lines(random.Random(SEED)) + bath_word_lines() + bath_word_pages() + spelling_pair_lines())
        OUT.with_name("page_habit_joint.out").write_text(text + "\n", encoding="utf8")
        print(text)
        return
    if "--sheets" in sys.argv:
        text = "\n".join(other_sheet_lines(random.Random(SEED)))
        OUT.with_name("page_habit_sheets.out").write_text(text + "\n", encoding="utf8")
        print(text)
        return
    rng = random.Random(SEED)
    words = found()
    lines = [__doc__.split("\n")[0], "", "strokes 1 / 2 / 3 before -n and -r"]
    table = defaultdict(Counter)
    for first, strokes, last, _ in words:
        table[last, first][strokes] += 1
    for last in "nr":
        total = sum((c for (sign, _), c in table.items() if sign == last), Counter())
        lines.append(f"-{last}: " + " / ".join(str(total[i]) for i in (1, 2, 3)))
    lines += ["", f"{'first part':12}{'-ain':>6}{'-aiin':>6}{'-aiiin':>7}{'one stroke':>12}   | {'-air':>5}{'-aiir':>6}{'one stroke':>12}"]
    n_firsts = sorted((f for (sign, f), c in table.items() if sign == "n" and c.total() >= MINIMUM), key=lambda f: -share(table["n", f]))
    for f in n_firsts:
        n, r = table["n", f], table["r", f]
        lines.append(f"{f or '(bare)':9}{glyphs(f) if f else '':3}{n[1]:6}{n[2]:6}{n[3]:7}{share(n):12.0%}   | {r[1]:5}{r[2]:6}" + (f"{share(r):12.0%}" if r else ""))
    nasal = [(f, min(s, 2), t) for f, s, last, t in words if last == "n"]
    lines += ["", "bits told about one stroke or more (of 1), above chance:"]
    for name, key in {"first part": lambda f, t: f, "last sign before a": lambda f, t: f[-1:], "page": lambda f, t: t.folio, "Currier hand": lambda f, t: t.L, "section": lambda f, t: t.I,
                      "line end": lambda f, t: t.line_pos == "last"}.items():
        lines.append(f"  {name:22}{above_chance([(key(f, t), s) for f, s, t in nasal], rng):.3f}")
    kt = [(t.folio, s) for f, s, t in nasal if f[-1:] in ("k", "t") and f]
    d_ = [(t.folio, s) for f, s, t in nasal if f[-1:] not in ("k", "t")]
    lines += [f"  page, after k/t only  {above_chance(kt, rng):.3f} ({len(kt)} words)", f"  page, other words     {above_chance(d_, rng):.3f} ({len(d_)} words)"]
    by_line = defaultdict(list)
    for f, s, t in nasal:
        by_line[t.folio, t.line].append((f, s))
    pairs = [(a[1], b[1]) for row in by_line.values() for a, b in zip(row, row[1:]) if a[0] != b[0]]
    lines.append(f"  the word before in the line, other first part  {above_chance(pairs, rng):.3f} ({len(pairs)} pairs)")
    _, sounds, _, _, _, old = setup()
    lines += ["", "Chinese syllables in -n by initial: share of each rime (running text)"]
    for v in OLD_VARIETIES:
        counts = defaultdict(Counter)
        for c, n in old.items():
            if v in sounds.get(c, {}):
                initial, rime = initial_rime(sounds[c][v][0])
                if initial and rime:
                    counts[initial][rime] += n
        lines.append(VARIETY_NAMES[v])
        lines += [f"   {i:6}" + "".join(f"{r} {counts[i][r] / counts[i].total():4.0%}  " for r in RIMES) + f"({counts[i].total()})" for i in INITIALS if counts[i]]
    lines += page_lines(nasal, sounds) + choice_lines(rng, sounds) + german_lines(rng) + neighbour_lines(rng) + habit_lines() + sheet_lines() + shared_word_lines() + order_lines(rng) + drift_lines(rng) + twin_lines() + remaining_lines(rng, sounds)
    OUT.write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
