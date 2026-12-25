"""Does the previous word's ending shift the whole next word, or only its start? A carried-over cipher shift moves every
letter of the next word; a joining rule (sandhi, an article that takes the colour of the next sound) touches only the
first sign or two. Measure: mutual information between the previous ending and the sign at each place of the next word,
counted from the start and from the end, net of the same with the words shuffled inside each page. Prefix qo-/o-/y-
taken off and reported apart, so the known prefix rule does not hide the rest."""
import math
import random
import re
from collections import Counter, defaultdict

from voynich_corpus import split_prefix, tokens

UNIT = re.compile(r"ch|sh|e+|i*n|i+|.")
PLACES = 4
ROUNDS = 50
SEED = 17
NONE = "-"


def rows():
    """(page, previous ending, prefix, body units) for paragraph words with a word before them on the same line"""
    out, previous = [], None
    for t in tokens():
        if t.locus == "P" and previous is not None and t.line_pos not in ("first", "only") and not t.after_gap:
            prefix, body = split_prefix(t.word)
            if units := UNIT.findall(body):
                out.append((t.folio, UNIT.findall(previous.word)[-1], prefix or NONE, units))
        previous = t
    return out


def mutual_information(pairs):
    joint = Counter(pairs)
    left, right = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    n = len(pairs)
    return sum(c / n * math.log2(c * n / (left[a] * right[b])) for (a, b), c in joint.items())


def shuffled_endings(data, rng):
    by_page = defaultdict(list)
    for i, row in enumerate(data):
        by_page[row[0]].append(i)
    endings = [row[1] for row in data]
    for members in by_page.values():
        values = [endings[i] for i in members]
        rng.shuffle(values)
        for i, v in zip(members, values):
            endings[i] = v
    return endings


def net(data, feature, rng):
    values = [feature(row) for row in data]
    real = mutual_information(list(zip((row[1] for row in data), values)))
    chance = sum(mutual_information(list(zip(shuffled_endings(data, rng), values))) for _ in range(ROUNDS)) / ROUNDS
    return real - chance


def main():
    rng = random.Random(SEED)
    data = rows()
    print(f"{len(data)} words. Net bits shared with the previous word's ending (real minus page-shuffled):\n")
    print(f"  prefix (qo/o/y/none): {net(data, lambda r: r[2], rng):+.4f}")
    for title, subset in (("all words", data), ("words with no prefix", [r for r in data if r[2] == NONE]),
                          ("words with a prefix", [r for r in data if r[2] != NONE])):
        long_enough = [r for r in subset if len(r[3]) >= PLACES]
        start = [f"{net(long_enough, lambda r, i=i: r[3][i], rng):+.4f}" for i in range(PLACES)]
        end = [f"{net(long_enough, lambda r, i=i: r[3][-1 - i], rng):+.4f}" for i in range(PLACES)]
        print(f"\n  {title} ({len(long_enough)} with >= {PLACES} signs)")
        print("    from the start, place 1..4:  " + "  ".join(start))
        print("    from the end,   place 1..4:  " + "  ".join(end))


if __name__ == "__main__":
    main()
