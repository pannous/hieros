#!/usr/bin/env python3
"""The inner f57v ring as numbers 1-16 beside things that come in 16: geomantic figures, 4x4 magic squares, lists.
Chance = share of shuffled rings that do at least as well. Findings: notes/theories/sixteen.md"""

import random

AIIN = None
INNER_RING = [1, 5, 2, 4, 8, AIIN, 3, 13, 16, 9, 12, 15, 2, 7, 6, 2, 4, 14]
L_PLACES = 2, 12, 15  # user's idea: the three l are 2, 10 and 11
VARIANTS = {"l = 2 three times": (2, 2, 2), "l = 2, 10, 11": (2, 10, 11), "l = 2, 11, 10": (2, 11, 10)}
SHUFFLES, SEED = 5000, 57

# rows of a figure from top: fire, air, water, earth; 1 = single dot, 2 = two dots
FIGURES = {
    "Via": "1111", "Populus": "2222", "Conjunctio": "2112", "Carcer": "1221",
    "Fortuna major": "2211", "Fortuna minor": "1122", "Acquisitio": "2121", "Amissio": "1212",
    "Laetitia": "1222", "Tristitia": "2221", "Albus": "2212", "Rubeus": "2122",
    "Puer": "1121", "Puella": "1211", "Caput": "2111", "Cauda": "1112",
}  # fmt: skip
NAMES = {rows: name for name, rows in FIGURES.items()}
WEIGHTS = {"abdah 1 2 4 8": (1, 2, 4, 8), "reversed 8 4 2 1": (8, 4, 2, 1)}
BAZDAH = (2, 7, 4, 8)
PLANETS = {
    "Moon": ("Via", "Populus"), "Mercury": ("Conjunctio", "Albus"), "Venus": ("Puella", "Amissio"),
    "Sun": ("Fortuna major", "Fortuna minor"), "Mars": ("Puer", "Rubeus"),
    "Jupiter": ("Acquisitio", "Laetitia"), "Saturn": ("Carcer", "Tristitia"), "Nodes": ("Caput", "Cauda"),
}  # fmt: skip
CIRCLE_1241 = "1121 1222 2111 2212 1211 1112 2122 2221 1122 1221 2112 2211 1111 1212 2222 2121".split()
ESTIMAVERUNT_INDI = [  # Zavattero 2019; its names set to the usual Latin ones
    "Fortuna minor", "Fortuna major", "Laetitia", "Tristitia", "Rubeus", "Albus", "Conjunctio", "Acquisitio",
    "Amissio", "Cauda", "Caput", "Puella", "Carcer", "Puer", "Populus", "Via",
]  # fmt: skip
SKINNER = [
    "Populus", "Via", "Conjunctio", "Carcer", "Fortuna major", "Fortuna minor", "Acquisitio", "Amissio",
    "Tristitia", "Laetitia", "Rubeus", "Albus", "Puella", "Puer", "Caput", "Cauda",
]  # fmt: skip
SQUARES = {
    "Agrippa = Moschopoulos I": [[4, 14, 15, 1], [9, 7, 6, 12], [5, 11, 10, 8], [16, 2, 3, 13]],
    "Dürer = Latin planet book": [[16, 3, 2, 13], [5, 10, 11, 8], [9, 6, 7, 12], [4, 15, 14, 1]],
    "Moschopoulos II": [[1, 14, 11, 8], [12, 7, 2, 13], [6, 9, 16, 3], [15, 4, 5, 10]],
}
LISTS = {
    "Cadmus (16)": "Α Β Γ Δ Ε Ι Κ Λ Μ Ν Ο Π Ρ Σ Τ Υ".split(),
    "Llull B-R": "B C D E F G H I K L M N O P Q R".split(),
    "runes": "f u þ ą r k h n i a s t b m l R".split(),
    "Visconti gods": "Jupiter Juno Pallas Venus Apollo Neptune Diana Bacchus "
    "Mercury Mars Vesta Ceres Hercules Aeolus Daphne Cupid".split(),
}


def number_to_rows(number, weights):
    return "".join("1" if number % 16 & weight else "2" for weight in weights)


def rows_to_number(rows, weights):
    return sum(w for row, w in zip(rows, weights) if row == "1") % 16 or 16


def add(first, second):
    return "".join("2" if a == b else "1" for a, b in zip(first, second))


def transpose(four):
    return ["".join(column) for column in zip(*four)]


def shield(mothers):
    chart = list(mothers) + transpose(mothers)
    for start in range(0, 14, 2):
        chart.append(add(chart[start], chart[start + 1]))
    return chart


def neighbours(sequence):
    return [(a, b) for a, b in zip(sequence, sequence[1:]) if AIIN not in (a, b)]


def singles(sequence):
    return [item for item in sequence if item is not AIIN]


def geomantic_scores(ring):
    """Best result per pattern over both row orders of the figures."""
    best = {}
    for weights in WEIGHTS.values():
        figures = [number_to_rows(n, weights) for n in singles(ring)]
        windows = [figures[i : i + 8] for i in range(len(figures) - 7)]
        charts = [(figures[i : i + 15], shield(figures[i : i + 4])) for i in range(len(figures) - 14)]
        names = [NAMES[f] for f in figures]
        pairs = list(zip(names, names[1:]))
        scores = {
            "daughters right after 4 mothers (of 4)": max(
                sum(a == b for a, b in zip(transpose(w[:4]), w[4:])) for w in windows
            ),
            "shield chart places 5-15 (of 11)": max(sum(a == b for a, b in zip(s[4:], c[4:])) for s, c in charts),
            "third figure = sum of the two before": sum(
                add(a, b) == c for a, b, c in zip(figures, figures[1:], figures[2:])
            ),
            "neighbours that are inverses": sum(add(a, b) == "1111" for a, b in zip(figures, figures[1:])),
            "neighbours turned upside down": sum(a == b[::-1] and a != b for a, b in zip(figures, figures[1:])),
            "neighbours of one planet": sum(a != b and {a, b} == set(p) for a, b in pairs for p in PLANETS.values()),
        }
        for title, order in (
            ("Estimaverunt Indi", ESTIMAVERUNT_INDI),
            ("circle of 1241", circle_names()),
            ("Skinner", SKINNER),
        ):
            scores[f"neighbours in order: {title}"] = sum(abs(order.index(a) - order.index(b)) == 1 for a, b in pairs)
        for key, value in scores.items():
            best[key] = max(best.get(key, 0), value)
    best["doubling steps x -> 2x"] = sum(b == 2 * a for a, b in neighbours(ring))
    return best


def from_zero(ring):
    return [n if n is AIIN else (n - 1) or 16 for n in ring]


def circle_names():
    return [NAMES[rows] for rows in CIRCLE_1241]


def square_scores(ring):
    scores = {}
    for title, square in SQUARES.items():
        cell = {n: (r, c) for r, row in enumerate(square) for c, n in enumerate(row)}
        distances = [sum(abs(x - y) for x, y in zip(cell[a], cell[b])) for a, b in neighbours(ring)]
        scores[f"side by side in {title}"] = distances.count(1)
    return scores


def report(title, score, ring):
    print(f"\n## {title}")
    rng, real = random.Random(SEED), score(ring)
    reached = dict.fromkeys(real, 0)
    for _ in range(SHUFFLES):
        numbers = singles(ring)
        rng.shuffle(numbers)
        shuffled = [AIIN if n is AIIN else numbers.pop() for n in ring]
        for key, value in score(shuffled).items():
            reached[key] += value >= real[key]
    for key, value in real.items():
        print(f"{value:3}  {key:52} shuffles as good: {100 * reached[key] / SHUFFLES:5.1f} %")


def print_figures(ring):
    for title, weights in WEIGHTS.items():
        rows = [None if n is AIIN else number_to_rows(n, weights) for n in ring]
        print(f"\n## Ring as figures, {title}")
        print("       " + " ".join(f"{'aiin' if n is AIIN else n:>4}" for n in ring))
        for line, element in enumerate(("fire", "air", "water", "earth")):
            print(
                f"{element:6} " + " ".join(f"{'' if r is None else {'1': ' • ', '2': '• •'}[r[line]]:>4}" for r in rows)
            )
        print("  " + ", ".join("| aiin |" if r is None else NAMES[r] for r in rows))
        missing = [f"{n} {NAMES[number_to_rows(n, weights)]}" for n in range(1, 17) if n not in ring]
        print("  missing: " + ", ".join(missing))


def check_weight_orders():
    print("## Circle order on the 1241 device, numbered by the letter weights 2 7 4 8 (bazdah), modulo 16")
    values = [rows_to_number(rows, BAZDAH) for rows in CIRCLE_1241]
    print("  " + " ".join(map(str, values)))
    print(f"  in its own place: {sum(v == i for i, v in enumerate(values, 1))} of 16")


def print_lists(ring):
    print("\n## Lists of 16 read in the order of the inner ring (by eye)")
    for title, items in LISTS.items():
        print(f"{title:14} " + " ".join("|aiin|" if n is AIIN else items[n - 1] for n in ring))


def main():
    assert sorted(rows_to_number(r, (1, 2, 4, 8)) for r in NAMES) == list(range(1, 17))
    assert all(sum(row) == 34 for s in SQUARES.values() for row in [*s, *zip(*s)])
    check_weight_orders()
    print_figures(INNER_RING)
    for title, l_values in VARIANTS.items():
        ring = INNER_RING.copy()
        for place, value in zip(L_PLACES, l_values):
            ring[place] = value
        report(f"Geomantic patterns, {title}", geomantic_scores, ring)
        report(f"The same counted from zero (1 = no single dot), {title}", geomantic_scores, from_zero(ring))
    report("Magic squares", square_scores, INNER_RING)
    print_lists(INNER_RING)


if __name__ == "__main__":
    main()
