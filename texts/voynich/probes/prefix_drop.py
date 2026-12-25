"""Can the word-start qo- / o- / y- be dropped? If the prefix is only a mark chosen by the word before (its ending), then
once the previous ending and the page are fixed, the prefix must not know anything about the rest of its own word.
Measure: mutual information between prefix and a feature of the body, against shuffles of the prefix inside each
(page, previous ending) group. Excess 0 = prefix is free given the ending; large = the prefix belongs to the word.
Also answers the partner's question: does qo- still go with in against iin once the previous ending is fixed?"""
import math
import random
import re
from collections import Counter, defaultdict

from voynich_corpus import split_prefix, tokens

UNIT = re.compile(r"ch|sh|e+|i+n|i+|.")
OPEN_STEM = re.compile(r"^[ktpfcsdlr].")  # stems that may carry a prefix: the only words where the choice exists
NONE = "-"
ROUNDS = 300
SEED = 17
TOP_BODIES = 60
OTHER = "other"


def ending(word):
    return UNIT.findall(word)[-1]


def rows():
    """(page, previous ending, prefix, body) for paragraph words that follow a word on the same line without a gap"""
    out, previous = [], None
    for t in tokens():
        if t.locus != "P" or t.line_pos in ("first", "only") or t.after_gap:
            previous = t
            continue
        prefix, body = split_prefix(t.word)
        if OPEN_STEM.match(body) and previous is not None:
            out.append((t.folio, ending(previous.word), prefix or NONE, body))
        previous = t
    return out


def mutual_information(pairs):
    joint = Counter(pairs)
    left, right = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    n = len(pairs)
    return sum(c / n * math.log2(c * n / (left[a] * right[b])) for (a, b), c in joint.items())


def shuffled_prefixes(data, strata, rng):
    groups = defaultdict(list)
    for i, row in enumerate(data):
        groups[strata(row)].append(i)
    prefixes = [row[2] for row in data]
    for members in groups.values():
        values = [prefixes[i] for i in members]
        rng.shuffle(values)
        for i, v in zip(members, values):
            prefixes[i] = v
    return prefixes


def test(name, data, feature, strata, rng):
    values = [feature(row) for row in data]
    real = mutual_information(list(zip((row[2] for row in data), values)))
    nulls = [mutual_information(list(zip(shuffled_prefixes(data, strata, rng), values))) for _ in range(ROUNDS)]
    mean = sum(nulls) / ROUNDS
    above = sum(v >= real for v in nulls) / ROUNDS
    print(f"  {name:34} real {real:.4f}  chance {mean:.4f}  excess {real - mean:+.4f} bits  shuffles >= real {above:.1%}")


def body_features(data):
    common = {b for b, _ in Counter(row[3] for row in data).most_common(TOP_BODIES)}
    return {
        "body (top words)": lambda row: row[3] if row[3] in common else OTHER,
        "body first sign": lambda row: UNIT.findall(row[3])[0],
        "body last sign": lambda row: ending(row[3]),
        "body length in signs": lambda row: min(len(UNIT.findall(row[3])), 6),
    }


def rest_feature(data):
    common = {b for b, _ in Counter(row[3][1:] for row in data).most_common(TOP_BODIES)}
    return lambda row: row[3][1:] if row[3][1:] in common else OTHER


def in_iin_table(data):
    print("\nqo-/o-/y-/none against the run at the end (in / iin / iiin), only words ending in a run, by previous ending")
    runs = [row for row in data if re.search(r"i+n$", row[3])]
    by_previous = defaultdict(Counter)
    for _, previous, prefix, body in runs:
        by_previous[previous][(prefix, re.search(r"i+n$", body).group())] += 1
    for previous, counts in sorted(by_previous.items(), key=lambda kv: -sum(kv[1].values()))[:6]:
        cells = []
        for prefix in ("qo", "o", "y", NONE):
            total = sum(c for (p, _), c in counts.items() if p == prefix)
            share = counts[(prefix, "in")] / total if total else float("nan")
            cells.append(f"{prefix:>3}: in {share:4.0%} of {total:4}")
        print(f"  after -{previous:4} " + "   ".join(cells))
    return runs


def main():
    rng = random.Random(SEED)
    data = rows()
    print(f"{len(data)} words that could carry a prefix; prefixes {Counter(r[2] for r in data).most_common()}\n")
    page = lambda row: row[0]
    page_previous = lambda row: (row[0], row[1])
    print("Does the previous ending pick the prefix? (shuffled inside pages)")
    test("previous ending", data, lambda row: row[1], page, rng)
    for title, strata in (("inside pages only", page), ("previous ending and page fixed", page_previous)):
        print(f"\nDoes the prefix know its own word? (shuffled {title})")
        for name, feature in body_features(data).items():
            test(name, data, feature, strata, rng)
    gallows = [row for row in data if row[3][0] in "kt"]
    print(f"\nOnly bodies starting with k or t, where qo-/o-/y-/none all occur ({len(gallows)} words);"
          " shuffled with previous ending and page fixed")
    for name, feature in {**body_features(gallows), "body after the gallows (top)": rest_feature(gallows)}.items():
        test(name, gallows, feature, page_previous, rng)
    runs = in_iin_table(data)
    print("\nin vs iin, previous ending and page fixed:")
    test("run length in/iin", runs, lambda row: re.search(r"i+n$", row[3]).group(), page_previous, rng)


if __name__ == "__main__":
    main()
