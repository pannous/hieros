#!/usr/bin/env python3
"""Function words by evenness (user 2026-12-24: "function words that appear in all text equally often … in all sections, I meant").
Spread = standard deviation of a word's log2 rate over the sections, less what counting noise alone would give: 0 = equally often
everywhere, 1 = typically twice or half as often from section to section. No key is needed for the first three tables.
1 the most even frequent Voynich words over all sections; 2 within Currier A and within B; 3 the same for syllables, inside words too
4 how even Chinese function words are over texts of different subjects cut to the same sizes
5 even Voynich words beside the Chinese function characters that sound like them in at least one variety, with both rates
6 behaviour without any language (user: "Can we infer anything about them without knowing the language or with guesses in Chinese?"):
how often each even word opens or closes a line or paragraph, serves as a label, doubles, and what stands beside it, each against
the same page's words in random order; 7 the same for Chinese function characters, clause for line
usage: PYTHONPATH=. python3 even_words.py [--key NAME] > even_words.out"""
from collections import Counter, defaultdict

import numpy as np

from bath_homophones import TEXTS
from entropy_languages import HAN, body
from freq_candidates import VARIETY_NAMES, chosen_key, setup
from genre_patterns import genre_lines
from homonyms import glyphs
from isomorph_cribs import units
from read_aloud import is_foreign, use_key
from sound_similarity import similarity
from voynich_corpus import stem_tokens

BLOCKS = {("H", "A"): "herbal A", ("P", "A"): "pharma A", ("H", "B"): "herbal B", ("B", "B"): "bath B", ("S", "B"): "stars B",
          ("T", "B"): "text+cosmos B", ("C", "B"): "text+cosmos B", ("C", "?"): "sky", ("A", "?"): "sky", ("Z", "?"): "sky"}
MIN_RATE = 2.5  # per 1000: a function word is frequent
SHOWN, SHOWN_CHINESE = 40, 60
CHINESE_TEXTS, CHINESE_GENRES = ("黃帝內經", "傷寒論", "本草", "西遊記"), ("buddhist", "verse")
VARIETIES = "KnNWCTD"
GOOD_SOUND, SPREAD_LIMIT, PAIRS_SHOWN = .6, 1, 8
SMOOTHING = .5
BEHAVIOUR_WORDS, BEHAVIOUR_SPREAD = 26, 1.1
ORDERINGS, NEIGHBOURS_SHOWN, NEIGHBOUR_MIN, NEIGHBOUR_Z, SEED = 200, 5, 5, 3, 1
OPENINGS = ("cth", "ckh", "cph", "cfh", "ch", "sh", "qo", "o", "y", "d", "s", "l", "r", "a", "k", "t", "p", "f")  # longest first
FUNCTION_CHARACTERS = "之也以不其者而於為所乃則曰此一與又亦皆若無有是故如即當"
CLAUSES_PER_PAGE = 30


def spreads(blocks):
    """word → (rate per 1000 as the mean over blocks, spread, rates); blocks: name → Counter"""
    sizes = np.array([c.total() for c in blocks.values()])
    found = {}
    for w in set().union(*blocks.values()):
        counts = np.array([c[w] for c in blocks.values()])
        rates = 1000 * counts / sizes
        if rates.mean() < MIN_RATE:
            continue
        logs = np.log2((counts + SMOOTHING) / sizes)
        expected = sizes * counts.sum() / sizes.sum()
        noise = (1 / (np.log(2) ** 2 * (expected + SMOOTHING))).mean()
        found[w] = rates.mean(), max(0, logs.var(ddof=1) - noise) ** .5, rates
    return found


def show(title, blocks, count, label=glyphs):
    found = spreads(blocks)
    print(f"\n## {title}\n\n{len(found)} units at {MIN_RATE}+ per 1000; spread below 0.5: {sum(s < .5 for _, s, _ in found.values())}, below 1: {sum(s < 1 for _, s, _ in found.values())}; "
          f"median spread {np.median([s for _, s, _ in found.values()]):.2f}\n\nunit | spread | mean rate | " + " | ".join(blocks))
    print("---|" * (len(blocks) + 2) + "---")
    for w, (rate, spread, rates) in sorted(found.items(), key=lambda x: x[1][1])[:count]:
        print(f"{w} {label(w)} | {spread:.2f} | {rate:.1f} | " + " | ".join(f"{r:.1f}" for r in rates))
    return found


def chinese_blocks(sizes):
    """one stretch per text or genre, cut to the size of a Voynich section"""
    streams = {n: "".join(HAN.findall("".join(body(TEXTS[n])))) for n in CHINESE_TEXTS} | {g: "".join("".join(run) for run in genre_lines(g)) for g in CHINESE_GENRES}
    return {n: Counter(s[len(s) // 3:][:size]) for (n, s), size in zip(streams.items(), sizes)}


def opening(word):
    return next((o for o in OPENINGS if word.startswith(o)), "?")


def behaviour(pages, chosen, kind):
    """pages: lists of lines of units. word → measure → (seen, mean and standard deviation in the same page's units reordered)"""
    rng = np.random.default_rng(SEED)
    chosen = set(chosen)

    def measured(texts):
        seen = defaultdict(Counter)
        for lines in texts:
            for n, line in enumerate(lines):
                for i, w in enumerate(line):
                    if w in chosen:
                        seen[w]["opens"] += i == 0
                        seen[w]["closes"] += i == len(line) - 1
                        seen[w]["opens the page or paragraph"] += n == 0 and i == 0
                        if i:
                            seen[w]["doubles"] += line[i - 1] == w
                            seen[w]["before", line[i - 1]] += 1
                        if i + 1 < len(line):
                            seen[w]["after", line[i + 1]] += 1
                            seen[w]["after kind", kind(line[i + 1])] += 1
        return seen
    real, runs = measured(pages), []
    for _ in range(ORDERINGS):
        shuffled = []
        for lines in pages:
            stream = [w for line in lines for w in line]
            order = iter(rng.permutation(len(stream)))
            shuffled.append([[stream[next(order)] for _ in line] for line in lines])
        runs.append(measured(shuffled))
    found = {}
    for w in chosen:
        found[w] = {}
        for m in set(real[w]).union(*(r[w] for r in runs)):
            values = np.array([r[w][m] for r in runs])
            found[w][m] = real[w][m], values.mean(), max(values.std(), values.mean() ** .5 / 2, .3)
    return found


def show_behaviour(title, pages, chosen, kind, label, extra=None):
    found = behaviour(pages, chosen, kind)
    print(f"\n## {title}\n\nword | times | opens line × | closes line × | doubles: seen (expected) | " + (f"{extra[0]} | " if extra else "") + "next begins with | words before | words after")
    print("---|" * (8 if extra else 7) + "---")
    counts = Counter(w for lines in pages for line in lines for w in line)

    def ratio(v):
        seen, mean, std = v
        return f"{seen / mean if mean else 0:.1f}{' !' if abs(seen - mean) > NEIGHBOUR_Z * std else ''}"

    def beside(w, side, name):
        drawn = [(-(a - m) / s, x[1], a, m) for x, (a, m, s) in found[w].items() if isinstance(x, tuple) and x[0] == side and a >= NEIGHBOUR_MIN and a - m > NEIGHBOUR_Z * s]
        return ", ".join(f"{name(x)} {a} ({m:.0f})" for _, x, a, m in sorted(drawn)[:NEIGHBOURS_SHOWN])
    none = (0, 0, 1)
    for w in chosen:
        f = found[w]
        kinds = beside(w, "after kind", str)
        print(f"{label(w)} | {counts[w]} | {ratio(f.get('opens', none))} | {ratio(f.get('closes', none))} | {f.get('doubles', none)[0]} ({f.get('doubles', none)[1]:.0f}) | "
              + (f"{extra[1](w)} | " if extra else "") + f"{kinds} | {beside(w, 'before', label)} | {beside(w, 'after', label)}")
    order = {w: i for i, w in enumerate(chosen)}
    together = [found[w].get(("after", x), none) for w in order for x in order]
    print(f"\neven words directly beside each other: {sum(t[0] for t in together)}, expected {sum(t[1] for t in together):.0f}")


def voynich_pages():
    lines, labels = defaultdict(lambda: defaultdict(list)), Counter()
    for t in stem_tokens():
        if not is_foreign(t.word) and t.word.isascii() and t.word.isalpha():
            if t.locus == "P":
                lines[t.folio][t.line].append(t.word)
            elif t.locus == "L":
                labels[t.word] += 1
    return [[line for line in page.values() if len(line) > 1] for page in lines.values()], labels


def one_book(name, sizes):
    """consecutive parts of one book, as large as the Voynich sections"""
    text, start, found = "".join(HAN.findall("".join(body(TEXTS[name])))), 0, {}
    for k, size in enumerate(sizes, 1):
        found[f"part {k}"], start = Counter(text[start:start + size]), start + len(text) // len(sizes)
    return found


def main():
    use_key(chosen_key())
    words, syllables = defaultdict(Counter), defaultdict(Counter)
    behind = defaultdict(Counter)
    for t in stem_tokens():
        block = BLOCKS.get((t.I, t.L))
        if not block or is_foreign(t.word) or not (t.word.isascii() and t.word.isalpha()):
            continue
        words[block][t.word] += 1
        for sound, _ in units([t.word], "syllable"):
            syllables[block][sound] += 1
            behind[sound][t.word] += 1
    words = {b: words[b] for b in dict.fromkeys(BLOCKS.values())}
    syllables = {b: syllables[b] for b in words}
    print("sizes: " + ", ".join(f"{b} {c.total()} words" for b, c in words.items()))
    even = show("1 Words over all sections", words, SHOWN)
    for language in "AB":
        show(f"2 Words within Currier {language}", {b: c for b, c in words.items() if b.endswith(language)}, SHOWN // 2)
    show("3 Syllables over all sections, also inside words", syllables, SHOWN // 2, lambda s: "(" + ", ".join(f"{w} {glyphs(w)}" for w, _ in behind[s].most_common(3)) + ")")
    chinese = show("4 Chinese characters over texts of different subjects", chinese_blocks([c.total() for c in words.values()]), SHOWN_CHINESE, lambda _: "")
    _, sounds, *_ = setup()
    print(f"\n## 5 Even Voynich words and the equally even Chinese characters that sound like them (fit {GOOD_SOUND}+)\n\nword | reading | spread | rate | characters (rate, spread; varieties)\n---|---|---|---|---")
    for w, (rate, spread, _) in sorted(even.items(), key=lambda x: x[1][1]):
        read = units([w], "syllable")
        if spread > SPREAD_LIMIT or len(read) != 1:
            continue
        fits = []
        for c, (c_rate, c_spread, _) in chinese.items():
            heard = {v: similarity(read[0][0], v, *sounds[c][v]) for v in VARIETIES if v in sounds.get(c, {})}
            good = [v for v, s in heard.items() if s >= GOOD_SOUND]
            if good and c_spread <= SPREAD_LIMIT:
                fits.append((-c_rate, f"{c} ({c_rate:.1f}, {c_spread:.2f}; {', '.join(VARIETY_NAMES[v].split()[0].strip(',') + ' ' + sounds[c][v][0] for v in good)})"))
        print(f"{w} {glyphs(w)} | {read[0][0]} | {spread:.2f} | {rate:.1f} | " + "; ".join(text for _, text in sorted(fits)[:PAIRS_SHOWN]))

    sizes = [c.total() for c in words.values()]
    for name in CHINESE_TEXTS:
        show(f"4b Characters over seven parts of one book, {name}", one_book(name, sizes), SHOWN // 2, lambda _: "")
    pages, labels = voynich_pages()
    running = Counter(w for page in pages for line in page for w in line)
    chosen = [w for w, (_, s, _) in sorted(even.items(), key=lambda x: -x[1][0]) if s < BEHAVIOUR_SPREAD][:BEHAVIOUR_WORDS]
    share = labels.total() / running.total()
    show_behaviour("6 Behaviour of the even Voynich words", pages, chosen, opening, lambda w: f"{w} {glyphs(w)}",
                   ("as label: seen (expected)", lambda w: f"{labels[w]} ({running[w] * share:.0f})"))
    show_behaviour("6b For contrast: frequent words that are not even", pages, [w for w, (_, s, _) in sorted(even.items(), key=lambda x: -x[1][0]) if s >= BEHAVIOUR_SPREAD][:BEHAVIOUR_WORDS // 2],
                   opening, lambda w: f"{w} {glyphs(w)}", ("as label: seen (expected)", lambda w: f"{labels[w]} ({running[w] * share:.0f})"))
    for name in CHINESE_TEXTS[:2]:
        clauses = [c for c in HAN.findall("".join(body(TEXTS[name]))) if len(c) > 1][:running.total() // 5]
        show_behaviour(f"7 Chinese function characters, {name}, clause for line", [clauses[i:i + CLAUSES_PER_PAGE] for i in range(0, len(clauses), CLAUSES_PER_PAGE)],
                       [c for c in FUNCTION_CHARACTERS if sum(c in x for x in clauses) >= 30], lambda _: "", str)


if __name__ == "__main__":
    main()
