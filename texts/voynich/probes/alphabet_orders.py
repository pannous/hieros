#!/usr/bin/env python3
"""The order the text itself would like for the ring (ring_turns.py) against other alphabets (user 2026-12-26: which alphabet shows a similar permutation?)
1. How solid is that order: pages drawn again, best order each time; which sign comes before which.
2. The ring signs get their letters (17 Latin or 17 Greek ones, o = first letter or l = first letter, the shift by one). Then the signs are put in
   the order of every other alphabet, and the text is asked how cheap that wheel is, beside rings dealt at random; also without o/a, the sign that
   carried the first match. 
3. The best one, Latin letters in Greek order, only moves two signs: d = C to the place of Kappa and k = G to that of Gamma. How often do two
   other moved signs, or the same two moved elsewhere, make the wheel as cheap?
usage: PYTHONPATH=. python3 alphabet_orders.py > alphabet_orders.out"""
import random
from collections import Counter

import numpy as np

from letter_per_word import LANGUAGE
from ring_turns import PLACES, READINGS, best_order, cost, places, share_as_low, table
from spell_key_without_x import LINES

REDRAWN, SEED, CLEAR = 60, 1, .9
READING = "e left out, -iin at 14"
SIGNS = {1: "o", 2: "l", 3: "d", 4: "r", 7: "k", 8: "m", 9: "f", 11: "t", 12: "s", 15: "y", 16: "c", 17: "q"}
VALUES = {"Latin": "abcdefgilmnoprstv", "Greek": "abgdezicmlnoprstf".replace("ml", "lm")}  # Isidore's 17, Greek letters by sound, c = kappa
# the letters of the two lists in the order of each alphabet, by sound: c = k/q, v = u/w, f = ph or the old waw, e = h where there is no e, o = ʿayin
ALPHABETS = {
    "Latin": "abcdefgilmnoprstvz", "Greek": "abgdezicl mnoprstvf", "Hebrew, Syriac (s = samekh)": "abgdefvziclmnsoprt", "Hebrew (s = shin)": "abgdefvziclmnoprst",
    "Arabic, east": "abtgdrzsofpclmnevi", "Arabic, west": "abtgdrzclmnofpsevi", "Old Uyghur": "abgvfzeicdlmnsoprt", "Cyrillic": "abvgdezicmlnoprstf".replace("ml", "lm"),
    "Gothic": "abgdezicl mnvprstfo", "Armenian": "abgdezilcmnopsvtrf", "Georgian": "abgdevziclmnoprstf", "Runes, old": "fvarcgniepzstbmlod".replace("iepz", "ipz").replace("tbm", "tbem"),
    "Ogham": "blfvsndtcmgpzraoei", "Ethiopic": "elmrscbtnavoziDgpf".replace("D", "d"), "South Arabian": "elmcvrbtsnpfaogdzi", "Indian": "aiveocgztdnpfbmrls",
    "Tibetan": "cgtdnpfbmvzrlsaieo", "Chinese initials": "cgtdnpbmfvszaoeilr", "Latin, vowels first": "aeiovbcdfglmnprstz"}


def wheel_from(order, used):
    wheel = sorted(used, key=lambda i: order[i])
    at = wheel.index(0)
    return [SIGNS[i + 1] for i in wheel[at:] + wheel[:at]]


def steps_of(lines):
    inside = [p for line in lines for w in line for p in zip(w, w[1:])]
    across = [(a[-1], b[0]) for line in lines for a, b in zip(line, line[1:]) if a and b]
    out = table(inside + across)
    seen = np.zeros(PLACES, bool)
    seen[[i - 1 for i in SIGNS]] = True
    return out * seen[:, None] * seen[None, :]


GREEK_ORDER = "o l k r m d f t s y c q".split()  # Latin letters, o = A, in Greek order


def moved_signs(steps):
    """cost of a wheel written as a list of signs, and the share of two-sign moves away from the ring that are as cheap as the Greek order"""
    place = {sign: i - 1 for i, sign in SIGNS.items()}

    def wheel_cost(wheel):
        order = np.arange(PLACES)
        order[[place[sign] for sign in wheel]] = sorted(place.values())
        return cost(steps, order)

    def moves(a, b):
        rest = [x for x in SIGNS.values() if x not in (a, b)]
        for i in range(1, len(rest) + 1):
            one = rest[:i] + [a] + rest[i:]
            for j in range(1, len(one) + 1):
                yield one[:j] + [b] + one[j:]
    ring, greek = wheel_cost(list(SIGNS.values())), wheel_cost(GREEK_ORDER)
    print(f"  Latin letters in Greek order {greek:.3f}, ring {ring:.3f}")
    print(f"    only d behind m: {wheel_cost('o l r k m d f t s y c q'.split()):.3f}; only k before r: {wheel_cost('o l d k r m f t s y c q'.split()):.3f}")
    same = [wheel_cost(w) for w in moves("d", "k")]
    names = list(SIGNS.values())[1:]
    other = [wheel_cost(w) for i, a in enumerate(names) for b in names[i + 1:] for w in moves(a, b)]
    for name, costs in (("d and k put anywhere", same), ("any two signs put anywhere", other)):
        print(f"    {name}: as cheap in {sum(c <= greek + 1e-12 for c in costs) / len(costs):.0%} of {len(costs)}")


def main():
    rng = random.Random(SEED)
    used = [i - 1 for i in SIGNS]
    for currier in "AB":
        pages = {}
        for (folio, _), line in LINES.items():
            if LANGUAGE[folio] == currier:
                pages.setdefault(folio, []).append([places(w, READINGS[READING]) for w in line])
        whole = steps_of([line for page in pages.values() for line in page])
        low, order = best_order(whole, rng)
        ring = cost(whole, np.arange(PLACES))
        print(f"\n## Currier {currier}: f57v ring {ring:.3f} of a turn a step, best order {low:.3f}: {' '.join(wheel_from(order, used))}")
        wheels = []
        for _ in range(REDRAWN):
            drawn = [line for f in rng.choices(list(pages), k=len(pages)) for line in pages[f]]
            wheels.append(wheel_from(best_order(steps_of(drawn), rng)[1], used))
        print("  pages drawn again, commonest orders: " + "; ".join(f"{w} ({n})" for w, n in Counter(map(" ".join, wheels)).most_common(4)) + f"; {len(set(map(tuple, wheels)))} different in {REDRAWN}")
        for sign in list(SIGNS.values())[1:]:
            spots = [w.index(sign) + 1 for w in wheels]
            print(f"    {sign}: ring spot {list(SIGNS.values()).index(sign) + 1:2}, own order: middle {int(np.median(spots)):2}, from {min(spots)} to {max(spots)}")
        names = list(SIGNS.values())
        clear = [(a, b) for i, a in enumerate(names) for b in names[i + 1:] if a != "o" and sum(w.index(a) > w.index(b) for w in wheels) >= CLEAR * REDRAWN]
        print(f"  pairs surely the other way round than on the ring: {' '.join(f'{b}<{a}' for a, b in clear) or '-'}")
        moved_signs(whole)
        results = []
        for values, letters in VALUES.items():
            for first in ("o", "l"):
                letter_at = {i: letters[(i - (first == "l")) % PLACES] for i in range(PLACES)}
                for name, alphabet in ALPHABETS.items():
                    alphabet = alphabet.replace(" ", "")
                    missing = set(letters) - set(alphabet)
                    if missing:
                        print("  letters missing:", name, missing)
                        continue
                    ranks = {i: r for r, i in enumerate(sorted(range(PLACES), key=lambda i: alphabet.index(letter_at[i])))}
                    for direction in (1, -1):
                        moved = np.zeros_like(whole)
                        for i in range(PLACES):
                            for j in range(PLACES):
                                moved[ranks[i], ranks[j]] = whole[i, j]
                        moved = moved if direction == 1 else moved.T
                        here, chance = share_as_low(moved, rng)
                        without = share_as_low(moved, rng, [ranks[0]])
                        order = [SIGNS[i + 1] for i in sorted(used, key=lambda i: ranks[i] * direction)]
                        at = order.index("o")
                        results.append((chance, here, without[1], f"{name}{' backwards' if direction < 0 else ''}, letters {values}, {first} = A", " ".join(order[at:] + order[:at])))
        results.sort()
        print(f"  {len(results)} orders tried, so about {len(results) / 100:.0f} should be under 1 % by luck. Best ten (share of dealt rings as cheap; the same without o/a):")
        for chance, here, without, name, order in results[:10]:
            print(f"    {chance:6.1%}  {here:.3f}  without o {without:4.0%}  {name:52} {order}")
        print("  best without o/a: " + "; ".join(f"{r[3]} {r[2]:.1%}" for r in sorted(results, key=lambda r: r[2])[:4]))


if __name__ == "__main__":
    main()
