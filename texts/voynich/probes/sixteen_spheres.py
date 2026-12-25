#!/usr/bin/env python3
"""Number rows of known Spheres of Life and Death, to compare with the inner f57v ring. Read by eye, no scores."""

from collections import defaultdict

from sixteen_cod2352 import INNER_RING, LETTERS, MAIUS, MINUS, OUTER_RING

UNREAD = None
SPHERES = {
    "Red. 1, England 10th-11th c.": "3 3 22 24 15 3 7 6 15 15 21 23 15 8 14 21 13 9 8 5 6 3 3",
    "Red. 2, England 10th-11th c.": "3 3 22 23 15 3 7 6 15 15 21 26 15 9 14 21 13 9 8 5 6 3 3",
    "Red. 3, England 10th-11th c.": "3 3 28 24 15 3 7 6 15 6 21 26 15 8 14 21 13 9 8 5 10 3 3",
    "Red. 4, England 10th-11th c.": "3 3 28 24 15 3 7 6 15 15 21 23 15 9 14 21 12 9 9 6 16 6 3",
    "Red. 5, England 10th-11th c.": "3 3 28 24 25 3 7 6 15 16 21 23 15 9 14 21 12 9 9 16 10 6 3",
    "Red. 6, England 10th-11th c.": "3 3 22 23 15 3 7 6 15 16 ? ? ? ? ? ? ? ? ? ? 6 3 3",
    "Red. 7, England 10th-11th c.": "3 3 22 24 15 3 7 6 15 6 21 26 15 8 14 21 13 9 8 5 10 3 3",
    "Large numbers, England 10th-11th c.": "900 300 100 500 250 40 400 200 1000 100 50 1000 90 40 400 500 80 60 160 5000 10000 150 1000",
    "Harley 3017 f. 58r, France 9th-10th c.": "3 3 27 24 15 3 7 6 15 15 21 23 15 9 14 21 12 9 9 6 6 6 3",
    "Digby 46 f. 107r, England c. 1375": "3 3 27 24 15 3 7 6 15 15 21 23 15 9 14 21 13 ? ? 6 6 6 3",
    "Rawlinson D. 939, England 1389": "3 3 17 14 11 3 8 6 15 15 16 23 20 9 18 21 12 9 9 5 26 6 3",
    "Cod. 2352 maius, Prague 1392/93": " ".join(map(str, MAIUS)),
    "Cod. 2352 minus, Prague 1392/93": " ".join(map(str, MINUS)),
    "Harley 5311, England 15th c.": "3 3 17 24 15 3 7 6 14 16 12 23 15 9 18 21 15 9 8 5 15 6 3",
    "Lambeth 562 f. 17v, 16th c.": "3 3 23 23 25 3 7 7 15 16 21 23 25 9 14 21 13 9 9 15 3 9 ?",
    "Fludd p. 150, printed 1624": "3 3 34 24 25 3 9 3 25 16 21 23 25 9 14 21 14 ? 9 16 13 9 ?",
}


def parse(row):
    return [UNREAD if value == "?" else int(value) for value in row.split()]


def show(name, signs, values):
    """Print one row and the signs that share a number; the sharing does not depend on how f57v signs are numbered."""
    assert len(signs) == len(values), name
    sharing = defaultdict(list)
    for sign, value in zip(signs, values):
        if value is not UNREAD:
            sharing[value].append(sign)
    print(f"## {name}")
    print("  " + " ".join(f"{sign}={'?' if value is UNREAD else value}" for sign, value in zip(signs, values)))
    print("  same number:", " | ".join(" ".join(group) for group in sharing.values() if len(group) > 1), "\n")


def main():
    for name, row in SPHERES.items():
        show(name, LETTERS, parse(row))
    show("f57v: outer sign = inner sign as number, aiin left out", OUTER_RING, INNER_RING)


if __name__ == "__main__":
    main()
