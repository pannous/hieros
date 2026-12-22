"""One stem, several endings (y, ar, al, aiin, ain ...): what decides which ending is written?"""
from collections import Counter, defaultdict
import numpy as np
from voynich_corpus import tokens

ENDINGS = ["aiin", "ain", "air", "am", "ar", "al", "y", "or", "ol"]  # longest first where they overlap
MIN_STEM, SHUFFLES, SEED = 40, 100, 1
SHOWN_STEMS = "ched shed d oteod cheod chod qok ok qot ot".split()


def split(word):
    return next(((word[:-len(e)], e) for e in ENDINGS if word.endswith(e) and len(word) > len(e)), (word, None))


def records():
    lines = defaultdict(list)
    for t in tokens():
        if t.locus == "P":
            lines[t.folio, t.line, t.I + t.L].append(t.word)
    for (folio, _, part), line in lines.items():
        for i, word in enumerate(line):
            stem, ending = split(word)
            if ending:
                following, before = line[i + 1] if i + 1 < len(line) else "", line[i - 1] if i else ""
                yield {"stem": stem, "ending": ending, "section": part, "page": folio,
                       "place": "first" if not i else "last" if i + 1 == len(line) else "middle",
                       "next begins": following[:1], "next ending": split(following)[1] or "-", "before ends": before[-1:], "before ending": split(before)[1] or "-"}


def information(x, y):
    """bits that y tells about x, summed inside each stem by the caller"""
    n, joint, a, b = len(x), Counter(zip(x, y)), Counter(x), Counter(y)
    return sum(c * np.log2(c * n / (a[i] * b[j])) for (i, j), c in joint.items())


def main():
    random, rows = np.random.default_rng(SEED), list(records())
    groups = defaultdict(list)
    for r in rows:
        groups[r["stem"]].append(r)
    groups = {s: g for s, g in groups.items() if len(g) >= MIN_STEM}
    total = sum(map(len, groups.values()))
    print(f"{total} words, {len(groups)} stems\n\nWhat tells us the ending, bits per word beyond chance (inside one stem)")
    middle = {s: [r for r in g if r["place"] == "middle"] for s, g in groups.items()}
    for key in ["place", "section", "next begins", "next ending", "before ends", "before ending"]:
        use = groups if key in ("place", "section") else middle
        size = sum(map(len, use.values()))
        real = sum(information([r["ending"] for r in g], [r[key] for r in g]) for g in use.values()) / size
        # neighbours are shuffled inside a section, so that the section itself does not count
        chance = []
        for _ in range(SHUFFLES):
            bits = 0
            for g in use.values():
                values = np.array([r[key] for r in g])
                kinds = np.array([r["section"] for r in g]) if key != "section" else np.zeros(len(g))
                for k in set(kinds):
                    where = np.flatnonzero(kinds == k)
                    values[where] = values[random.permutation(where)]
                bits += information([r["ending"] for r in g], values.tolist())
            chance.append(bits / size)
        print(f"{key:14} {real - np.mean(chance):+.3f}  (z {(real - np.mean(chance)) / np.std(chance):.0f})")
    print("\nstem | ending: uses, first %, last %, sections H/P/S/B/Z per 1000 of that ending, next word begins")
    for s in SHOWN_STEMS:
        for e in ENDINGS:
            g = [r for r in groups.get(s, []) if r["ending"] == e]
            if len(g) >= 15:
                share = lambda key, v: round(100 * sum(r[key] == v for r in g) / len(g))
                print(f"{s}+{e:5}{len(g):4}  first {share('place', 'first'):3} last {share('place', 'last'):3}  ",
                      Counter(r["section"][0] for r in g).most_common(4), Counter(r["next begins"] for r in g if r["next begins"]).most_common(6))
    print("\nending of this word (row) and of the next word, observed / expected inside a section, any stem")
    seen, expect = Counter(), Counter()
    for section in {r["section"] for r in rows}:
        part = [r for r in rows if r["section"] == section and r["next ending"] != "-" and r["place"] != "last"]
        a, b = Counter(r["ending"] for r in part), Counter(r["next ending"] for r in part)
        for r in part:
            seen[r["ending"], r["next ending"]] += 1
        for i in a:
            for j in b:
                expect[i, j] += a[i] * b[j] / len(part)
    print("      " + "".join(f"{e:>6}" for e in ENDINGS))
    for i in ENDINGS:
        print(f"{i:6}" + "".join(f"{seen[i, j] / expect[i, j]:6.2f}" for j in ENDINGS))


if __name__ == "__main__":
    main()
