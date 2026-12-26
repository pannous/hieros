#!/usr/bin/env python3
"""The shortening rule of shortened_words.py in reverse (night shift 2026-12-26): start of a Voynich word = first letter, middle = last inner
vowel, ending = last letter of one Latin or Bavarian word. No table is assumed: the best letter for every start, middle and ending is searched
(several may share a letter), by how usual the short forms are and how a word's last letter goes with the next first letter. Signs that share
a letter cost the bits of choosing between them; without that cost every sign becomes the same letter and every word "eius" (first run).
Checks: real text written this way with as many units, read back by the same search; and Voynich starts, middles and endings dealt again.
usage: PYTHONPATH=. python3 read_shortened.py > read_shortened.out"""
import math
import random
import re
from collections import Counter, defaultdict
from multiprocessing import Pool

import numpy as np

from letter_per_word import LANGUAGE, cut_like, information, parts
from own_or_next import LANGUAGES, SHOWN
from shortened_words import V, plain, vowelled
from spell_key_checks import RING
from spell_key_without_x import LINES
from spell_shift import LATIN

STARTS_KEPT, MIDDLES_KEPT, ENDS_KEPT = 24, 14, 18
STEPS, TRIES, SEED, FLAT, HEAT = 100000, 10, 1, .1, .15  # FLAT: share of the form's chance taken from its letters alone
NONE, OTHER = "-", "…"
LETTERS, VOWELS = LATIN + NONE, "aeiov" + NONE  # u is written v
CHECKS = {"Latin": ["Latin"], "Bavarian": ["Bavarian", "German recipes"]}  # the recipes are another book, in other spelling, than the model's
CUTS = {"front mark left out": lambda p: (p[1], p[2], p[3]), "front mark part of the start": lambda p: (p[0] + p[1], p[2], p[3])}


def form(w):
    """dominus → d v s; et → e - t; a → a - -"""
    inner = re.findall(f"[{V}]", w[1:-1])
    spelled = plain([w])
    if not spelled or not (w := spelled[0]):
        return None
    return w[0], plain([inner[-1]])[0].replace("y", "i") if inner else NONE, w[-1] if len(w) > 1 else NONE


def first_two(w):
    """dominus → d o s; et → e - t"""
    spelled = plain([w])
    if not spelled or not (w := spelled[0]):
        return None
    return w[0], w[1] if len(w) > 2 else NONE, w[-1] if len(w) > 1 else NONE


def forms_of(language, make=form):
    return [f for w in vowelled(LANGUAGES[language]) if w and (f := make(w))]


def chances(language, make=form, middles=VOWELS):
    """log2 chance of every form, and of a first letter after a last letter compared with anywhere"""
    forms, shape = forms_of(language, make), (len(LETTERS), len(middles), len(LETTERS))
    count, link = np.zeros(shape), np.full((len(LETTERS), len(LETTERS)), .5)
    for a, b in zip(forms, forms[1:]):
        count[LETTERS.index(a[0]), middles.index(a[1]), LETTERS.index(a[2])] += 1
        link[LETTERS.index(a[2]), LETTERS.index(b[0])] += 1
    p = count / count.sum()
    first, vowel, last = (p.sum(axis=x) + 1e-4 for x in ((1, 2), (0, 2), (0, 1)))
    single = first[:, None, None] * vowel[None, :, None] * last[None, None, :]
    return np.log2((1 - FLAT) * p + FLAT * single), np.log2(link * link.sum() / link.sum(1, keepdims=True) / link.sum(0, keepdims=True))


def numbered(lines):
    """lines of (start, middle, end) with rare units as one, as numbers"""
    kept = []
    for i, size in enumerate((STARTS_KEPT, MIDDLES_KEPT, ENDS_KEPT)):
        kept.append([u for u, _ in Counter(w[i] for line in lines for w in line).most_common(size)] + [OTHER])
    tables = [{u: n for n, u in enumerate(k)} for k in kept]
    return kept, [[tuple(t.get(u, len(t) - 1) for t, u in zip(tables, w)) for w in line] for line in lines]


def searched(job, given=None):
    """(bits a word, key) — key = letter number for every start, middle, end"""
    lines, sizes, (whole, link), seed = job
    rng = random.Random(seed)
    kinds = Counter(w for line in lines for w in line)
    s, m, e = np.array(list(kinds)).T
    n = np.array(list(kinds.values()), float)
    joins = np.zeros((sizes[2], sizes[0]))
    for line in lines:
        for a, b in zip(line, line[1:]):
            joins[a[2], b[0]] += 1
    ends, starts = np.indices(joins.shape)
    choices = (len(LETTERS) - 1, len(VOWELS), len(LETTERS))
    key = [np.array([rng.randrange(c) for _ in range(size)]) for size, c in zip(sizes, choices)]

    used = [np.bincount(units, n, size) for units, size in zip((s, m, e), sizes)]
    fixed = sum((u[u > 0] * np.log2(u[u > 0])).sum() for u in used)

    def score():
        shared = 0
        for u, k in zip(used, key):
            total = np.bincount(k, u)
            total = total[total > 0]
            shared += (total * np.log2(total)).sum()
        return (n @ whole[key[0][s], key[1][m], key[2][e]] + (joins * link[key[2][ends], key[0][starts]]).sum() + fixed - shared) / n.sum()
    if given:
        key = given
        return -score(), key
    now, best = score(), None
    for step in range(STEPS):
        which = rng.choices((0, 1, 2), sizes)[0]
        at = rng.randrange(sizes[which])
        old = key[which].copy()
        if rng.random() < .3:  # two units change letters
            other = rng.randrange(sizes[which])
            key[which][[at, other]] = key[which][[other, at]]
        else:
            key[which][at] = rng.randrange(choices[which])
        new = score()
        if new >= now or rng.random() < math.exp((new - now) / (HEAT * (1 - step / STEPS) + 1e-6)):
            now = new
        else:
            key[which] = old
        if best is None or now > best[0]:
            best = now, [k.copy() for k in key]
    return -best[0], best[1]


def backwards(lines):
    return [[w[::-1] for w in line[::-1]] for line in lines]


def written_so(forms, sizes, rng, middles=VOWELS):
    """real forms in units: every letter gets one unit or, the commoner it is, more, until as many are used as in the Voynich"""
    tables = []
    for i, size in enumerate(sizes):
        count = Counter(f[i] for f in forms)
        units = Counter({x: 1 for x in count})
        while units.total() < size:
            units[max(count, key=lambda x: count[x] / units[x])] += 1
        numbers = iter(rng.sample(range(units.total()), units.total()))
        tables.append({x: [next(numbers) for _ in range(k)] for x, k in units.items()})
    sizes = [max(sum(map(len, t.values())), size) for t, size in zip(tables, sizes)]
    key = [np.zeros(size, int) for size in sizes]
    for k, t, alphabet in zip(key, tables, (LETTERS, middles, LETTERS)):
        for x, numbers in t.items():
            k[numbers] = alphabet.index(x)
    return sizes, [tuple(rng.choice(t[x]) for t, x in zip(tables, f)) for f in forms], key


def read(w, key):
    return LETTERS[key[0][w[0]]] + VOWELS[key[1][w[1]]] + LETTERS[key[2][w[2]]]


def ties(lines):
    """(bits a word if its parts had nothing to do with each other, bits by which start, middle and end really go together), chance taken off"""
    words, rng = [w for line in lines for w in line], random.Random(SEED)
    columns = list(zip(*words))
    alone = sum(information([c]) for c in columns)
    return alone, information([list(zip(*(rng.sample(c, len(c)) for c in columns)))]) - information([words])


def alike(a, b, numbers):
    """share of the words two keys read the same way"""
    words = [w for line in numbers for w in line]
    return sum(read(w, a) == read(w, b) for w in words) / len(words)


def main():
    rng = random.Random(SEED)
    places = [p for p, line in LINES.items() if LANGUAGE[p[0]] == "B" and len(line) > 1]
    shape = [LINES[p] for p in places]
    jobs, names = [], []
    for language in ("Latin", "Bavarian"):
        table = chances(language)
        for name, take in CUTS.items():
            lines = [[take(parts(w)) for w in line] for line in shape]
            columns = [rng.sample(c, len(c)) for c in map(list, zip(*(w for line in lines for w in line)))]
            again = iter(zip(*columns))
            dealt = [[next(again) for _ in line] for line in lines]
            for pen, text in (("forwards", lines), ("from the right", backwards(lines)), ("forwards, parts dealt again", dealt)):
                kept, numbers = numbered(text)
                names.append((language, name, pen, kept, numbers, None))
                jobs.append((numbers, [len(k) for k in kept], table))
        for source in CHECKS[language]:
            flat = [f for line in cut_like(forms_of(source), shape) for f in line]
            sizes, units, right_key = written_so(flat, [STARTS_KEPT + 1, MIDDLES_KEPT + 1, ENDS_KEPT + 1], rng)
            names.append((language, f"real text: {source}", "written so", None, cut_like(units, shape), (flat, right_key, table, sizes)))
            jobs.append((names[-1][4], sizes, table))
    with Pool() as pool:
        found = pool.map(searched, [(*job, seed) for job in jobs for seed in range(TRIES)], chunksize=1)
    print("## Bits a word, lower = closer to the language")
    shown = []
    for i, (language, name, pen, kept, numbers, truth) in enumerate(names):
        tries = sorted(found[i * TRIES:(i + 1) * TRIES], key=lambda f: f[0])
        bits, key = tries[0]
        alone, tie = ties(numbers)
        extra = f"   parts unconnected {alone:.2f}, their real tie {tie:.2f}, the reading explains {alone - bits:+.2f}; two best tries read alike {alike(key, tries[1][1], numbers):.0%}"
        if truth:
            forms, right_key, table, sizes = truth
            whole = [read(w, key) for line in numbers for w in line]
            extra += f"   right words {sum(a == ''.join(b) for a, b in zip(whole, forms)) / len(whole):.0%}; the right key gives {searched((numbers, sizes, table, SEED), right_key)[0]:.2f}"
        print(f"  {language:9} {name:30} {pen:28} {bits:.2f}{extra}")
        if kept and "dealt" not in pen:
            shown.append((language, name, pen, kept, key))
    for language, name, pen, kept, key in shown:
        stands_for = defaultdict(Counter)
        for w in vowelled(LANGUAGES[language]):
            if w and (f := form(w)):
                stands_for["".join(f)][w] += 1
        letters = (LETTERS, VOWELS, LETTERS)
        print(f"\n### {language}, {name}, {pen}")
        for title, units, k, alphabet in zip(("start", "middle", "end"), kept, key, letters):
            print(f"  {title:7}" + " ".join(f"{u or '∅'}={alphabet[x]}" for u, x in zip(units, k)))
        print(f"  starts at their ring place in the full alphabet: {' '.join(u for u, x in zip(kept[0], key[0]) if u in RING and x + 1 == RING[u]) or '-'}")
        tables = [{u: n for n, u in enumerate(k)} for k in kept]
        for p in SHOWN:
            line = [CUTS[name](parts(w)) for w in LINES[p]]
            line = backwards([line])[0] if pen == "from the right" else line
            line = [tuple(t.get(u, len(t) - 1) for t, u in zip(tables, w)) for w in line]
            print(f"  {p[0]}.{p[1]:<3} " + " ".join("/".join(w for w, _ in stands_for[r].most_common(2)) or f"({r})" for r in (read(w, key) for w in line)))


if __name__ == "__main__":
    main()
