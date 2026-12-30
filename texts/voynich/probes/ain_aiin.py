#!/usr/bin/env python3
"""-ain and -aiin (user 2026-12-30: "ian yan yuan or tone markers"): which first parts take which, which signs count the strokes,
and what Chinese rimes in -n do after the same kind of initial.
usage: PYTHONPATH=. python3 ain_aiin.py   (writes ain_aiin.out)"""
import math
import random
import re
import statistics
from collections import Counter, defaultdict
from pathlib import Path

from bath_homophones import TEXTS
from chinese_varieties import tones
from freq_candidates import VARIETIES, VARIETY_NAMES, setup
from genre_patterns import HAN, body
from homonyms import glyphs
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
        if len(means) > 8:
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


def main():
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
    lines += page_lines(nasal, sounds) + choice_lines(rng, sounds) + neighbour_lines(rng)
    OUT.write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
