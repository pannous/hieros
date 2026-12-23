"""Is the o-/qo- prefix the opposite of the ch/bench aspiration marker?
And: are the paragraph-first (p/f) words one-off plant names on herbal pages?"""
import re
from collections import Counter, defaultdict
from voynich_corpus import tokens

GALLOWS = "ktpf"
PREFIXES = {"qo": "qo-", "o": "o-", "y": "y-", "": "bare"}
ASPIRATED = re.compile(r"^c[ktpf]h|^[ktpf][cs]h")  # benched gallows or gallows + ch/sh


def split_prefix(word):
    """(prefix label, rest) for a word whose stem starts with a gallows or benched gallows."""
    for p in sorted(PREFIXES, key=len, reverse=True):
        rest = word[len(p):]
        if word.startswith(p) and rest and (rest[0] in GALLOWS or ASPIRATED.match(rest)):
            return PREFIXES[p], rest
    return None, word


def gallows_of(stem):
    return stem[1] if stem[0] == "c" else stem[0]


def aspiration_by_prefix(words):
    table = defaultdict(Counter)
    for w in words:
        label, stem = split_prefix(w)
        if label:
            table[gallows_of(stem), label][bool(ASPIRATED.match(stem))] += 1
    print("aspirated share of gallows words, by prefix")
    for g in GALLOWS:
        cells = [f"{lab} {table[g, lab][True] / max(1, sum(table[g, lab].values())):4.0%}"
                 f" (n {sum(table[g, lab].values())})" for lab in PREFIXES.values()]
        print(f"  {g}: " + "  ".join(cells))


def first_words(toks):
    counts = Counter(t.word for t in toks)
    firsts = [t for t in toks if t.para_start and t.line_pos == "first"]
    print("\nparagraph-first words by section (H herbal, P pharma, S recipes, B baths …)")
    by_section = Counter(t.I for t in firsts)
    for s, n in by_section.most_common():
        group = [t for t in firsts if t.I == s]
        gallows = sum(t.word.lstrip("oqy")[:1] in "pf" or t.word.startswith(("cph", "cfh")) for t in group)
        once = sum(counts[t.word] == 1 for t in group)
        print(f"  {s}: {n:4}  p/f-start {gallows / n:4.0%}  word occurs only here {once / n:4.0%}")
    rest = [t for t in toks if not t.para_start]
    print(f"  all other words: occurs once {sum(counts[t.word] == 1 for t in rest) / len(rest):4.0%}")
    herbal = [t.word for t in firsts if t.I == "H"]
    print("  herbal examples:", " ".join(herbal[:40]))


if __name__ == "__main__":
    toks = list(tokens())
    aspiration_by_prefix([t.word for t in toks])
    first_words(toks)
