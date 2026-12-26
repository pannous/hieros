#!/usr/bin/env python3
"""Shifts that keep the fixed places: small wheels (night shift 2026-12-26, after turn_back.py).
A turn along the whole f57v ring would put signs where they never stand. So each kind of sign turns only among its own: tall signs with tall
signs, endings with endings. What says how far is the same as in turn_back.py. Turned back by the right step the words must become fewer.
All orders of a wheel are tried. Beside it: the same words dealt again in the text (the causes in the neighbours are then empty), and
Latin and Bavarian syllables whose vowels were really turned by the ending before.
usage: PYTHONPATH=. python3 small_wheels.py > small_wheels.out"""
import random
from itertools import permutations
from multiprocessing import Pool

from free_spellings import eva, in_lines, one_sign, syllables
from letter_per_word import LANGUAGE
from own_or_next import SHOWN
from spell_key_without_x import LINES
from turn_back import CAUSES, LATIN_RING, Shifted

SEED = 1
WHEELS = {"tall signs": "ktpf", "tall signs in benches": "TKPF", "k t": "kt", "benches": "CS", "l r n m": "lrnm", "l r": "lr", "d s": "ds", "d s l r": "dslr", "a o": "ao", "a o y": "aoy", "a o e": "aoe", "o y": "oy", "y d": "yd", "ch sh d": "CSd", "ch sh k t": "CSkt"}
VOWELS = "AEIOU"


def orders(wheel):
    return [wheel[0] + "".join(p) for p in permutations(wheel[1:])]


def saved(job):
    name, lines, cause, wheel_name, wheel = job
    best = (0, wheel, {}, 0, 0)
    for order in orders(wheel):
        text = Shifted(lines, cause, "all", {s: i for i, s in enumerate(order)}, len(order))
        steps = text.best()
        before, after = text.left([0] * len(steps)), text.left(steps)
        best = max(best, (before[0] - after[0], order, dict(zip(text.causes, steps[1:])), before[1], after[1]), key=lambda b: b[0])
    return name, cause, wheel_name, best


def dealt(lines, rng):
    words = [w for line in lines for w in line]
    rng.shuffle(words)
    return in_lines(words, lines)


def vowels_turned(lines):
    """every vowel moved on by the last letter of the word before"""
    out = []
    for line in lines:
        row = []
        for w in line:
            step = LATIN_RING[row[-1][-1]] if row else 0
            row.append("".join(VOWELS[(VOWELS.index(x) + step) % len(VOWELS)] if x in VOWELS else x for x in w))
        out.append(row)
    return out


def main():
    rng, jobs, texts = random.Random(SEED), [], {}
    for hand in "AB":
        lines = texts[hand] = [[one_sign(w) for w in line] for place, line in LINES.items() if LANGUAGE[place[0]] == hand and len(line) > 1]
        for name, x in ((f"Voynich {hand}", lines), (f"Voynich {hand}, words dealt", dealt(lines, rng))):
            jobs += [(name, x, cause, *wheel) for cause in CAUSES if cause != "own key" for wheel in WHEELS.items()]
    size = sum(map(len, lines))
    for language in ("Latin", "Bavarian"):
        units = in_lines(syllables(language)[:size], lines)
        jobs += [(f"{language}, {what}", x, "ending of the word before", "vowels", VOWELS) for what, x in (("vowels turned", vowels_turned(units)), ("as it is", units))]
    with Pool() as pool:
        results = pool.map(saved, jobs, chunksize=1)
    for name, cause, wheel, (bits, order, steps, before, after) in sorted(results, key=lambda r: (r[0], -r[3][0])):
        if bits > 1e-6:
            print(f"{name:24} {cause:26} {wheel:22} {eva(order) if 'Voynich' in name else order:8} {before:5} → {after:5} different, saved {bits:.4f}   " + " ".join(f"{eva(c) if 'Voynich' in name else c}:{s}" for c, s in steps.items() if s))
    for name in dict.fromkeys(r[0] for r in results):
        mine = [r for r in results if r[0] == name]
        print(f"{name}: {sum(r[3][0] > 1e-6 for r in mine)} of {len(mine)} wheels and causes save anything")
    for (hand, lines) in texts.items():
        cause, _, (bits, order, steps, *_) = max((r[1:] for r in results if r[0] == f"Voynich {hand}"), key=lambda r: r[2][0])
        if bits > 1e-6:
            print(f"\n## By eye, Voynich {hand}: best wheel {eva(order)}, {cause}")
            for k in SHOWN:
                if k in LINES and LANGUAGE[k[0]] == hand:
                    line = [one_sign(w) for w in LINES[k]]
                    turned = []
                    for i in range(len(line)):
                        c, w = CAUSES[cause](line, i)
                        turned.append("".join(order[(order.index(s) - steps.get(c, 0)) % len(order)] if s in order else s for s in w))
                    print(f"  {k[0]}.{k[1]:<3} {' '.join(map(eva, line))}\n         {' '.join(map(eva, turned))}")


if __name__ == "__main__":
    main()
