"""What chooses a stem's ending? Stems kal dal al chol tal tol ol ar or (with or without qo-/o-) take no ending, y, dy,
am or s. If the next word's opening decides, the ending is a joining rule like the prefix and the key can drop it; if
only the place (line end, label) decides, it is a form of writing; if neither, it carries meaning and needs a sound.
Measure: mutual information between the ending and each feature, net of shuffling the endings inside the same
(page, stem) group; for the section, inside the same stem only (the page would fix the section). Places split into
line start, middle, before a drawing gap, line end, paragraph end and label: if the ending marks a spoken stop, gap
and paragraph end look like line ends; if it is a layout habit at the page edge, the gap looks like the middle.
Then each stem alone, and every word whose body ends in l or r (partner)."""
import math
import random
from collections import Counter, defaultdict

from voynich_corpus import split_prefix, tokens

STEMS = ("kal", "dal", "al", "chol", "tal", "tol", "ol", "ar", "or")
ENDINGS = ("y", "dy", "am", "s")  # tried longest first; bare = no ending
BARE = "-"
ROUNDS = 200
SEED = 17
PLACES = ("first", "mid", "gap", "last", "para end", "label")
MIN_STEM_TOKENS = 40
JOIN_BODIES = ("che", "qoke", "okee", "she", "oke")  # partner: bodies whose ending may be a joining form
MIN_BODY_TOKENS = 30


def named_stem(stem):
    return stem in STEMS


def any_l_r_stem(stem):
    return len(stem) >= 2 and stem[-1] in "lr"


def split_ending(body, is_stem=named_stem):
    for ending in sorted(ENDINGS, key=len, reverse=True):
        if body.endswith(ending) and is_stem(body[:-len(ending)]):
            return body[:-len(ending)], ending
    return (body, BARE) if is_stem(body) else None


def place_of(t, following, same_line):
    if t.locus == "L":
        return "label"
    if t.locus != "P":
        return None
    if t.line_pos in ("last", "only"):
        return "para end" if t.para_end else "last"
    if same_line and following.after_gap:
        return "gap"
    return t.line_pos


def rows(is_stem=named_stem):
    """dict per stem token: page, section, stem, ending, place, next opening (None when no next word on the line)"""
    all_tokens = list(tokens())
    out = []
    for i, t in enumerate(all_tokens):
        if not (split := split_ending(split_prefix(t.word)[1], is_stem)):
            continue
        following = all_tokens[i + 1] if i + 1 < len(all_tokens) else None
        same_line = following is not None and (following.folio, following.line) == (t.folio, t.line)
        if (place := place_of(t, following, same_line)) is None:
            continue
        nxt = None
        if same_line and not following.after_gap and t.locus == "P":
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


def table(title, data, feature, columns, endings=(BARE,) + ENDINGS):
    print(f"\n{title} (share of each ending by {feature})")
    counts = defaultdict(Counter)
    for row in data:
        counts[row[feature]][row["ending"]] += 1
    for value in columns:
        total = sum(counts[value].values())
        if total:
            print(f"  {str(value):8} {total:5}  " + "  ".join(f"{e} {counts[value][e] / total:4.0%}" for e in endings))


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
    table("Place", data, "place", PLACES)
    commonest = [v for v, _ in Counter(r["next"] for r in running).most_common(8)]
    table("Opening of the next word", running, "next", commonest)
    table("Section", data, "section", sorted({r["section"] for r in data}))
    for stem_name in STEMS:
        table(f"Stem {stem_name}", [r for r in data if r["stem"] == stem_name], "place", PLACES)
    broad = rows(any_l_r_stem)
    print(f"\n\nEvery word whose body ends in l or r (+ ending): {len(broad)} tokens, "
          f"{len({r['stem'] for r in broad})} stems; endings {Counter(r['ending'] for r in broad).most_common()}")
    test("place", broad, "place", page_stem, rng)
    test("opening of the next word", [r for r in broad if r["next"] is not None], "next", page_stem, rng)
    table("Place, all l/r stems", broad, "place", PLACES)
    common = [st for st, c in Counter(r["stem"] for r in broad).most_common() if c >= MIN_STEM_TOKENS and st not in STEMS][:10]
    for stem_name in common:
        table(f"Stem {stem_name}", [r for r in broad if r["stem"] == stem_name], "place", PLACES)
    joining_form(rng)


def ending_class(word):
    return "y" if word.endswith("y") else "n/r/l" if word[-1:] in ("n", "r", "l") else None


def join_rows():
    """per running-text word ending in y or n/r/l: page, body, ending class, previous word's ending class, line
    place, and the next word's opening (gallows / bench / other, front mark taken off)"""
    from codebook_numbers import front  # imported here: these modules import much of the probe set
    from ending_or_class import body, opening
    lines = defaultdict(list)
    for t in tokens():
        if t.locus == "P":
            lines[(t.folio, t.line)].append(t.word)
    out = []
    for (page, _), words in lines.items():
        for i, word in enumerate(words):
            if not (ending := ending_class(word)):
                continue
            nxt = words[i + 1] if i + 1 < len(words) else None
            out.append({"page": page, "body": body(word), "ending": ending,
                        "before": (ending_class(words[i - 1]) or "other") if i else "line start",
                        "place": "first" if i == 0 else "last" if nxt is None else "mid",
                        "next": opening(nxt[len(front(nxt)):]) if nxt else None})
    return out


def joining_form(rng):
    """Partner: does a body's ending follow the next word's opening more than the word before and the line place?
    If so, -y against -n/-r/-l is partly a joining form (spelling), not grammar."""
    data = join_rows()
    common = {b for b, c in Counter(r["body"] for r in data).items() if c >= MIN_BODY_TOKENS}
    page_body = lambda row: (row["page"], row["body"])
    print("\n\nIs the ending a joining form? Net bits the ending (y against n/r/l) shares, shuffled within page + body")
    for title, rows_ in [(f"all bodies with {MIN_BODY_TOKENS}+ words", [r for r in data if r["body"] in common])] + \
            [(f"body {b}", [r for r in data if r["body"] == b]) for b in dict.fromkeys(JOIN_BODIES)]:
        mid = [r for r in rows_ if r["place"] == "mid"]
        print(f" {title}:")
        test("next word's opening (mid-line)", mid, "next", page_body, rng)
        test("ending of the word before (mid-line)", mid, "before", page_body, rng)
        test("line place", rows_, "place", page_body, rng)
        table("ending by next opening", mid, "next", ("gallows", "bench", "other"), ("y", "n/r/l"))


if __name__ == "__main__":
    main()
