"""Are pieces inside a word the true unit? Cut words after l, r, m, y and n-runs (in, iin, n). If a piece inside a word
picks the opening of the next piece the way a whole word picks the opening of the next word, the same rule spans the
word space and the space is only partly real. Measure: lift P(opening | ending) / P(opening) inside words and across
word spaces, then the correlation of the log lifts cell by cell. Words that share a line share hand and topic, so the
across-space lift is taken net of the same lift with the words shuffled inside each line (mean of CONTROL_ROUNDS):
only what adjacency adds counts as the word-to-word rule."""
import math
import random
import re
from collections import Counter

from voynich_corpus import CORPUS, LINE, clean, tokens

UNIT = re.compile(r"ch|sh|e+|i*n|i+|.")
ENDS = {"l": "l", "r": "r", "m": "m", "y": "y"}
MIN_CELL = 20
SEED = 17
SHOWN = 8
CONTROL_ROUNDS = 20
JOINS = ("lk", "la", "ra", "yk", "yt")
CONTROL_JOINS = ("no", "yo", "ro")
DOUBTFUL_SPACE = re.compile(r"([a-z]+)([.,])(?=([a-z]+))")


def end_class(unit):
    return ENDS.get(unit) or ("n" if unit.endswith("n") else None)


def opening(units):
    return "qo" if units[:2] == ["q", "o"] else units[0]


def lines():
    current, key = [], None
    for t in tokens():
        if t.locus != "P":
            continue
        if (t.folio, t.line) != key:
            if current:
                yield current
            current, key = [], (t.folio, t.line)
        current.append(UNIT.findall(t.word))
    if current:
        yield current


def inside_pairs(all_lines):
    for line in all_lines:
        for units in line:
            for i, unit in enumerate(units[:-1]):
                if (cls := end_class(unit)) and i + 1 < len(units):
                    yield cls, opening(units[i + 1:])


def across_pairs(all_lines):
    for line in all_lines:
        for left, right in zip(line, line[1:]):
            if cls := end_class(left[-1]):
                yield cls, opening(right)


def lifts(pairs):
    joint, ends, opens = Counter(pairs), Counter(e for e, _ in pairs), Counter(o for _, o in pairs)
    n = len(pairs)
    return {cell: math.log2(c * n / (ends[cell[0]] * opens[cell[1]])) for cell, c in joint.items() if c >= MIN_CELL}


def correlation(a, b):
    cells = sorted(set(a) & set(b))
    xs, ys = [a[c] for c in cells], [b[c] for c in cells]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    cov = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    return cov / math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys)), cells


def divergence_by_ending(pairs):
    """bits by which each ending's next-opening distribution differs from the overall one (KL)"""
    opens = Counter(o for _, o in pairs)
    n = len(pairs)
    out = {}
    for cls in "lrmyn":
        row = Counter(o for e, o in pairs if e == cls)
        total = sum(row.values())
        out[cls] = sum(c / total * math.log2(c / total * n / opens[o]) for o, c in row.items())
    return out


def spaces_by_kind():
    """(separator, ending, opening) for neighbouring paragraph words in the raw ZL lines; ',' = doubtful space"""
    for raw in CORPUS.read_text().splitlines():
        if not (m := LINE.match(raw)) or m.group(4) != "P":
            continue
        for left, sep, right in DOUBTFUL_SPACE.findall(clean(m.group(6))):
            if cls := end_class(UNIT.findall(left)[-1]):
                yield sep, cls, opening(UNIT.findall(right))


def doubtful_spaces():
    rows = list(spaces_by_kind())
    print("\nDoubtful spaces (ZL comma) by ending and next opening: share of commas among the spaces")
    for cls in "lrmyn":
        cells = Counter((o, sep) for sep, e, o in rows if e == cls)
        opens = Counter(o for sep, e, o in rows if e == cls)
        total_comma = sum(c for (o, sep), c in cells.items() if sep == ",")
        print(f"  -{cls}: all {total_comma / sum(opens.values()):.1%} of {sum(opens.values())}; " + "  ".join(
            f"{o} {cells[(o, ',')] / n:.1%} of {n}" for o, n in opens.most_common(SHOWN)))
    for kind in (".", ","):
        pairs = [(e, o) for sep, e, o in rows if sep == kind]
        print(f"  steering with only '{kind}' spaces: " + "  ".join(
            f"-{c} {v:.3f}" for c, v in divergence_by_ending(pairs).items()) + f"  ({len(pairs)} spaces)")


def raw_spaces():
    """(left word, separator, right word) for neighbouring paragraph words in the raw ZL lines"""
    for raw in CORPUS.read_text().splitlines():
        if (m := LINE.match(raw)) and m.group(4) == "P":
            yield from DOUBTFUL_SPACE.findall(clean(m.group(6)))


def joined_words(rng):
    """Does closing the space give a word that exists elsewhere? Real neighbours against halves dealt out at random
    with the same end sign, opening sign and kind of space"""
    words = {t.word for t in tokens()}
    groups = {}
    for left, sep, right in raw_spaces():
        groups.setdefault((left[-1] + right[0], sep), []).append((left, right))
    print("\nClosing the space: share of joined forms that exist as a word elsewhere (real / halves dealt at random)")
    for join in JOINS + CONTROL_JOINS:
        cells = []
        for sep in (",", "."):
            pairs = groups.get((join, sep), [])
            if not pairs:
                continue
            real = sum(left + right in words for left, right in pairs) / len(pairs)
            rights = [r for _, r in pairs]
            dealt = sum(sum(left + r in words for (left, _), r in zip(pairs, rng.sample(rights, len(rights))))
                        for _ in range(CONTROL_ROUNDS)) / (CONTROL_ROUNDS * len(pairs))
            cells.append(f"'{sep}' {real:5.1%} / {dealt:5.1%} of {len(pairs):4}")
        print(f"  {join[0]}|{join[1]}{'  (control)' if join in CONTROL_JOINS else ''}: " + "   ".join(cells))


def show(name, pairs, lift):
    print(f"\n{name}: {len(pairs)} boundaries; strongest preferences (log2 lift, count)")
    joint = Counter(pairs)
    for cls in "lrmyn":
        row = sorted(((v, o) for (e, o), v in lift.items() if e == cls), reverse=True)[:SHOWN]
        print(f"  after -{cls}: " + "  ".join(f"{o} {v:+.2f} ({joint[(cls, o)]})" for v, o in row))


def main():
    rng = random.Random(SEED)
    all_lines = list(lines())
    inside, across = list(inside_pairs(all_lines)), list(across_pairs(all_lines))
    lift_in, lift_across = lifts(inside), lifts(across)
    control_sum = Counter()
    for _ in range(CONTROL_ROUNDS):
        shuffled = [rng.sample(line, len(line)) for line in all_lines]
        control_sum.update(lifts(list(across_pairs(shuffled))))
    lift_adjacent = {c: v - control_sum[c] / CONTROL_ROUNDS for c, v in lift_across.items() if c in control_sum}
    show("Inside words (piece → piece)", inside, lift_in)
    show("Across word spaces (word → word, same line)", across, lift_across)
    print("\nWhat follows each ending, inside vs across (share of the row)")
    for cls in "lrmyn":
        inner = Counter(o for e, o in inside if e == cls)
        outer = Counter(o for e, o in across if e == cls)
        ti, to = sum(inner.values()), sum(outer.values())
        top = [o for o, _ in (inner + outer).most_common(SHOWN)]
        print(f"  -{cls} (in {ti}, across {to}): " + "  ".join(f"{o} {inner[o] / ti:.0%}/{outer[o] / to:.0%}" for o in top))
    r, cells = correlation(lift_in, lift_across)
    r_net, net_cells = correlation(lift_in, lift_adjacent)
    print(f"\nCorrelation of log lifts, inside vs across: r = {r:+.2f} over {len(cells)} cells")
    print(f"Inside vs what adjacency adds across (net of line-shuffled words): r = {r_net:+.2f} over {len(net_cells)} cells")
    show("Across, net of line-shuffled words", across, lift_adjacent)
    real = divergence_by_ending(across)
    chance = Counter()
    for _ in range(CONTROL_ROUNDS):
        chance.update(divergence_by_ending(list(across_pairs([rng.sample(line, len(line)) for line in all_lines]))))
    print("\nHow much each word ending steers the next word's opening across the space (KL bits, real vs line-shuffled)")
    for cls in "lrmyn":
        print(f"  -{cls}: real {real[cls]:.3f}  shuffled {chance[cls] / CONTROL_ROUNDS:.3f}  net {real[cls] - chance[cls] / CONTROL_ROUNDS:+.3f}")


if __name__ == "__main__":
    main()
    doubtful_spaces()
    joined_words(random.Random(SEED))
