#!/usr/bin/env python3
"""Does turning a carried shift back leave fewer different words? (night shift 2026-12-26, after fact number two)
If the ending of a word moves the first sign of the next one along the f57v ring, one word is written in many ways. Turned back by the right
step, those ways fall together: fewer different words, fewer bits a word. No language and no key of sounds is needed.
Each ending gets the step that leaves the fewest bits a word (0 = no shift allowed). Beside it: the ring with its signs dealt to other places,
the words dealt inside their page, and Latin and Bavarian syllables really written with such a shift, plain and with some filler.
Also a shift set by the word's own front mark (qo-, o-, y-), and the steps fixed by the ring itself: the place of the ending sign, on or back.
usage: PYTHONPATH=. python3 turn_back.py > turn_back.out"""
import random
from collections import Counter
from itertools import groupby
from multiprocessing import Pool

import numpy as np

from free_spellings import eva, in_lines, one_sign, syllables
from letter_per_word import LANGUAGE
from own_or_next import FULL, SHOWN
from spell_key_checks import RING
from spell_key_without_x import LINES

SEED, DEALT_RINGS, ROUNDS, COMMON_ENDINGS = 1, 100, 4, 8
VOYNICH_RING = RING | {"C": RING["c"], "S": RING["s"], "n": 14}
RING_SIZE = 17
FRONT_MARKS = ("qo", "o", "y", "")
MARK_STEPS = {"1": 1, "2": 2, "3": 5, "": 0}
FILLER_FRONT, FILLER_BACK = ["", "", "1"], ["", "", "4", "5"]
LATIN_RING = {x: i for i, x in enumerate(FULL)} | {"4": 5, "5": 11}


def cut(word, marks):
    """front mark, moved sign, rest"""
    mark = next(m for m in marks if word.startswith(m) and len(word) > len(m))
    return mark, word[len(mark)], word[len(mark) + 1:]


class Carried:
    """every word with the ending before it; the moved sign apart from the rest"""
    def __init__(self, lines, marks, backwards, own_mark):
        lines = [[w[::-1] for w in line[::-1]] for line in lines] if backwards else lines
        tokens = [(line[i - 1][-1] if i else "", *cut(w, marks)) for line in lines for i, w in enumerate(line)]
        if own_mark:  # the front mark says how far, and is no part of the word
            tokens = [(mark, "", sign, rest) for _, mark, sign, rest in tokens]
        common = [e for e, _ in Counter(t[0] for t in tokens if t[0]).most_common(COMMON_ENDINGS)]
        self.endings, self.tokens = common, tokens
        self.ending = np.array([common.index(t[0]) + 1 if t[0] in common else 0 for t in tokens])

    def on(self, ring, size):
        """places of the moved signs; signs with one place stay apart through their frame"""
        number, first = {}, {}
        for sign in sorted(ring, key=lambda s: (ring[s], s)):
            first.setdefault(ring[sign], []).append(sign)
        layer = {s: i for group in first.values() for i, s in enumerate(group)}
        self.size, self.place = size, np.array([ring.get(s, 0) % size for _, _, s, _ in self.tokens])
        self.moves = np.array([s in ring for _, _, s, _ in self.tokens])
        self.frame = np.array([number.setdefault((m, r, layer.get(s, s)), len(number)) for _, m, s, r in self.tokens])
        return self

    def left(self, steps):
        """bits a word and number of different words after turning back"""
        place = np.where(self.moves, (self.place - np.asarray(steps)[self.ending]) % self.size, 0)
        n = np.unique(self.frame * self.size + place, return_counts=True)[1]
        return np.log2(n.sum()) - (n * np.log2(n)).sum() / n.sum(), len(n)

    def best(self):
        steps = [0] * (len(self.endings) + 1)
        for _ in range(ROUNDS):
            before = list(steps)
            for e in range(1, len(steps)):
                steps[e] = min(range(self.size), key=lambda s: (self.left(steps[:e] + [s] + steps[e + 1:])[0], s))
            if steps == before:
                break
        return steps

    def by_place(self, ring, way):
        return [0] + [way * ring.get(e, 0) for e in self.endings]


def dealt_ring(ring, rng):
    signs, places = list(ring), list(ring.values())
    rng.shuffle(places)
    return dict(zip(signs, places))


def dealt_words(places, lines, rng):
    out = []
    for _, page in groupby(zip(places, lines), key=lambda x: x[0]):
        page = [line for _, line in page]
        words = [w for line in page for w in line]
        rng.shuffle(words)
        out += in_lines(words, page)
    return out


def written_with_shift(lines, ring, rng, filler):
    """first letter moved on by the last written sign of the word before; filler in front and behind"""
    size, out = len(FULL), []
    for line in lines:
        row = []
        for w in line:
            step = ring.get(row[-1][-1], 0) if row else 0
            moved = FULL[(FULL.index(w[0]) + step) % size] + w[1:]
            row.append((rng.choice(FILLER_FRONT) if filler else "") + moved + (rng.choice(FILLER_BACK) if filler else ""))
        out.append(row)
    return out


def written_with_mark(word, rng):
    """a freely chosen front mark says how far the first letter is moved"""
    mark = rng.choice(list(MARK_STEPS))
    return mark + FULL[(FULL.index(word[0]) + MARK_STEPS[mark]) % len(FULL)] + word[1:]


def measure(job):
    name, lines, ring, size, marks, backwards, own_mark = job
    text, rng = Carried(lines, marks, backwards, own_mark), random.Random(SEED)
    text.on(ring, size)
    none = [0] * (len(text.endings) + 1)
    steps = text.best()
    result = {"as written": text.left(none), "best steps": text.left(steps), "ring place, back": text.left(text.by_place(ring, 1)),
              "ring place, on": text.left(text.by_place(ring, -1))}
    others = {k: [] for k in list(result)[1:]}
    for _ in range(DEALT_RINGS):
        other = dealt_ring(ring, rng)
        text.on(other, size)
        for k, s in zip(others, (text.best(), text.by_place(other, 1), text.by_place(other, -1))):
            others[k].append(text.left(s)[0])
    return name, result, dict(zip(text.endings, steps[1:])), others


def turned_back(line, ring, size, steps, marks):
    """one line by eye: the moved sign after turning back; an empty place as its number"""
    sign_at, out = {}, []
    for s in ring:
        sign_at.setdefault(ring[s] % size, s)
    for i, w in enumerate(line):
        mark, sign, rest = cut(w, marks)
        step = steps.get(line[i - 1][-1], 0) if i else 0
        place = (ring[sign] - step) % size if sign in ring else None
        out.append(eva(mark + (sign if not step or place is None else sign_at.get(place, f"[{place}]")) + rest))
    return " ".join(out)


def main():
    rng, jobs, texts = random.Random(SEED), [], {}
    for hand in "AB":
        chosen = [(place, [one_sign(w) for w in line]) for place, line in LINES.items() if LANGUAGE[place[0]] == hand and len(line) > 1]
        places, lines = [p[0] for p, _ in chosen], [line for _, line in chosen]
        texts[hand] = lines
        for name, x in (("", lines), (", words dealt inside the page", dealt_words(places, lines, rng))):
            for marks in (("",), FRONT_MARKS):
                for backwards in (False, True):
                    if not (backwards and len(marks) > 1):
                        what = "last sign, written backwards" if backwards else "first sign" if len(marks) == 1 else "first sign after qo-/o-/y-"
                        jobs.append((f"Voynich {hand}{name}: {what}", x, VOYNICH_RING, RING_SIZE, marks, backwards, False))
            jobs.append((f"Voynich {hand}{name}: first sign after qo-/o-/y-, moved by that mark", x, VOYNICH_RING, RING_SIZE, FRONT_MARKS, False, True))
    size = sum(map(len, lines))
    for language in ("Latin", "Bavarian"):
        units = in_lines(syllables(language)[:size], lines)
        for name, x, marks in ((" syllables, no shift", units, ("",)), (" syllables with shift", written_with_shift(units, LATIN_RING, rng, False), ("",)),
                               (" syllables with shift and filler", written_with_shift(units, LATIN_RING, rng, True), ("1", ""))):
            jobs.append((language + name, x, LATIN_RING, len(FULL), marks, False, False))
        jobs.append((f"{language} syllables moved by a front mark", [[written_with_mark(w, rng) for w in line] for line in units], LATIN_RING, len(FULL), tuple(MARK_STEPS), False, True))
    with Pool() as pool:
        results = pool.map(measure, jobs, chunksize=1)
    for name, result, steps, others in results:
        print(f"\n## {name}\n  steps " + " ".join(f"{eva(e) if name.startswith('Voynich') else e}:{s}" for e, s in steps.items()))
        for k, (bits, kinds) in result.items():
            beside = f"   dealt rings {min(others[k]):.3f} to {max(others[k]):.3f}, as good or better {sum(b <= bits + 1e-9 for b in others[k])} of {DEALT_RINGS}" if k in others else ""
            print(f"  {k:17} {bits:.3f} bits a word, {kinds:5} different{beside}")
    print("\n## By eye: Voynich B, first sign turned back")
    for way in (1, -1):
        print(f" by the ring place of the ending, {'back' if way == 1 else 'on'}")
        for k in SHOWN:
            if k in LINES:
                line = [one_sign(w) for w in LINES[k]]
                print(f"  {k[0]}.{k[1]:<3} {' '.join(map(eva, line))}\n         {turned_back(line, VOYNICH_RING, RING_SIZE, {e: way * p for e, p in VOYNICH_RING.items()}, FRONT_MARKS)}")


if __name__ == "__main__":
    main()
