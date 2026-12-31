#!/usr/bin/env python3
"""Minimal pairs: words that differ in one sign only (user 2026-12-24: structure of function words and categories, no language assumed).
For each contrast (ch/sh, k/t, …) all word pairs that differ just there are compared on the same pages: do the two forms have the same
neighbours and the same place in the line? If not, the sign carries grammar or a rule at the gap; if so, both forms are one category.
The null exchanges the two forms at random among their own occurrences on a page.
The number is the strength of the difference: Cramér's V less its null mean, z in brackets; then the context that differs most.
--slots: which opening a word takes after each ending, separately for Currier A and B: the openings put before a gallows stem (k, t),
first signs in general as a multiple of what the pages' own frequencies give, the same stem after different endings,
the rule inside the line against across the line break, and the commonest pairs with their reverse order.
--currier: is -dy another spelling of -y? A and B apart, with -eey/-ey and -eedy/-edy (one word in two spellings) as the yardstick,
then the commonest pairs one by one.
--reach: what leans on the choice between -edy and -ey (and -aiin / -ain, -ar / -al): the ending of the word before, two before, after, two after, or
the last word of the line above? A joining rule works forwards, next door and not over the break; copying works in every direction.
--rules: every ending against every neighbour, the same body on the same page as control. A joining rule is strong at one place next door
and absent at the mirror place and two words away.
usage: PYTHONPATH=. python3 minimal_pairs.py [--slots|--currier|--reach|--rules] > minimal_pairs[_slots|_currier|_reach|_rules].out"""
import re
import sys
from collections import Counter, defaultdict

import numpy as np

from read_aloud import is_foreign
from voynich_corpus import tokens
from word_categories import first_sign, last_sign, rejoined, voynich

SEED, SHUFFLES, MIN_TOKENS, EDGE = 1, 300, 60, "¶"
NOTABLE_Z, VALUES_SHOWN, VALUE_MIN = 3, 3, 12
# name: (pattern that finds the first form, its replacement); every place in the word is tried once
CONTRASTS = {"ch / sh": ("ch", "sh"), "k / t": ("k", "t"), "k / p": ("k", "p"), "qo- / o-": ("^qo", "o"), "o- / none": ("^o(?=[ktpf])", ""), "qo- / none": ("^qo(?=[ktpf])", ""),
             "y- / none": ("^y(?=[ktpf])", ""), "y- / o-": ("^y(?=[ktpf])", "o"), "l- / none": ("^l(?=[kcs])", ""), "d- / s-": ("^d(?=[ao])", "s"), "d- / none": ("^d(?=[aocs])", ""),
             "s- / none": ("^s(?=[ao])", ""), "-iin / -in": ("iin$", "in"), "-ar / -al": ("ar$", "al"), "-or / -ol": ("or$", "ol"), "-ar / -aiin": ("ar$", "aiin"), "-al / -aiin": ("al$", "aiin"),
             "-al / -am": ("al$", "am"), "a / o before l, r": ("a(?=[lr]$)", "o"), "-dy / -y": ("dy$", "y"), "-ey / -edy": ("ey$", "edy"), "-ol / -edy": ("ol$", "edy"), "-ey / -ol": ("ey$", "ol"),
             "-eey / -ey": ("eey$", "ey"), "-eedy / -edy": ("eedy$", "edy"), "-y / none": ("y$", "")}
SPELLING_CONTRASTS = {name: CONTRASTS[name] for name in ("-dy / -y", "-ey / -edy", "-eey / -ey", "-eedy / -edy", "ch / sh")} | {"-dy / none": ("dy$", "")}
SINGLE_PAIRS = ("chedy/chey", "shedy/shey", "qokeedy/qokeey", "qokedy/qokey", "okeedy/okeey", "lchedy/lchey", "cheedy/cheey", "cheey/chey", "qokeedy/qokedy", "chedy/shedy", "chody/cho")
CONTEXTS = ("sign before", "sign after", "place in line")


def occurrences(joined=True, language=None):
    """word → [(page, sign before, sign after, place in line)]"""
    lines, found = defaultdict(list), defaultdict(list)
    for t in tokens():
        if t.locus == "P" and language in (None, t.L) and not is_foreign(t.word) and t.word.isascii() and t.word.isalpha():
            lines[t.folio, t.line].append(t.word)
    for (page, _), line in lines.items():
        line = rejoined(line) if joined else line
        for i, w in enumerate(line):
            found[w].append((page, last_sign(line[i - 1]) if i else EDGE, first_sign(line[i + 1]) if i + 1 < len(line) else EDGE,
                             "first" if i == 0 else "last" if i == len(line) - 1 else "inside"))
    return found


def variants(word, pattern, other):
    return {word[:m.start()] + other + word[m.end():] for m in re.finditer(pattern, word)} - {word, ""}


def difference(form, value, stratum_share, n_values):
    """(Cramér-like strength, seen − expected of the first form per value, expected)"""
    seen = np.bincount(value[form], minlength=n_values).astype(float)
    expected = np.bincount(value, weights=stratum_share, minlength=n_values)
    variance = np.bincount(value, weights=stratum_share * (1 - stratum_share), minlength=n_values)
    return ((seen - expected) ** 2 / np.maximum(variance, .5)).sum(), seen, expected


def compared(rows, context, rng):
    """rows: (stratum, form, contexts); the forms are exchanged inside a stratum (word pair on a page)"""
    strata = np.unique([r[0] for r in rows], return_inverse=True)[1]
    form = np.array([r[1] for r in rows], bool)
    names, value = np.unique([r[2][context] for r in rows], return_inverse=True)
    share = (np.bincount(strata, form) / np.bincount(strata))[strata]
    mixed = (share > 0) & (share < 1)  # only pages with both forms can tell
    if mixed.sum() < MIN_TOKENS:
        return None
    strata, form, value, share = strata[mixed], form[mixed], value[mixed], share[mixed]
    real, seen, expected = difference(form, value, share, len(names))
    null = []
    for _ in range(SHUFFLES):
        order = np.lexsort((rng.random(len(form)), strata))
        moved = np.empty_like(form)
        moved[np.sort(order, kind="stable")[np.argsort(strata, kind="stable")]] = form[order]
        null.append(difference(moved, value, share, len(names))[0])
    total = np.bincount(value, minlength=len(names))
    most = sorted((i for i in range(len(names)) if total[i] >= VALUE_MIN), key=lambda i: -abs(seen[i] - expected[i]) / expected[i] ** .5)[:VALUES_SHOWN]
    return mixed.sum(), (max(0, real - np.mean(null)) / mixed.sum()) ** .5, (real - np.mean(null)) / np.std(null), [
        f"{names[i]} {seen[i]:.0f} ({expected[i]:.0f}) : {total[i] - seen[i]:.0f} ({total[i] - expected[i]:.0f})" for i in most]


REACH = {"one before": -1, "two before": -2, "one after": 1, "two after": 2}
OVER_BREAK = "last word of the line above (first words only)"
REACH_PAIRS = {"ch, sh + -edy / -ey": ("^(ch|sh)edy$", "edy$", "ey"), "all -edy / -ey": ("edy$", "edy$", "ey"), "all -aiin / -ain": ("aiin$", "aiin$", "ain"), "all -ar / -al": ("ar$", "ar$", "al")}


def ending_class(word):
    """the ending of a neighbour, -edy, -ey and other -y apart"""
    return next((e for e in ("edy", "ey") if word.endswith(e)), "other y" if word.endswith("y") else word[-1])


def reach(language, rng):
    pages = defaultdict(list)
    for t in tokens():
        if t.locus == "P" and t.L == language and t.word.isascii() and t.word.isalpha() and not is_foreign(t.word):
            lines = pages[t.folio]
            if not lines or lines[-1][0] != t.line or t.after_gap:  # a drawing ends a stretch too
                lines.append((t.line, []))
            lines[-1][1].append(t.word)
    known = {w for lines in pages.values() for _, line in lines for w in line}
    print(f"\n## Currier {language}: strength (z), then the neighbour's endings, first form seen (expected) : second form\n")
    for name, (chosen, pattern, other) in REACH_PAIRS.items():
        pair_of = {}
        for w in known:
            if re.search(chosen, w) and (second := re.sub(pattern, other, w)) in known:
                pair_of[w], pair_of[second] = (w, True), (w, False)
        for title, step in (REACH | {OVER_BREAK: None}).items():
            rows = []
            for page, lines in pages.items():
                for n, (_, line) in enumerate(lines):
                    for i, w in enumerate(line):
                        if w not in pair_of:
                            continue
                        source, at = (line, i + step) if step else (lines[n - 1][1] if n and i == 0 else [], -1)
                        if 0 <= at < len(source) or (step is None and source):
                            rows.append((f"{pair_of[w][0]} {page}", pair_of[w][1], (ending_class(source[at]),)))
            result = compared(rows, 0, rng)
            print(f"{name} | {title} | " + ("too few" if result is None else f"{result[0]} | {result[1]:.2f} ({result[2]:+.1f}) | " + ", ".join(result[3])))


BODY_ENDINGS = ("aiin", "ain", "air", "am", "an", "ar", "al", "or", "ol", "om", "dy", "y", "s", "d", "o", "l", "r")  # longest first; e-runs stay in the body
# place: (step to the neighbour, what is looked at, places where a rule must be absent)
RULE_PLACES = {"ending before": (-1, ending_class), "ending 2 before": (-2, ending_class), "ending after": (1, ending_class), "ending 2 after": (2, ending_class),
               "start after": (1, first_sign), "start 2 after": (2, first_sign), "start before": (-1, first_sign), "start 2 before": (-2, first_sign)}
NEXT_DOOR = {"ending before": ("ending 2 before", "ending after"), "ending after": ("ending 2 after", "ending before"),
             "start after": ("start 2 after", "start before"), "start before": ("start 2 before", "start after")}
RULE_Z, QUIET_Z, RULE_MIN = 4, 2, 8


def split_body(word):
    return next(((word[:-len(e)], e) for e in BODY_ENDINGS if word.endswith(e) and len(word) > len(e)), None)


def stretches(language):
    """(page, words) of every unbroken piece of a line"""
    out, last = [], None
    for t in tokens():
        if t.locus == "P" and t.L == language and t.word.isascii() and t.word.isalpha() and not is_foreign(t.word):
            if (t.folio, t.line) != last or t.after_gap:
                out.append((t.folio, []))
            last = t.folio, t.line
            out[-1][1].append(t.word)
    return out


def rules(language):
    words = [(page, line, i, *split) for page, line in stretches(language) for i, w in enumerate(line) if (split := split_body(w))]
    groups = defaultdict(Counter)
    for page, _, _, body, ending in words:
        groups[page, body][ending] += 1
    cells = {}
    for place, (step, look) in RULE_PLACES.items():
        seen, expected, variance = Counter(), Counter(), Counter()
        for page, line, i, body, ending in words:
            group = groups[page, body]
            if len(group) > 1 and 0 <= i + step < len(line):
                value = look(line[i + step])
                seen[value, ending] += 1
                for e, n in group.items():
                    share = n / group.total()
                    expected[value, e] += share
                    variance[value, e] += share * (1 - share)
        cells[place] = {k: (seen[k], x, (seen[k] - x) / max(variance[k], .5) ** .5) for k, x in expected.items()}
    print(f"\n## Currier {language}: seen (expected) z; mirror and two words away must stay below {QUIET_Z} for a clean rule\n\nplace | neighbour | ending | next door | two away | mirror | clean\n---|---|---|---|---|---|---")
    none = 0, 0, 0
    found = [(place, k, c, *(cells[other].get(k, none) for other in NEXT_DOOR[place])) for place in NEXT_DOOR for k, c in cells[place].items()
             if abs(c[2]) >= RULE_Z and max(c[:2]) >= RULE_MIN]
    for place, (value, ending), *three in sorted(found, key=lambda f: -abs(f[2][2])):
        clean = all(abs(c[2]) < QUIET_Z for c in three[1:])
        print(f"{place} | {value} | -{ending} | " + " | ".join(f"{n} ({x:.0f}) {z:+.1f}" for n, x, z in three) + f" | {'clean' if clean else ''}")
    tested = sum(max(c[:2]) >= RULE_MIN for place in NEXT_DOOR for c in cells[place].values())
    print(f"\n{tested} cells tested; |z| ≥ {RULE_Z} in {len(found)}; by chance about {tested * 6.3e-5:.2f}")


OPENINGS = ("qo", "ol", "o", "y", "l", "")  # tried in this order
ENDINGS = "ynlrosdm"
SLOT_MIN = 15  # expected number below which a multiple is not shown
STEMS_SHOWN, PAIRS_SHOWN = 10, 30


def opening(word):
    """what stands before the gallows stem, None if the word has no such stem at that place"""
    return next((p for p in OPENINGS if re.match(p + "[kt]", word)), None)


def neighbours(language):
    """(page, word, next word) inside the lines"""
    for page in voynich(language, joined=True):
        for line in page:
            yield from ((id(page), a, b) for a, b in zip(line, line[1:]))


def slots(language):
    pairs = list(neighbours(language))
    before_stem = Counter((last_sign(a), opening(b)) for _, a, b in pairs if opening(b) is not None)
    print(f"\n## Currier {language}: opening of a k/t word by the ending before it, %\n\nending | words | " + " | ".join(p or "none" for p in OPENINGS))
    print("---|" * (len(OPENINGS) + 1) + "---")
    for e in ENDINGS:
        size = sum(before_stem[e, p] for p in OPENINGS)
        if size >= SLOT_MIN:
            print(f"{e} | {size} | " + " | ".join(f"{100 * before_stem[e, p] / size:.0f}" for p in OPENINGS))
    ends, starts, size = Counter((p, last_sign(a)) for p, a, _ in pairs), Counter((p, first_sign(b)) for p, _, b in pairs), Counter(p for p, _, _ in pairs)
    seen, expected = Counter((last_sign(a), first_sign(b)) for _, a, b in pairs), Counter()
    for (page, e), n in ends.items():
        for (other, s), m in starts.items():
            if other == page:
                expected[e, s] += n * m / size[page]
    signs = [s for s, _ in Counter(first_sign(b) for _, _, b in pairs).most_common(12)]
    print(f"\n## Currier {language}: next first sign, times what the page gives\n\nending | " + " | ".join(signs) + "\n" + "---|" * len(signs) + "---")
    for e in ENDINGS:
        print(f"{e} | " + " | ".join(f"{seen[e, s] / expected[e, s]:.1f}" if expected[e, s] >= SLOT_MIN else "" for s in signs))


    stems = defaultdict(Counter)
    for _, a, b in pairs:
        if opening(b) is not None:
            stems[b[len(opening(b)):]][last_sign(a), opening(b) or "none"] += 1
    print(f"\n## Currier {language}: the same stem after different endings\n")
    for stem, c in sorted(stems.items(), key=lambda x: -x[1].total())[:STEMS_SHOWN]:
        print(f"- {stem}: " + "; ".join(f"after {e} " + " ".join(f"{p} {n}" for (end, p), n in c.most_common() if end == e) for e in "ynlr"))
    rng, pages = np.random.default_rng(SEED), voynich(language, joined=True)
    breaks = [(i, last_sign(a[-1]), first_sign(b[0])) for i, page in enumerate(pages) for a, b in zip(page, page[1:])]
    inside = [(p, last_sign(a), first_sign(b)) for p, a, b in pairs]
    inside = [inside[i] for i in rng.choice(len(inside), len(breaks), replace=False)]
    print(f"\n## Currier {language}: bits the ending tells about the next first sign, less page-wise reordered ({len(breaks)} pairs each)\n")
    for name, rows in (("inside the line", inside), ("across the line break", breaks)):
        print(f"- {name}: {{:+.3f}} (z {{:+.1f}})".format(*excess_information(rows, rng)))
    order = Counter((a, b) for _, a, b in pairs)
    print(f"\n## Currier {language}: commonest pairs, number : number in reverse order\n\n" + ", ".join(f"{a} {b} {n}:{order[b, a]}" for (a, b), n in order.most_common(PAIRS_SHOWN)))


def information(pairs):
    both, left, right, n = Counter(pairs), Counter(a for a, _ in pairs), Counter(b for _, b in pairs), len(pairs)
    return sum(c / n * np.log2(c * n / left[a] / right[b]) for (a, b), c in both.items())


def excess_information(rows, rng):
    """rows: (page, left, right); the right side is reordered inside each page"""
    pages, null = defaultdict(list), []
    for page, a, b in rows:
        pages[page].append((a, b))
    for _ in range(SHUFFLES):
        null.append(information([(v[i][0], v[j][1]) for v in pages.values() for i, j in enumerate(rng.permutation(len(v)))]))
    excess = information([r[1:] for r in rows]) - np.mean(null)
    return excess, excess / np.std(null)


def main():
    if "--slots" in sys.argv:
        return [slots(language) for language in "BA"]
    rng = np.random.default_rng(SEED)
    if "--rules" in sys.argv:
        return [rules(language) for language in "BA"]
    if "--reach" in sys.argv:
        return [reach(language, rng) for language in "BA"]
    if "--currier" not in sys.argv:
        return table(CONTRASTS, occurrences(), rng)
    for language in "BA":
        print(f"\n## Currier {language}\n")
        found = occurrences(language=language)
        table(SPELLING_CONTRASTS, found, rng)
        print()
        table({pair: (f"^{pair.split('/')[0]}$", pair.split("/")[1]) for pair in SINGLE_PAIRS}, found, rng)


def table(contrasts, found, rng):
    print("first form seen (expected) : second form seen (expected)\n\ncontrast | commonest pairs | tokens | " + " | ".join(CONTEXTS) + "\n---|---|---|---|---|---")
    for name, (pattern, other) in contrasts.items():
        rows, pairs = [], Counter()
        for w in found:
            for v in variants(w, pattern, other):
                if v in found:
                    pairs[w, v] = min(len(found[w]), len(found[v]))
                    for form, x in ((1, w), (0, v)):
                        rows += [(f"{w}/{v} {o[0]}", form, o[1:]) for o in found[x]]
        cells, size = [], 0
        for c in range(len(CONTEXTS)):
            result = compared(rows, c, rng) if rows else None
            if result is None:
                cells.append("too few")
                continue
            size, strength, z, most = result
            cells.append(f"{strength:.2f} ({z:+.1f})" + (": " + ", ".join(most) if z >= NOTABLE_Z else ""))
        print(f"{name} | {', '.join('/'.join(p) for p, _ in pairs.most_common(3))} | {size} | " + " | ".join(cells), flush=True)


if __name__ == "__main__":
    main()
