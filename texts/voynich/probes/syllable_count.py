#!/usr/bin/env python3
"""The basic word count again, each Voynich word cut by our Chinese syllable split (read_aloud.syllable_split): how many different syllables?
Counted as written in EVA and as we read them (several spellings may have one reading), with and without the front mark o-/qo-, and the certain
split (a piece without a vowel stays with its neighbour).
Beside it: the same words cut at random places into as many pieces, and as many syllables of Chinese medical texts (Unihan readings). Last the
link: how much a piece tells about the next one in the line, above the same page dealt again (free_spellings.Text).
usage: PYTHONPATH=. python3 syllable_count.py > syllable_count.out"""
import random
import re
from collections import Counter
from itertools import groupby

from bath_homophones import TEXTS
from entropy_languages import DATA, HAN, body
from free_spellings import Text
from read_aloud import O_SOUND, certain_syllables, is_foreign, syllable_split
from voynich_corpus import tokens

COVER, SHOWN = (400, 1300, 3800), 25
SEED, READINGS = 1, {"kCantonese": "Cantonese", "kTang": "Tang", "kMandarin": "Mandarin"}
MEDICAL = ["傷寒論", "本草", "黃帝內經"]
BARE = ("l", "y", "s", "ch", "sh")
SYLLABIC = [("kMandarin", "Mandarin", {"si, shi": "sh?[iīíǐì]", "zi, zhi": "zh?[iīíǐì]", "ci, chi": "ch?[iīíǐì]", "ri": "r[iīíǐì]", "er (Wu: l)": "[eēéěè]r"}),
            ("kCantonese", "Cantonese", {"ng": "ng[1-6]", "m": "m[1-6]"})]
TOKENS = list(tokens())
WORDS = [t.word for t in TOKENS]


def is_mark(sound):
    return sound == O_SOUND or sound.startswith("(")


def report(name, units):
    count, total = Counter(units), len(units)
    cover = "  ".join(f"{n}: {sum(k for _, k in count.most_common(n)) / total:.1%}" for n in COVER)
    print(f"{name:52} {total:6} pieces  {len(count):5} different  {sum(k == 1 for k in count.values()):5} once   commonest {cover}")
    return count


def cut_at_random(word, n, rng):
    cuts = [0, *sorted(rng.sample(range(1, len(word)), min(n, len(word)) - 1)), len(word)]
    return [word[a:b] for a, b in zip(cuts, cuts[1:])]


def without_mark(word):
    parts = syllable_split(word)
    return [e for i, (e, s) in enumerate(parts) if len(parts) == 1 or i or not is_mark(s)]


def link(places, lines):
    text = Text(places, lines)
    return (text.link(text.kinds, True) + text.link(text.kinds, False)) / 2


def bare_pieces():
    """pieces without a vowel (as in zi, shi, or a syllabic ng, m, l): where they stand, and how often Chinese has such syllables"""
    print("\n## Pieces without a vowel: where in the word (front mark left out)")
    places, whole = {}, {}
    for w in WORDS:
        parts = without_mark(w)
        for i, x in enumerate(parts):
            if x in BARE:
                where = "alone" if len(parts) == 1 else "first" if not i else "last" if i == len(parts) - 1 else "middle"
                places.setdefault(x, Counter())[where] += 1
                whole.setdefault(x, Counter())[w] += 1
    for x in BARE:
        print(f"  {x:3} {places[x].total():5}  " + "  ".join(f"{k} {n / places[x].total():.0%}" for k, n in places[x].most_common()) + "   " + " ".join(f"{w} {n}" for w, n in whole[x].most_common(9)))


def syllabic_in_chinese(signs, table):
    print("\n## Syllables with a consonant only in Chinese medical texts, share of all syllables")
    for field, language, kinds in SYLLABIC:
        known = [table[field][c] for c in signs if c in table[field]]
        for name, pattern in kinds.items():
            hits = Counter(c for c in signs if re.fullmatch(pattern, table[field].get(c, "")))
            print(f"  {language:10} {name:18} {hits.total() / len(known):6.1%}   " + " ".join(f"{c} {n}" for c, n in hits.most_common(10)))


def comparisons():
    rng = random.Random(SEED)
    print("\n## Beside it")
    pieces = [without_mark(w) for w in WORDS]
    random_pieces = [cut_at_random("".join(p), len(p), rng) for p in pieces]
    size = sum(map(len, pieces))
    report("same words cut at random, as many pieces", [x for p in random_pieces for x in p])
    keys = [(t.folio, t.line, t.locus) for t in TOKENS]
    lines = {name: [(k[0], [x for _, p in g for x in p]) for k, g in groupby(zip(keys, cut), key=lambda x: x[0])] for name, cut in (("our split", pieces), ("cut at random", random_pieces), ("words, uncut", [[w] for w in WORDS]))}
    shape = lines["our split"]
    table = {}
    for row in (DATA / "Unihan_Readings.txt").read_text().splitlines():
        if not row.startswith("#") and row.count("\t") == 2 and row.split("\t")[1] in READINGS:
            code, field, value = row.split("\t")
            table.setdefault(field, {})[chr(int(code[2:], 16))] = value.split()[0].strip("*")
    signs = [c for name in MEDICAL for c in HAN.findall(body(DATA / TEXTS[name]))]
    signs = [c for part in signs for c in part]
    syllabic_in_chinese(signs, table)
    print()
    for field, language in READINGS.items():
        known = [table[field][c] for c in signs if c in table[field]]
        start = len(known) // 2
        chosen = known[start:start + size]
        report(f"{language}, medical text, with tones where written", chosen)
        source = iter(chosen)
        lines[language] = [(k, [x for _, x in zip(line, source)]) for k, line in shape]
    print("\n## Link to the next piece in the line, bits")
    for name, rows in lines.items():
        print(f"  {name:20} {link([k for k, _ in rows], [r for _, r in rows]):.2f}")


def main():
    report("words, uncut", WORDS)
    loans = [w for w in WORDS if is_foreign(w)]
    print(f"read as loans and left whole: {len(loans)} words, {len(set(loans))} different")
    for name, split in (("our split", syllable_split), ("certain split", certain_syllables)):
        parts = [split(w) for w in WORDS]
        flat = [p for word in parts for p in word]
        bare = [p for word in parts for i, p in enumerate(word) if len(word) == 1 or i or not is_mark(p[1])]
        lengths = Counter(sum(not is_mark(s) for _, s in word) or 1 for word in parts)
        print(f"\n## {name}; syllables a word without the front mark: " + "  ".join(f"{n}: {k / len(parts):.1%}" for n, k in sorted(lengths.items())))
        report("as written, front mark a piece of its own", [e for e, _ in flat])
        report("as written, front mark left out", [e for e, _ in bare])
        count = report("as read, front mark left out", [s for _, s in bare])
        spellings = {s: Counter(e for e, x in bare if x == s) for s, _ in count.most_common(SHOWN)}
        for s, n in count.most_common(SHOWN):
            print(f"  {n:5} {s:10} {' '.join(e for e, _ in spellings[s].most_common(5))}  ({len(spellings[s])} spellings)")
        once = [s for s, k in count.items() if k == 1]
        print("  once, for example:", " ".join(once[::max(1, len(once) // 20)][:20]))
    bare_pieces()
    comparisons()


if __name__ == "__main__":
    main()
