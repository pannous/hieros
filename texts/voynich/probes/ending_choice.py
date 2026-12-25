"""What chooses a stem's ending? Stems kal dal al chol tal tol ol ar or (with or without qo-/o-) take no ending, y, dy,
am or s. If the next word's opening decides, the ending is a joining rule like the prefix and the key can drop it; if
only the place (line end, label) decides, it is a form of writing; if neither, it carries meaning and needs a sound.
Measure: mutual information between the ending and each feature, net of shuffling the endings inside the same
(page, stem) group; for the section, inside the same stem only (the page would fix the section)."""
import math
import random
from collections import Counter, defaultdict

from voynich_corpus import split_prefix, tokens

STEMS = ("kal", "dal", "al", "chol", "tal", "tol", "ol", "ar", "or")
ENDINGS = ("y", "dy", "am", "s")  # tried longest first; bare = no ending
BARE = "-"
ROUNDS = 200
SEED = 17


def split_ending(body):
    for ending in sorted(ENDINGS, key=len, reverse=True):
        if body.endswith(ending) and body[:-len(ending)] in STEMS:
            return body[:-len(ending)], ending
    return (body, BARE) if body in STEMS else None


def rows():
    """dict per stem token: page, section, stem, ending, place, next opening (None when no next word on the line)"""
    all_tokens = list(tokens())
    out = []
    for i, t in enumerate(all_tokens):
        if not (split := split_ending(split_prefix(t.word)[1])):
            continue
        following = all_tokens[i + 1] if i + 1 < len(all_tokens) else None
        same_line = (following is not None and (following.folio, following.line) == (t.folio, t.line)
                     and not following.after_gap)
        place = "label" if t.locus == "L" else t.line_pos if t.locus == "P" else None
        if place is None:
            continue
        nxt = None
        if same_line and t.locus == "P":
            prefix, body = split_prefix(following.word)
            nxt = prefix or (body[:2] if body[:2] in ("ch", "sh") else body[:1])
        out.append({"page": t.folio, "section": t.I, "stem": split[0], "ending": split[1], "place": place, "next": nxt})
    return out


def mutual_information(pairs):
    joint = Counter(pairs)
    left, right = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    n = len(pairs)
    return sum(c / n * math.log2(c * n / (left[a] * right[b])) for (a, b), c in joint.items())


def shuffled(data, strata, rng):
    groups = defaultdict(list)
    for i, row in enumerate(data):
        groups[strata(row)].append(i)
    endings = [row["ending"] for row in data]
    for members in groups.values():
        values = [endings[i] for i in members]
        rng.shuffle(values)
        for i, v in zip(members, values):
            endings[i] = v
    return endings


def test(name, data, feature, strata, rng):
    values = [row[feature] for row in data]
    real = mutual_information(list(zip((row["ending"] for row in data), values)))
    nulls = [mutual_information(list(zip(shuffled(data, strata, rng), values))) for _ in range(ROUNDS)]
    chance = sum(nulls) / ROUNDS
    above = sum(v >= real for v in nulls) / ROUNDS
    print(f"  {name:38} {len(data):5} words  real {real:.4f}  chance {chance:.4f}  net {real - chance:+.4f} bits  shuffles >= real {above:.1%}")


def table(title, data, feature, columns):
    print(f"\n{title} (share of each ending by {feature})")
    counts = defaultdict(Counter)
    for row in data:
        counts[row[feature]][row["ending"]] += 1
    for value in columns:
        total = sum(counts[value].values())
        if total:
            print(f"  {str(value):8} {total:5}  " + "  ".join(f"{e} {counts[value][e] / total:4.0%}" for e in (BARE,) + ENDINGS))


def main():
    rng = random.Random(SEED)
    data = rows()
    page_stem = lambda row: (row["page"], row["stem"])
    stem = lambda row: row["stem"]
    print(f"{len(data)} stem tokens; endings {Counter(r['ending'] for r in data).most_common()}\n")
    print("Net bits the ending shares with each feature")
    running = [r for r in data if r["next"] is not None]
    test("opening of the next word", running, "next", page_stem, rng)
    test("place (line start/mid/end, label)", data, "place", page_stem, rng)
    test("section (shuffled within stem only)", data, "section", stem, rng)
    mid = [r for r in running if r["place"] == "mid"]
    test("next opening, mid-line words only", mid, "next", page_stem, rng)
    table("Place", data, "place", ("first", "mid", "last", "only", "label"))
    commonest = [v for v, _ in Counter(r["next"] for r in running).most_common(8)]
    table("Opening of the next word", running, "next", commonest)
    table("Section", data, "section", sorted({r["section"] for r in data}))


if __name__ == "__main__":
    main()
