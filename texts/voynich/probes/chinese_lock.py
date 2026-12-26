#!/usr/bin/env python3
"""Can the Chinese lead be nailed down without choosing a key or a dialect? (user 2026-12-26: many dialects and many tweaks
allow many readings)
1 link: whatever the dialect and the spelling, neighbouring Chinese syllables belong together (compounds, set phrases), so the
  same pair of neighbours comes back more often than when the words of a page are stirred. That excess is measured for the
  Voynich words and for real texts of the same size; real Chinese is then misspelled more and more until it links as weakly.
2 pairs: with the key fixed beforehand (plain EVA letters, no tweak), do first sounds go with endings as in real syllables?
  The shares of the sounds are taken out; the same sounds dealt to the signs at random are the control.
usage: PYTHONPATH=. python3 chinese_lock.py > chinese_lock.out"""
import random
import re
from collections import Counter

import numpy as np

import eva_shuffle as es
import sound_classes as sc
from chinese_varieties import CORE, HISTORICAL, readings
from entropy_languages import CHINESE, HAN, body, han
from recipe_repetition import RECIPES, recipe_book
from ring_syllables import LATIN_WORDS
from sequence_fit import genre_text
from voynich_corpus import split_prefix, tokens

NOISE = (0, .3, .5, .7, .8, .9, .95)
STIRS, ROUNDS, SEED = 20, 5000, 1
VARIETIES = {**CORE, "Dunhuang": HISTORICAL["Dunhuang, Tibetan letters"]}
MERGED = [(r"sh", "ch"), (r"e+", "e"), (r"i+", "i"), (r"[tpf]", "k")]  # signs that may be variants of each other


def voynich_pages(change=lambda w: w, language=None):
    """pages as lists of lines of words, paragraph text only"""
    pages = {}
    for t in tokens():
        if t.locus == "P" and language in (None, t.L):
            pages.setdefault(t.folio, {}).setdefault(t.line, []).append(change(t.word))
    return [list(lines.values()) for lines in pages.values()]


def merged(word):
    for pattern, sign in MERGED:
        word = re.sub(pattern, sign, word)
    return word


def like_voynich(units, shape):
    """another text poured into the pages and lines of the Voynich"""
    flow = iter(units)
    pages = [[[u for _, u in zip(line, flow)] for line in page] for page in shape]
    return [[line for line in page if line] for page in pages if page and page[0]]


def returns(pages, gap):
    pairs = Counter((line[i], line[i + gap]) for page in pages for line in page for i in range(len(line) - gap))
    return sum(c * (c - 1) for c in pairs.values())


def stirred(page, rng):
    words = [w for line in page for w in line]
    rng.shuffle(words)
    flow = iter(words)
    return [[next(flow) for _ in line] for line in page]


def stirred_same_edges(page, rng):
    """a word only changes place with words of the page that have the same first and last sign: the rule ending → beginning stays"""
    places, out = {}, [list(line) for line in page]
    for i, line in enumerate(page):
        for j, word in enumerate(line):
            places.setdefault((word[0], word[-1]), []).append((i, j))
    for spots in places.values():
        words = [page[i][j] for i, j in spots]
        rng.shuffle(words)
        for (i, j), word in zip(spots, words):
            out[i][j] = word
    return out


def link(pages, gap=1, stir=stirred):
    """how much more often a pair of neighbours comes back than with each page's words stirred"""
    rng = random.Random(SEED)
    chance = [returns([stir(p, rng) for p in pages], gap) for _ in range(STIRS)]
    return returns(pages, gap) / np.mean(chance), np.std(chance) / np.mean(chance)


def misspelled(units, share, rng):
    return [rng.choice(units) if rng.random() < share else u for u in units]


def link_table():
    shape = voynich_pages()
    size = sum(len(line) for page in shape for line in page)
    print(f"## 1 Link: how many times more often a pair comes back than with the page stirred ({size} words)")
    print(f"{'':44}neighbours   one word between   neighbours, edges kept")
    for name, pages in {"Voynich": shape, "Voynich, o-/qo-/y- left out": voynich_pages(lambda w: split_prefix(w)[1]),
                        "Voynich, look-alike signs merged": voynich_pages(merged),
                        "Voynich A": voynich_pages(language="A"), "Voynich B": voynich_pages(language="B")}.items():
        (one, spread), (two, _) = link(pages), link(pages, 2)
        print(f"  {name:42}{one:5.2f} ±{spread:.2f}   {two:5.2f}          {link(pages, stir=stirred_same_edges)[0]:5.2f}")
    german = [w for path in sorted(RECIPES.glob("b*.xml")) for w in recipe_book(path)[1]]
    for name, units in {"Latin, words": LATIN_WORDS, "Latin, syllables": es.syllables([w.lower() for w in LATIN_WORDS]),
                        "German recipes, words": german, "German recipes, syllables": es.syllables(german)}.items():
        pages = like_voynich(units, shape)
        print(f"  {name:42}{link(pages)[0]:5.2f}         {link(pages, 2)[0]:5.2f}          {link(pages, stir=stirred_same_edges)[0]:5.2f}")
    text = "".join(HAN.findall(genre_text("medical")))
    for variety, table in VARIETIES.items():
        known = readings(table)
        pages = like_voynich([known[c] for c in text if c in known][:size], shape)
        print(f"  {'medical, ' + variety:42}{link(pages)[0]:5.2f}         {link(pages, 2)[0]:5.2f}          {link(pages, stir=stirred_same_edges)[0]:5.2f}")
    print(f"\nreal Chinese, with a share of the syllables misspelled at random:\n{'':44}" + "".join(f"{n:>7.0%}" for n in NOISE))
    books = {"novel": han(CHINESE["西遊記"]), **{g: "".join(HAN.findall(genre_text(g))) for g in ("medical", "buddhist", "verse")}}
    for genre, text in books.items():
        for variety, table in VARIETIES.items():
            known, rng = readings(table), random.Random(SEED)
            units = [known[c] for c in text if c in known][:size]
            values = [link(like_voynich(misspelled(units, n, rng), shape))[0] for n in NOISE]
            print(f"  {genre + ', ' + variety:42}" + "".join(f"{v:7.2f}" for v in values) + ("" if len(units) == size else f"   only {len(units)} syllables"))


def leanings(pairs, onset_classes, coda_classes):
    """which first sound goes with which ending, with the shares of both taken out"""
    table = np.zeros((len(onset_classes), len(coda_classes)))
    for (o, c), n in pairs.items():
        if o in onset_classes and c in coda_classes:
            table[onset_classes.index(o), coda_classes.index(c)] += n
    expected = np.outer(table.sum(1), table.sum(0)) / table.sum()
    return np.divide(table - expected, np.sqrt(expected), out=np.zeros_like(table), where=expected > 0).ravel()


def alike(a, b):
    return float(a @ b / np.sqrt((a @ a) * (b @ b)))


def pair_table():
    onset_map, coda_map = es.MAPS["naive EVA (Latin sounds)"]
    signs = Counter()
    for t in tokens():
        rest = sc.EVA_PREFIX.sub("", t.word)
        signs[next((s for s in es.ONSET_SIGNS if re.match(s, rest)), ""), next((s for s in es.CODA_SIGNS if t.word.endswith(s)), "")] += 1
    text, targets = han(CHINESE["西遊記"])[:es.SAMPLE_CHARACTERS], {}
    for name, field, parse in sc.VARIETIES:
        known = sc.unihan(field)
        parts = [p for c in text if c in known and (p := parse(known[c]))]
        targets[name] = Counter((sc.MERGED_CLASSES.get(o, o), c) for o, _, c in parts)
    german = [w for path in sorted(RECIPES.glob("b*.xml")) for w in recipe_book(path)[1]]
    for name, words in {"Latin": [w.lower() for w in LATIN_WORDS], "German recipes": german,
                        **{n.capitalize(): es.plain_words(body(f"{n}.txt")) for n in ("basque", "finnish", "turkish")}}.items():
        for what, units in (("words", words), ("syllables", es.syllables(words))):
            targets[f"{name}, {what}"] = Counter((next((c for s, c in es.LATIN_ONSETS if u.startswith(s)), "0"),
                                                  es.LATIN_CODAS.get(u[-1], "open")) for u in units[:es.SAMPLE_CHARACTERS])
    lean = {name: leanings(p, sc.ONSET_CLASSES, es.CODA_CLASSES) for name, p in targets.items()}

    def voynich(onsets, codas):
        pairs = Counter()
        for (o, c), n in signs.items():
            pairs[onsets.get(o, "0"), codas.get(c, "open")] += n
        return leanings(pairs, sc.ONSET_CLASSES, es.CODA_CLASSES)

    rng, real = random.Random(SEED), voynich(onset_map, coda_map)
    null = [voynich(es.shuffled(onset_map, rng), es.shuffled(coda_map, rng)) for _ in range(ROUNDS)]
    print("\n## 2 Pairs: which first sound goes with which ending, plain EVA sounds (1 = same, 0 = unrelated, below 0 = opposite)")
    chinese = [name for name, *_ in sc.VARIETIES]
    print("  Chinese varieties with each other: " + ", ".join(f"{a}/{b} {alike(lean[a], lean[b]):.2f}" for i, a in enumerate(chinese) for b in chinese[i + 1:]))
    for name, target in lean.items():
        value, chance = alike(real, target), [alike(n, target) for n in null]
        print(f"  {name:30}{value:6.2f}   dealt at random: mean {np.mean(chance):5.2f}, as good or better {np.mean([c >= value for c in chance]):.0%}")


if __name__ == "__main__":
    link_table()
    pair_table()
