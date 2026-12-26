#!/usr/bin/env python3
"""Shortened words read back as in read_shortened.py, but the first letter is shifted along the alphabet (Isidore's next letter) by an amount
that hangs on the ending of the word before, or on the front mark (qo-, o-, y-) (night shift 2026-12-26). No table and no amount is assumed,
all are searched. Middle of the word = last inner vowel, or the second letter. Currier A and B. A first run also had both shifts at once and
reading from the right: worse everywhere, left out here.
Checks: real text written this way and read back by the same search; Voynich fronts, starts, middles and endings dealt again.
usage: PYTHONPATH=. python3 read_carried.py > read_carried.out"""
import math
import random
from collections import Counter, defaultdict
from multiprocessing import Pool

import numpy as np

from letter_per_word import LANGUAGE, cut_like, parts
from own_or_next import LANGUAGES, SHOWN
from read_shortened import (ENDS_KEPT, HEAT, LETTERS, MIDDLES_KEPT, OTHER, SEED, STARTS_KEPT, VOWELS, chances, first_two, form,
                            forms_of, written_so)
from shortened_words import vowelled
from spell_key_without_x import LINES

STEPS, TRIES, SWITCHES_KEPT = 120000, 16, 40
# parts of the key that move, share of the steps: middles and endings are never shifted, so they are found first, then shifts and starts
STAGES = [((2, 3), .25), ((0, 1), .5), ((0, 1, 2, 3), .25)]
RING_SIZE = len(LETTERS) - 1  # the shift runs through the letters, never to "no letter"
FIRST = "|"  # no word before
FORMS = {"last inner vowel": (form, VOWELS), "second letter": (first_two, LETTERS)}
# name: (start of the word, what the shift hangs on), from the parts of the word and the ending before
SWITCHES = {"no shift": (lambda p, before: p[0] + p[1], lambda p, before: ""),
            "ending before": (lambda p, before: p[0] + p[1], lambda p, before: before),
            "front mark": (lambda p, before: p[1], lambda p, before: p[0])}


def units_of(lines, switch):
    """lines of (switch, start, middle, end)"""
    start, turn = SWITCHES[switch]
    out = []
    for line in lines:
        befores = [FIRST] + [p[3] for p in line]
        out.append([(turn(p, before), start(p, before), p[2], p[3]) for p, before in zip(line, befores)])
    return out


def numbered(lines):
    kept = []
    for i, size in enumerate((SWITCHES_KEPT, STARTS_KEPT, MIDDLES_KEPT, ENDS_KEPT)):
        kept.append([u for u, _ in Counter(w[i] for line in lines for w in line).most_common(size)] + [OTHER])
    tables = [{u: n for n, u in enumerate(k)} for k in kept]
    return kept, [[tuple(t.get(u, len(t) - 1) for t, u in zip(tables, w)) for w in line] for line in lines]


def entropy_sum(count):
    count = count[count > 0]
    return (count * np.log2(count)).sum()


def searched(job, given=None):
    """(bits a word, bits a word without any reading, key); key = shift of every switch, letter of every start, middle, end"""
    lines, sizes, (whole, link), seed = job
    rng = random.Random(seed)
    t, s, m, e = np.array(list(kinds := Counter(w for line in lines for w in line))).T
    n = np.array(list(kinds.values()), float)
    pairs = Counter((a[3], b[0], b[1]) for line in lines for a, b in zip(line, line[1:]))
    before, turn, start = np.array(list(pairs)).T
    joined = np.array(list(pairs.values()), float)
    choices = (RING_SIZE, RING_SIZE, whole.shape[1], len(LETTERS))
    key = given or [np.array([rng.randrange(c) for _ in range(size)]) for size, c in zip(sizes, choices)]
    cells = np.bincount(t * sizes[1] + s, n, sizes[0] * sizes[1])
    cell_turn, cell_start = np.divmod(np.arange(len(cells)), sizes[1])
    fixed = entropy_sum(cells) + sum(entropy_sum(np.bincount(units, n)) for units in (m, e))
    without = (entropy_sum(np.bincount(t, n)) + 2 * n.sum() * math.log2(n.sum()) - fixed) / n.sum()
    middles, ends = np.bincount(m, n, sizes[2]), np.bincount(e, n, sizes[3])

    def score():
        first = (key[1][s] + key[0][t]) % RING_SIZE
        letters = np.bincount(cell_turn * RING_SIZE + (key[1][cell_start] + key[0][cell_turn]) % RING_SIZE, cells)
        shared = entropy_sum(letters) + entropy_sum(np.bincount(key[2], middles)) + entropy_sum(np.bincount(key[3], ends))
        links = joined @ link[key[3][before], (key[1][start] + key[0][turn]) % RING_SIZE]
        return (n @ whole[first, key[2][m], key[3][e]] + links + fixed - shared) / n.sum()
    if given:
        return -score(), without, key
    unshifted = np.log2((2 ** whole).sum(0))

    def score_unshifted():
        shared = entropy_sum(np.bincount(key[2], middles)) + entropy_sum(np.bincount(key[3], ends))
        return (n @ unshifted[key[2][m], key[3][e]] - shared) / n.sum()
    for moving, share in STAGES:
        rated = score if 0 in moving else score_unshifted
        now, best, steps = rated(), None, int(STEPS * share)
        weights = [sizes[w] for w in moving]
        for step in range(steps):
            which = rng.choices(moving, weights)[0]
            at, old = rng.randrange(sizes[which]), key[which].copy()
            if rng.random() < .3:
                other = rng.randrange(sizes[which])
                key[which][[at, other]] = key[which][[other, at]]
            else:
                key[which][at] = rng.randrange(choices[which])
            new = rated()
            if new >= now or rng.random() < math.exp((new - now) / (HEAT * (1 - step / steps) + 1e-6)):
                now = new
            else:
                key[which] = old
            if best is None or now > best[0]:
                best = now, [k.copy() for k in key]
        key = [k.copy() for k in best[1]]
    return -best[0], without, best[1]


def read(w, key, middles):
    return LETTERS[(key[1][w[1]] + key[0][w[0]]) % RING_SIZE] + middles[key[2][w[2]]] + LETTERS[key[3][w[3]]]


def one_shift(lines, key):
    used = Counter(key[0][w[0]] for line in lines for w in line)
    return max(used.values()) / used.total()


def dealt(lines, rng):
    columns = [rng.sample(c, len(c)) for c in map(list, zip(*(w for line in lines for w in line)))]
    again = iter(zip(*columns))
    return [[next(again) for _ in line] for line in lines]


def real_text(forms, middles, switch, shape, rng):
    """real forms in units, the first letter moved back by a drawn amount for every switch"""
    sizes, units, key = written_so(forms, [STARTS_KEPT + 1, MIDDLES_KEPT + 1, ENDS_KEPT + 1], rng, middles)
    signs = defaultdict(list)
    for number, letter in enumerate(key[0]):
        signs[letter].append(number)
    for letter in set(range(RING_SIZE)) - set(signs):  # a shift can ask for a letter no word begins with
        signs[letter].append(sizes[0])
        key[0] = np.append(key[0], letter)
        sizes[0] += 1
    fronts, uses_front, uses_before = 4, "front" in switch, "before" in switch
    turns = (fronts if uses_front else 1) * (sizes[2] + 1 if uses_before else 1)
    shift = np.array([rng.randrange(RING_SIZE) for _ in range(turns)])
    lines = []
    for line in cut_like(list(zip(forms, units)), shape):
        before, out = sizes[2], []
        for (first, *_), (_, middle, end) in line:
            turn = (before if uses_before else 0) * (fronts if uses_front else 1) + (rng.randrange(fronts) if uses_front else 0)
            out.append((turn, rng.choice(signs[(LETTERS.index(first) - shift[turn]) % RING_SIZE]), middle, end))
            before = end
        lines.append(out)
    return lines, [turns, *sizes], [shift, *key]


def main():
    rng, jobs, names = random.Random(SEED), [], []
    shapes = {c: [line for p, line in LINES.items() if LANGUAGE[p[0]] == c and len(line) > 1] for c in "AB"}
    for language in ("Latin", "Bavarian"):
        for rule, (make, middles) in FORMS.items():
            table = chances(language, make, middles)
            for switch in SWITCHES:
                for currier, shape in shapes.items():
                    lines = [[parts(w) for w in line] for line in shape]
                    for pen, text in (("forwards", lines), ("dealt again", dealt(lines, rng))):
                        kept, numbers = numbered(units_of(text, switch))
                        names.append((language, rule, switch, currier, pen, kept, None))
                        jobs.append((numbers, [len(k) for k in kept], table))
                forms = [f for line in cut_like(forms_of(language, make), shapes["B"]) for f in line]
                lines, sizes, key = real_text(forms, middles, switch, shapes["B"], rng)
                names.append((language, rule, switch, "-", "real text", None, (forms, key)))
                jobs.append((lines, sizes, table))
    with Pool() as pool:
        found = pool.map(searched, [(*job, seed) for job in jobs for seed in range(TRIES)], chunksize=1)
    print("## Bits a word the reading saves (more = closer to the language; below 0 = worse than no reading at all)")
    shown = []
    for i, (language, rule, switch, currier, pen, kept, truth) in enumerate(names):
        bits, without, key = min(found[i * TRIES:(i + 1) * TRIES], key=lambda f: f[0])
        extra, middles = "", FORMS[rule][1]
        if truth:
            forms, right_key = truth
            words = [read(w, key, middles) for line in jobs[i][0] for w in line]
            right = searched((*jobs[i], SEED), right_key)
            extra = f"   right words {sum(a == ''.join(b) for a, b in zip(words, forms)) / len(words):.0%}, the right key saves {right[1] - right[0]:+.2f}"
        print(f"  {language:9} {rule:17} shift by: {switch:29} {currier} {pen:15} {without - bits:+.2f}   words with the commonest shift {one_shift(jobs[i][0], key):.0%}{extra}")
        if kept and pen != "dealt again" and switch != "no shift":
            shown.append((without - bits, language, rule, switch, currier, pen, kept, key))
    for saved, language, rule, switch, currier, pen, kept, key in sorted(shown, key=lambda x: -x[0])[:8]:
        make, middles = FORMS[rule]
        stands_for = defaultdict(Counter)
        for w in vowelled(LANGUAGES[language]):
            if w and (f := make(w)):
                stands_for["".join(f)][w] += 1
        print(f"\n### {saved:+.2f} {language}, {rule}, shift by {switch}, {currier}, {pen}")
        print("  shifts " + " ".join(f"{u or '∅'}={x}" for u, x in zip(kept[0], key[0])))
        for title, units, k, alphabet in zip(("start", "middle", "end"), kept[1:], key[1:], (LETTERS, middles, LETTERS)):
            print(f"  {title:7}" + " ".join(f"{u or '∅'}={alphabet[x]}" for u, x in zip(units, k)))
        tables = [{u: n for n, u in enumerate(k)} for k in kept]
        for p in [p for p in SHOWN if LANGUAGE[p[0]] == currier]:
            line = units_of([[parts(w) for w in LINES[p]]], switch)[0]
            words = [read(tuple(t.get(u, len(t) - 1) for t, u in zip(tables, w)), key, middles) for w in line]
            print(f"  {p[0]}.{p[1]:<3} " + " ".join("/".join(w for w, _ in stands_for[r].most_common(2)) or f"({r})" for r in words))


if __name__ == "__main__":
    main()
