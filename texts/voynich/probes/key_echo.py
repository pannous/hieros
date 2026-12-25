#!/usr/bin/env python3
"""Does a key variant speak back? The test that gave q its ring place 17: ring place 17 is followed by place 1 (o),
and in the text q is followed by o 97 % of the time. Here for every ring variant:
1. which steps of the ring (sign → next sign) the text repeats inside words (share of the sign's followers);
2. for every sign the ring places its usual followers and forerunners point to: a sign followed by X belongs on the
   place before X, a sign preceded by X on the place after X;
3. the key page itself (f57v rings and labels, f67v1 rim labels and rays) read with each variant, own line (no shift)
   and line before (Isidore's shift), for reading by eye only (user rule: no scores on substitution output).
usage: key_echo.py            1 and 2
       key_echo.py --read     3"""
import re
import sys
from collections import Counter, defaultdict

from eyeball_lists import LISTS, glyphs, lines
from voynich_corpus import tokens

RING_17 = ["o", "l", "d", "r", "v", "x", "k", "m", "fp", "@169;", "t", "r", "@170;", "@171;", "y", "c", "@172;"]
LATIN_17 = "ABCDEFGILMNOPRSTU"
VARIANTS = {  # name: (ring places, letters, homes of the signs that have no ring place)
    "17, homes as noted": (RING_17, LATIN_17, {"a": 1, "s": 12, "i": 14, "n": 14, "e": 16, "h": 16, "q": 17}),
    "18, @171 split into i n": (RING_17[:13] + ["i", "n"] + RING_17[14:], "+" + LATIN_17,
                                {"a": 1, "s": 13, "e": 17, "h": 17, "q": 18}),
    "18, f and p apart": (RING_17[:8] + ["f", "p"] + RING_17[9:], "ABCDEFGHILMNOPRSTU",
                          {"a": 1, "s": 13, "i": 15, "n": 15, "e": 17, "h": 17, "q": 18}),
    "17, echo homes": (RING_17, LATIN_17, {"a": 1, "s": 17, "i": 14, "n": 14, "e": 2, "h": 14, "q": 17}),
}
SHIFTS = {"own line": 0, "line before": 1}
SIGN = re.compile(r"@\d+;|[cs]h|.")
PEN_GROUPS = [(r"e+", "e"), (r"i+n?", "n")]  # eee and iin count as one sign
TOP = 3
MIN_SHARE = 5  # percent of a sign's followers that counts as an echo
MIN_COUNT = 300  # signs rarer than this inside words are left out of part 2


def neighbours():
    after, before = defaultdict(Counter), defaultdict(Counter)
    for t in tokens():
        signs = SIGN.findall(t.word)
        for a, b in zip(signs, signs[1:]):
            after[a][b] += 1
            before[b][a] += 1
    return after, before


def share(counter, sign):
    return 100 * counter[sign] / max(1, sum(counter.values()))


def places_of(ring):
    found = defaultdict(list)
    for place, signs in enumerate(ring, 1):
        for sign in [signs] if signs.startswith("@") or len(signs) == 1 else signs:
            found[sign].append(place)
    return found


def ring_steps(ring, after):
    """the text's share of each ring step; ch stands for c, as on the ring"""
    for place, signs in enumerate(ring, 1):
        following = ring[place % len(ring)]
        for sign in [signs] if signs.startswith("@") or len(signs) == 1 else signs:
            text_sign = "ch" if sign == "c" else sign
            nxt = [("ch" if s == "c" else s) for s in ([following] if following.startswith("@") or len(following) == 1 else following)]
            rate = sum(share(after[text_sign], s) for s in nxt)
            mark = "  ← echo" if rate >= MIN_SHARE else ""
            print(f"  {place:2} {sign:6}→ {following:6} {rate:5.1f} %{mark}")


def pointed_places(ring, after, before):
    places = places_of(ring)
    places["ch"] = places["c"]
    size = len(ring)
    common = [s for s in set(after) | set(before) if sum(after[s].values()) + sum(before[s].values()) >= MIN_COUNT]
    for sign in sorted(common, key=lambda s: -sum(after[s].values())):
        votes = Counter()
        for follower, _ in after[sign].most_common(TOP):
            for p in places.get(follower, []):
                votes[(p - 2) % size + 1] += share(after[sign], follower)
        for forerunner, _ in before[sign].most_common(TOP):
            for p in places.get(forerunner, []):
                votes[p % size + 1] += share(before[sign], forerunner)
        own = ",".join(map(str, places.get(sign, []))) or "-"
        best = " ".join(f"{p}:{ring[p - 1]}({v:.0f})" for p, v in votes.most_common(3))
        print(f"  {sign:6} ring place {own:6} points to {best}")


def letter_table(ring, letters, homes, shift):
    table = {}
    for place, signs in enumerate(ring, 1):
        for sign in [signs] if signs.startswith("@") or len(signs) == 1 else signs:
            table.setdefault(sign, letters[(place - 1 - shift) % len(letters)])
    for sign, place in homes.items():
        table.setdefault(sign, letters[(place - 1 - shift) % len(letters)])
    table["ch"] = table["sh"] = table["c"]
    return table


def spell(word, table):
    for group, sign in PEN_GROUPS:
        word = re.sub(group, sign, word)
    return "".join(table.get(s, "?") for s in SIGN.findall(word))


def read():
    for name, (ring, letters, homes) in VARIANTS.items():
        for shift_name, shift in SHIFTS.items():
            table = letter_table(ring, letters, homes, shift)
            print(f"\n## {name}, {shift_name}")
            for title, folio, numbers in LISTS:
                print(f"# {title}")
                for number, locus, words in lines(folio, numbers):
                    if len(words) <= 40:
                        print(f"{number:3} {' '.join(spell(w, table) for w in words):50} {' '.join(words)}")


def main():
    if "--read" in sys.argv:
        return read()
    after, before = neighbours()
    for name, (ring, _, _) in VARIANTS.items():
        if "echo" in name:
            continue
        print(f"\n## {name}\n# ring steps the text repeats (share of the sign's followers)")
        ring_steps(ring, after)
        print("# places pointed to by followers (place before) and forerunners (place after), weight = share %")
        pointed_places(ring, after, before)


if __name__ == "__main__":
    main()
