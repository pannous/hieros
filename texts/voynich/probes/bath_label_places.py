#!/usr/bin/env python3
"""Do the starts of the bath labels go with what they stand on (notes/theories/bath_labels.md, places judged by eye)?
The starts dar-, d-, otol-, ok- were picked after looking, so every start of 1 to 4 signs is tried in the stirred lists too,
and the best of them is compared with the best real one. Labels are dealt again over all places, or only inside their page.
usage: PYTHONPATH=. python3 bath_label_places.py   (writes bath_label_places.out)"""
import math
import random
import re
from collections import Counter, defaultdict
from pathlib import Path

from genre_patterns import glyphs
from voynich_corpus import tokens

TABLE = Path(__file__).parent.parent / "notes/theories/bath_labels.md"
PICKED = [("d", "water"), ("dar", "water"), ("otol", "water"), ("ok", "woman")]
KINDS = {"Lz": "zodiac women", "Ls": "stars", "Lf": "plants", "Lc": "jars"}
STARTS = ("o", "ok", "ot", "d", "da", "ch", "s", "y")
LEAST = 5        # labels a start needs
LONGEST = 4      # signs of a start
ROUNDS = 5000
SEED = 1
OUT = Path(__file__).with_suffix(".out")


def read_labels():
    """[(page, label, kind of place)]"""
    out, kind = [], None
    for line in TABLE.read_text(encoding="utf8").splitlines():
        if m := re.match(r"## (Falling|Pipe|Arch|Woman|Other)", line):
            kind = {"Falling": "water", "Pipe": "water", "Woman": "woman"}.get(m[1], "other")
        elif kind and (m := re.match(r"\| (f\w+)\.\d+ \| ([a-z ]+) \|", line)):
            out.append((m[1], m[2], kind))
    return out


def label_starts():
    """share of the first signs for every kind of label in the book"""
    groups, seen = defaultdict(list), set()
    for _, label, kind in read_labels():
        groups["baths, " + kind].append(label)
    for t in tokens():
        kind = KINDS.get(t.locus_type) or ("rosettes" if t.folio.startswith("fRos") and t.locus_type == "L0" else None)
        if kind and (t.folio, t.line) not in seen:
            seen.add((t.folio, t.line))
            groups[kind].append(t.word)
    lines = ["", "first signs of all labels of the book (first word of each label), percent", f"  {'':16}{'labels':>7}" + "".join(f"{s:>6}" for s in STARTS)]
    return lines + [f"  {kind:16}{len(found):7}" + "".join(f"{sum(w.startswith(s) for w in found) / len(found):6.0%}" for s in STARTS) for kind, found in groups.items()]


def chance(hits, size, good, total):
    """chance of at least so many labels of this start at this kind of place"""
    return sum(math.comb(good, k) * math.comb(total - good, size - k) for k in range(hits, min(size, good) + 1)) / math.comb(total, size)


def main():
    rng = random.Random(SEED)
    labels = read_labels()
    kinds = [kind for *_, kind in labels]
    pages = defaultdict(list)
    for i, (page, *_) in enumerate(labels):
        pages[page].append(i)
    starts = defaultdict(list)
    for i, (_, label, _) in enumerate(labels):
        for size in range(1, LONGEST + 1):
            if len(label) >= size:
                starts[label[:size]].append(i)
    starts = {s: members for s, members in starts.items() if len(members) >= LEAST}
    total, amount = len(labels), Counter(kinds)

    def table(places):
        return {(s, kind): chance(sum(places[i] == kind for i in members), len(members), amount[kind], total) for s, members in starts.items() for kind in ("water", "woman")}

    def dealt(inside):
        places = kinds[:]
        for group in (pages.values() if inside else [range(total)]):
            moved = [kinds[i] for i in group]
            rng.shuffle(moved)
            for i, kind in zip(group, moved):
                places[i] = kind
        return places

    real = table(kinds)
    stirred = {inside: [table(dealt(inside)) for _ in range(ROUNDS)] for inside in (False, True)}
    best = {inside: sorted(min(t.values()) for t in runs) for inside, runs in stirred.items()}
    out = [f"{total} labels: " + ", ".join(f"{k} {n}" for k, n in amount.items()) + f"; {len(starts)} starts tried, {ROUNDS} deals",
           "chance of a result as strong: for this start alone / for the best of all starts; labels dealt over all places, then only inside their page", ""]
    wanted = PICKED + [pair for pair in sorted(real, key=real.get)[:10] if pair not in PICKED]
    for start, kind in wanted:
        members, p = starts[start], real[start, kind]
        cells = []
        for inside in (False, True):
            alone = sum(t[start, kind] <= p + 1e-12 for t in stirred[inside]) / ROUNDS
            cells.append(f"{alone:.3f} / {sum(b <= p + 1e-12 for b in best[inside]) / ROUNDS:.3f}")
        out.append(f"  {start + '- ' + glyphs(start):14} at {kind:6} {sum(kinds[i] == kind for i in members):3} of {len(members):3}   all places {cells[0]}   inside the page {cells[1]}"
                   + ("   (picked by eye)" if (start, kind) in PICKED else ""))
    out += label_starts()
    OUT.write_text("\n".join(out) + "\n", encoding="utf8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
