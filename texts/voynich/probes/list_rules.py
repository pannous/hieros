"""What do the lists of 17 and 18 entries show without any key?
1 endings: labels stand alone, so no next word can shape their ending; compared with running text
2 pieces: how much of a word is made of short pieces that close with one of the few ending signs
3 order: does entry n of one list resemble entry n of another, or do neighbours in a list resemble each other
4 rules: names in one list should differ. A rule (drop, join) that makes entries of one list equal more often than
  entries of different lists throws away something the lists need; one that does so less often is avoided by the lists"""
import random
import re
import sys
from collections import Counter, defaultdict
from difflib import SequenceMatcher
from itertools import combinations
from pathlib import Path

from voynich_corpus import tokens

LISTS = {"f67v1 rays": ("f67v1", "R"), "f100r labels": ("f100r", "L"), "f101v labels": ("f101v", "L"), "f103r paragraphs": ("f103r", "P")}
ENDINGS = "ylrn"
PIECE = re.compile(r"[^lrnmyg]*[lrnmyg]")  # up to and including the next closing sign
CLOSED_OR_REST = re.compile(r"[^lrnmy]*[lrnmy]|[^lrnmy]+$")
COVERAGE = (0.5, 0.8, 0.9)
AFTER_A = re.compile(r"a(i*[nlrm])$")
LATIN = Path(__file__).parent / "data" / "latin"
ROUNDS = 5000
MIN_LIST = 8
MIN_SIGNS = 3
SHORT_LINE = 0.7  # signs, as a share of the page's median line: room was left at the right
PAGE_ROUNDS = 1000
LAST_SIGNS = ("am", "y", "l", "r", "n")
OPENINGS = ("qo", "o", "ch")
FRONTS = ("qo", "o", "y", "d", "s")
BODY_STARTS = ("k", "t", "a", "ch", "sh", "l")
MIN_BODY = 3
L_R_STEM = re.compile(r".*[lr](y|dy|am|s)?")
SEED = 17
RULES = {
    "stop form off (y, dy, am after l, r)": lambda w: re.sub(r"(?<=[lr])(dy|y|am)$", "", w),
    "drop the last sign": lambda w: w[:-1],
    "drop final y": lambda w: re.sub("y$", "", w),
    "drop first o, y, qo": lambda w: re.sub("^(qo|o|y)", "", w),
    "join a and o": lambda w: w.replace("a", "o"),
    "join l and r": lambda w: w.replace("r", "l"),
    "join r and s": lambda w: re.sub("s(?!h)", "r", w),
    "join k and t": lambda w: w.replace("t", "k"),
    "join f and p": lambda w: w.replace("f", "p"),
    "join ch and sh": lambda w: w.replace("sh", "ch"),
    "join e-runs": lambda w: re.sub("e+", "e", w),
    "join in and iin": lambda w: re.sub("i+", "i", w),
}


def entries():
    """{(page, locus): entries in order}; an entry is one label or ray with its words run together; for paragraphs the first word"""
    lines = defaultdict(dict)
    for t in tokens():
        if t.locus == "P":
            if t.para_start:
                lines[t.folio, "P"].setdefault(t.line, t.word)
        else:
            lines[t.folio, t.locus][t.line] = lines[t.folio, t.locus].get(t.line, "") + t.word
    return {key: list(v.values()) for key, v in lines.items()}


def endings(lists):
    print("## Endings: share of y l r n, then the rest")
    running = [t.word for t in tokens() if t.locus == "P"]
    line_mid = [t.word for t in tokens() if t.locus == "P" and t.line_pos == "mid"]
    labels = [w for (_, locus), v in lists.items() if locus == "L" for w in v if len(w) >= MIN_SIGNS]
    for name, words in [("running text", running), ("running text, middle of the line", line_mid), ("all labels", labels)] + [(n, lists[k]) for n, k in LISTS.items()]:
        c = Counter(w[-1] for w in words)
        print(f"  {name} ({len(words)}): " + ", ".join(f"{e} {c[e] / len(words):.0%}" for e in ENDINGS) +
              f"; together {sum(c[e] for e in ENDINGS) / len(words):.0%}; others " + ", ".join(f"{e} {n}" for e, n in c.most_common() if e not in ENDINGS)[:60])


def pieces(lists):
    print("\n## Pieces: a word cut after every l r n m y g")
    for name, words in [("running text", [t.word for t in tokens() if t.locus == "P"])] + [(n, lists[k]) for n, k in LISTS.items()]:
        cut = [PIECE.findall(w) for w in words]
        flat = Counter(p for ps in cut for p in ps)
        print(f"  {name}: {sum(map(len, cut)) / len(cut):.2f} pieces per entry; commonest " + ", ".join(f"{p} {n}" for p, n in flat.most_common(12)))


def likeness(a, b):
    return SequenceMatcher(None, a, b, autojunk=False).ratio()


def order(lists):
    rng = random.Random(SEED)
    print("\n## Order: likeness of entry n with entry n (best shift by 0 or 1), and of neighbours inside a list, against shuffled lists")
    chosen = {n: lists[k] for n, k in LISTS.items()}
    def aligned(a, b):
        return max(sum(likeness(x, y) for x, y in zip(a[i:], b[j:])) / min(len(a) - i, len(b) - j) for i, j in ((0, 0), (0, 1), (1, 0)))
    def neighbours(a):
        return sum(likeness(x, y) for x, y in zip(a, a[1:])) / (len(a) - 1)
    rounds = ROUNDS // 5
    for (n1, a), (n2, b) in combinations(chosen.items(), 2):
        real = aligned(a, b)
        chance = [aligned(a, rng.sample(b, len(b))) for _ in range(rounds)]
        print(f"  {n1} ~ {n2}: {real:.3f}, shuffled {sum(chance) / rounds:.3f}, as large {sum(c >= real for c in chance) / rounds:.3f}")
    for n, a in chosen.items():
        real = neighbours(a)
        chance = [neighbours(rng.sample(a, len(a))) for _ in range(rounds)]
        print(f"  neighbours in {n}: {real:.3f}, shuffled {sum(chance) / rounds:.3f}, as large {sum(c >= real for c in chance) / rounds:.3f}")


def collapsing_pairs(groups, rule):
    """pairs of different entries in one list that become equal under the rule"""
    found = []
    for group in groups:
        by_form = defaultdict(set)
        for w in group:
            by_form[rule(w)].add(w)
        found += [pair for same in by_form.values() for pair in combinations(sorted(same), 2)]
    return found


def written_twice(groups, _rule=None):
    return [pair for g in groups for n, w in ((n, w) for w, n in Counter(g).items()) for pair in combinations([w] * n, 2)]


def after_a(_lists):
    print("\n## What follows the last a of a word, by place")
    places = defaultdict(Counter)
    for t in tokens():
        place = {"P": "text, line end" if t.line_pos == "last" else "text, middle of the line" if t.line_pos == "mid" else None,
                 "L": "label of one word" if t.line_pos == "only" else None}.get(t.locus)
        if place and len(t.word) >= MIN_SIGNS and (m := AFTER_A.search(t.word)):
            places[place][m.group(1)] += 1
    for place, c in places.items():
        n = sum(c.values())
        print(f"  {place} ({n}): " + ", ".join(f"a{e} {k / n:.0%}" for e, k in c.most_common(6)))


def inventory(_lists):
    print("\n## How many different pieces are there? Pieces closed by l r n m y, in running text")
    words = [t.word for t in tokens() if t.locus == "P"]
    for name, change in (("as written", lambda w: w), ("without first qo, o, y", RULES["drop first o, y, qo"]),
                         ("without first qo, o, y; f=p, e-runs and i-runs as one", lambda w: re.sub("i+", "i", re.sub("e+", "e", RULES["drop first o, y, qo"](w).replace("f", "p"))))):
        counts = Counter(piece for w in words for piece in CLOSED_OR_REST.findall(change(w)))
        total, covered, needed = sum(counts.values()), 0, {}
        for rank, (_, n) in enumerate(counts.most_common(), 1):
            covered += n
            for goal in COVERAGE:
                if goal not in needed and covered >= goal * total:
                    needed[goal] = rank
        print(f"  {name}: {len(counts)} different; " + ", ".join(f"{goal:.0%} of the text needs {rank}" for goal, rank in needed.items()) +
              "; commonest " + ", ".join(f"{piece} {n / total:.0%}" for piece, n in counts.most_common(10)))


def circle_pages(lists):
    print("\n## Pages with 5 or more paragraphs whose last paragraph opens with the word of the first")
    pages = {k[0]: v for k, v in lists.items() if k[1] == "P" and len(v) >= 5}
    everywhere = Counter(t.word for t in tokens())
    for page, v in pages.items():
        if v[0] == v[-1]:
            print(f"  {page}: {len(v)} paragraphs, {v[0]} (found {everywhere[v[0]]} times in all)")
    print(f"  of {len(pages)} pages")


def latin_endings(_lists):
    print("\n## Latin for comparison: how much the four commonest last letters cover")
    for path in sorted(LATIN.glob("*.html")):
        words = [w for w in re.findall(r"[a-z]+", re.sub(r"<[^>]*>|&\w+;", " ", path.read_text(errors="ignore")).lower()) if len(w) >= MIN_SIGNS]
        if len(words) >= 2000:
            c = Counter(w[-1] for w in words)
            print(f"  {path.name} ({len(words)}): {sum(n for _, n in c.most_common(4)) / len(words):.0%}, " + ", ".join(f"{e} {n / len(words):.0%}" for e, n in c.most_common(8)))


def rules(lists):
    rng = random.Random(SEED)
    groups = [[w for w in v if len(w) >= MIN_SIGNS] for (_, locus), v in lists.items() if locus == "L"]
    groups = [g for g in groups if len(g) >= MIN_LIST]
    pool = [w for g in groups for w in g]
    print(f"\n## Rules: {len(groups)} label lists with {len(pool)} entries; pairs in one list that become equal, against labels dealt out at random")
    dealt = []
    for _ in range(ROUNDS // 5):
        rng.shuffle(pool)
        rest = iter(pool)
        dealt.append([[next(rest) for _ in g] for g in groups])
    small = [lists[k] for n, k in LISTS.items() if "labels" in n]
    for name, rule in {"(written twice as it is)": None, **RULES}.items():
        count = written_twice if rule is None else collapsing_pairs
        real, chance = len(count(groups, rule)), [len(count(gs, rule)) for gs in dealt]
        print(f"  {name}: {real}, random {sum(chance) / len(chance):.1f}, as few {sum(c <= real for c in chance) / len(chance):.3f}, as many {sum(c >= real for c in chance) / len(chance):.3f}"
              + ("" if rule is None else "; in f100r, f101v: " + (", ".join("=".join(p) for p in collapsing_pairs(small, rule)) or "none")))



def line_ends(_lists):
    """is the ending chosen by the end of a paragraph, of any line, or by a lack of room?"""
    lines, lengths, shares = defaultdict(list), defaultdict(list), defaultdict(Counter)
    for t in tokens():
        if t.locus == "P":
            lines[t.folio, t.line].append(t)
    for (folio, _), words in lines.items():
        lengths[folio].append(sum(len(t.word) for t in words))
    for (folio, _), words in lines.items():
        usual = sorted(lengths[folio])[len(lengths[folio]) // 2]
        room = "room left" if sum(len(t.word) for t in words) < SHORT_LINE * usual else "full line"
        end = "paragraph end" if any(t.para_end for t in words) else "line end"
        places = ["first"] + ["middle"] * (len(words) - 3) + ["last but one"]
        for t, place in zip(words, places[:len(words) - 1] + [f"{end}, {room}"]):
            if stem := L_R_STEM.fullmatch(t.word):
                shares["l/r stems", place][stem[1] or "bare"] += 1
            shares["all words", place]["-am" if t.word.endswith("am") else "other"] += 1
    print("\n## Line ends and paragraph ends")
    for (group, place), count in sorted(shares.items()):
        total = sum(count.values())
        print(f"  {group}, {place} ({total}): " + "  ".join(f"{k} {n / total:.1%}" for k, n in count.most_common()))



def across_the_break(_lists):
    """does a word's ending steer the next word's opening over a line break as it does inside the line?"""
    rng = random.Random(SEED)
    pairs = {place: defaultdict(list) for place in ("inside the line", "over a drawing gap", "over the line break")}
    running = [t for t in tokens() if t.locus == "P"]
    for a, b in zip(running, running[1:]):
        if a.folio == b.folio and not (b.para_start and a.para_end):
            place = "over the line break" if a.line != b.line else "over a drawing gap" if b.after_gap else "inside the line"
            pairs[place][a.folio].append((a.word, b.word))
    print("\n## Ending and next opening; expected = same page, partners dealt out at random")
    for place, pages in pairs.items():
        for last in LAST_SIGNS:
            size = sum(a.endswith(last) for page in pages.values() for a, _ in page)
            for opening in OPENINGS:
                real = sum(a.endswith(last) and b.startswith(opening) for page in pages.values() for a, b in page)
                draws = [([b.startswith(opening) for _, b in page], sum(a.endswith(last) for a, _ in page)) for page in pages.values()]
                chance = [sum(sum(rng.sample(flags, k)) for flags, k in draws) for _ in range(PAGE_ROUNDS)]
                rarer = sum(c <= real for c in chance) / PAGE_ROUNDS
                print(f"  {place}, -{last} ({size}) -> {opening}: {real / size:.1%}, expected {sum(chance) / PAGE_ROUNDS / size:.1%}, as low {rarer:.3f}")



def fresh_starts(_lists):
    """what stands in front of the same body inside a stretch of writing, after a drawing gap and at a line start"""
    shares = defaultdict(Counter)
    for t in tokens():
        if t.locus != "P" or t.para_start and t.line_pos in ("first", "only"):
            continue
        place = "after a gap" if t.after_gap else "line start" if t.line_pos in ("first", "only") else "inside"
        front = next((f for f in FRONTS if t.word.startswith(f) and t.word[len(f):].startswith(BODY_STARTS)), "")
        body = t.word[len(front):]
        start = next((b for b in BODY_STARTS if body.startswith(b)), None)
        if start and len(body) >= MIN_BODY:
            shares[start, place][front or "bare"] += 1
    print("\n## The sign in front of the same body, by place (first lines of paragraphs left out at their start)")
    for (start, place), count in sorted(shares.items()):
        total = sum(count.values())
        print(f"  {start}..., {place} ({total}): " + "  ".join(f"{f} {count[f] / total:.0%}" for f in ("bare",) + FRONTS))


def main():
    lists = entries()
    for name, key in LISTS.items():
        print(f"{name} ({len(lists[key])}): " + " ".join(lists[key]))
    print()
    for part in (endings, after_a, pieces, inventory, order, circle_pages, rules, line_ends, across_the_break, fresh_starts, latin_endings):
        part(lists)


if __name__ == "__main__":
    sys.exit(main())
