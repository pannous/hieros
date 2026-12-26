#!/usr/bin/env python3
"""Is Currier B simply Currier A with its signs moved? (night shift 2026-12-26, a shift that stays the same for a whole hand)
turn_back.py cannot see a shift that never changes. Here the words of A are rewritten until as many as possible are words of B:
1. the whole f57v ring turned by 1 to 16 places, 2. two signs swapped, step by step, 3. a piece of a word written as another piece.
Measure: share of the running words the two texts have in common, each word counted as often as in the text where it is rarer.
Rules are found on every other page and measured on the pages between. Second check: do neighbouring words agree better than when the
rewritten words are dealt again? Beside it: A against A, and Latin with three such rules put in on purpose.
usage: PYTHONPATH=. python3 a_to_b.py > a_to_b.out"""
import random
import re
from collections import Counter
from itertools import combinations
from multiprocessing import Pool

from free_spellings import eva, one_sign, syllables
from letter_per_word import LANGUAGE
from spell_key_without_x import LINES
from turn_back import RING_SIZE, VOYNICH_RING

SEED, STEPS, LEAST_GAIN, PIECES, LONGEST, LAST_HERBAL, DEALS, LINE_LENGTH, LINES_A_PAGE = 1, 10, .003, 70, 3, 57, 20, 8, 15
LEFT_OUT = {"as written": "$^", "without q-": "^q", "without qo-, o-, y-": "^(qo|o|y)(?=.)", "without e": "e", "-edy = -y": "e*d(?=y$)", "without q- and with -edy = -y": "^q|e*d(?=y$)", "without q-, e, and with -edy = -y": "^q|e|d(?=y$)"}
PUT_IN = [("US$", "O"), ("^Q", "C"), ("E$", "IM")]


def pages(chosen):
    out = {}
    for (page, _), line in LINES.items():
        if chosen(page):
            out.setdefault(page, []).append([one_sign(w) for w in line])
    return list(out.values())


def herbal(page):
    number = re.match(r"f(\d+)", page)
    return bool(number) and int(number[1]) <= LAST_HERBAL


def halves(text):
    return text[::2], text[1::2]


def share(text):
    count = Counter(w for page in text for line in page for w in line)
    total = sum(count.values())
    return {w: n / total for w, n in count.items()}


def common(a, b):
    return sum(min(p, b[w]) for w, p in a.items() if w in b)


def rewritten(words, rule):
    pattern, new = re.compile(rule[0]), rule[1]
    out = Counter()
    for w, p in words.items():
        out[pattern.sub(new, w)] += p
    return out


def gain(a, b, containing, rule):
    pattern, new = re.compile(rule[0]), rule[1]
    change = Counter()
    for w in containing:
        other = pattern.sub(new, w)
        if other != w:
            change[w] -= a[w]
            change[other] += a[w]
    return sum(min(a.get(w, 0) + d, b.get(w, 0)) - min(a.get(w, 0), b.get(w, 0)) for w, d in change.items())


def pieces(words):
    count = Counter()
    for w, p in words.items():
        for n in range(1, LONGEST + 1):
            for i in range(len(w) - n + 1):
                count[w[i:i + n]] += p
    return [x for x, _ in count.most_common(PIECES)]


def ring_turned(words, step):
    at = {}
    for sign, place in VOYNICH_RING.items():
        at.setdefault(place % RING_SIZE, sign)
    turn = {s: at.get((p + step) % RING_SIZE, "?") for s, p in VOYNICH_RING.items()}
    out = Counter()
    for w, p in words.items():
        out["".join(turn.get(s, s) for s in w)] += p
    return out


def swapped(words, x, y):
    table = str.maketrans(x + y, y + x)
    out = Counter()
    for w, p in words.items():
        out[w.translate(table)] += p
    return out


def by_swaps(a, b, a_other, b_other):
    steps = []
    while len(steps) < STEPS:
        now = common(a, b)
        best, x, y = max((common(swapped(a, x, y), b), x, y) for x, y in combinations(sorted(set("".join(a))), 2))
        if best < now + LEAST_GAIN:
            return steps
        a, a_other = swapped(a, x, y), swapped(a_other, x, y)
        steps.append((f"{eva(x)} ↔ {eva(y)}", best, common(a_other, b_other)))
    return steps


def by_pieces(a, b, a_other, b_other):
    steps, rules = [], []
    while len(steps) < STEPS:
        old, new = pieces(a), ["", *pieces(b)]
        options = []
        for x in old:
            containing = [w for w in a if x in w]
            options += [(gain(a, b, containing, rule), rule) for y in new if y != x for rule in ((x, y), ("^" + x, y), (x + "$", y))]
        best, rule = max(options)
        if best < LEAST_GAIN:
            break
        a, a_other = rewritten(a, rule), rewritten(a_other, rule)
        rules.append(rule)
        steps.append((" → ".join(rule), common(a, b), common(a_other, b_other)))
    return steps, rules


def neighbours(a, b, rules, rng):
    """pairs of neighbouring words both texts have, of all pairs of a; and the same with the words of a dealt again inside each page"""
    known = {pair for page in b for line in page for pair in zip(line, line[1:])}
    def rewrite(w):
        for old, new in rules:
            w = re.sub(old, new, w)
        return w
    a = [[[rewrite(w) for w in line] for line in page] for page in a]
    def found(text):
        pairs = [pair for page in text for line in page for pair in zip(line, line[1:])]
        return sum(p in known for p in pairs) / len(pairs)
    dealt = []
    for _ in range(DEALS):
        new = []
        for page in a:
            words = [w for line in page for w in line]
            rng.shuffle(words)
            source = iter(words)
            new.append([[next(source) for _ in line] for line in page])
        dealt.append(found(new))
    return found(a), sum(dealt) / DEALS


def measure(job):
    name, a, b = job
    (a1, a2), (b1, b2) = halves(a), halves(b)
    shares = tuple(map(share, (a1, b1, a2, b2)))
    steps, rules = by_pieces(*shares)
    turns = [common(ring_turned(shares[2], s), shares[3]) for s in range(1, RING_SIZE)]
    rng = random.Random(SEED)
    return name, common(shares[2], shares[3]), turns, by_swaps(*shares), steps, neighbours(a2, b2, [], rng), neighbours(a2, b2, rules, rng), rules


def latin_pages(units):
    lines = [units[i:i + LINE_LENGTH] for i in range(0, len(units), LINE_LENGTH)]
    return [lines[i:i + LINES_A_PAGE] for i in range(0, len(lines), LINES_A_PAGE)]


def with_rules(text, rules):
    for old, new in rules:
        text = [[[re.sub(old, new, w) for w in line] for line in page] for page in text]
    return text


def main():
    a, b = pages(lambda p: LANGUAGE[p] == "A"), pages(lambda p: LANGUAGE[p] == "B")
    a_herbal, b_herbal = pages(lambda p: LANGUAGE[p] == "A" and herbal(p)), pages(lambda p: LANGUAGE[p] == "B" and herbal(p))
    latin = latin_pages(syllables("Latin")[:20000])
    first, second = halves(latin)
    jobs = [("A → B, herbal pages only", a_herbal, b_herbal), ("A → B, all pages", a, b), ("herbal B → other B (same hand, other subject)", b_herbal, pages(lambda p: LANGUAGE[p] == "B" and not herbal(p))),
            ("A → A, every other page", *halves(a)), ("Latin → Latin with three rules put in", first, with_rules(second, PUT_IN)), ("Latin → Latin", first, second)]
    with Pool() as pool:
        results = pool.map(measure, jobs, chunksize=1)
    for name, start, turns, swaps, steps, before, after, rules in results:
        print(f"\n## {name}\n  as written: {start:.1%} of the running words in common (pages not used for the search)")
        print(f"  ring turned 1-16 places: best {max(turns):.1%} at {turns.index(max(turns)) + 1}")
        print("  signs swapped: " + (", ".join(f"{s} {other:.1%}" for s, _, other in swaps) or "no swap helps"))
        print("  pieces rewritten: " + (", ".join(f"{eva(s)} {other:.1%}" for s, _, other in steps) or "none helps"))
        print(f"  neighbours known in the other text: {before[0]:.1%} (dealt {before[1]:.1%}), after rewriting {after[0]:.1%} (dealt {after[1]:.1%})")
    print("\n## What makes the difference? Words in common, A with B beside A with A (every other page)")
    for name, pattern in LEFT_OUT.items():
        a_all, b_all, a1, a2 = (rewritten(share(x), (pattern, "")) for x in (a, b, *halves(a)))
        a_h, b_h = (rewritten(share(x), (pattern, "")) for x in (a_herbal, b_herbal))
        print(f"  {name:36} A-B all {common(a_all, b_all):.1%}   A-B herbal {common(a_h, b_h):.1%}   A-A {common(a1, a2):.1%}")
    in_a, in_b = share(a), share(b)
    order = sorted(set(in_a) | set(in_b), key=lambda w: in_b.get(w, 0) - in_a.get(w, 0))
    for title, words in (("far more in A", order[:20]), ("far more in B", order[:-21:-1])):
        print(f"  {title}: " + ", ".join(f"{eva(w)} {in_a.get(w, 0):.1%}/{in_b.get(w, 0):.1%}" for w in words))
    rules = results[0][-1]
    print("\n## By eye: A lines rewritten with the herbal rules")
    for (page, number), line in [(k, v) for k, v in LINES.items() if k[0] in ("f2r", "f3r", "f8r") and len(v) > 4][:9]:
        new = [one_sign(w) for w in line]
        for old, to in rules:
            new = [re.sub(old, to, w) for w in new]
        print(f"  {page}.{number:<3} {' '.join(line)}\n         {' '.join(eva(w) or '·' for w in new)}")


if __name__ == "__main__":
    main()
