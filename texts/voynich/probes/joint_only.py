#!/usr/bin/env python3
"""Is the first sign of a word only a joint, without a message of its own? (night shift 2026-12-26)
A joint is settled by the ending of the word before (and the word it stands on). Whoever knows both, learns nothing more from it, in
particular not which page this is. A sign with a message follows the subject, and the subject changes from page to page.
Measured for each part of the word: bits that it tells about the page beyond the ending before and the rest of the word.
Chance = the part exchanged among places with the same ending before and the same rest. No key, no language.
A habit that drifts from page to page also tells the page, so a value above zero is no proof of a message; the parts are to be compared.
Second round: exchanged inside one section and one hand only, so that habits of sections and scribes no longer count. Then the words whose
first sign changes most from page to page, to look at.
Beside it Latin and Bavarian syllables with the same lines and pages, bare and behind a planted joint sign.
Also: different words and bits a word left once the part is dropped.
usage: PYTHONPATH=. python3 joint_only.py > joint_only.out"""
import random
from collections import Counter, defaultdict

import numpy as np

from free_spellings import eva, in_lines, one_sign, syllables
from letter_per_word import LANGUAGE
from link_direction import parts
from spell_key_without_x import LINES
from voynich_corpus import tokens

SEED, DEALS = 1, 200
SHOWN_WORDS, SHOWN_PAGES = 8, 6
JOINT_SIGNS, JOINT_CARE = "1234", .7  # planted joint: follows the ending before in this share of the words, else free


SECTION_AND_HAND = {t.folio: (t.I, t.H) for t in tokens()}


def voynich_parts(word):
    front, body, ending = parts(one_sign(word))
    return {"front mark": front, "first sign of body": body[:1], "rest of body": body[1:], "ending": ending}


def syllable_parts(syllable):
    return {"first letter": syllable[:1], "middle": syllable[1:-1], "last letter": syllable[1:][-1:]}


def with_joint(lines, rng):
    out = []
    for line in lines:
        row = []
        for i, unit in enumerate(line):
            before = "".join(line[i - 1].values())[-1:] if i else ""
            sign = JOINT_SIGNS[ord(before or "a") % len(JOINT_SIGNS)] if rng.random() < JOINT_CARE else rng.choice(JOINT_SIGNS)
            row.append({"planted joint": sign} | unit)
        out.append(row)
    return out


def numbered(values):
    index = {}
    return np.array([index.setdefault(v, len(index)) for v in values])


def bits(*columns):
    n = np.unique(np.stack(columns), axis=1, return_counts=True)[1]
    return np.log2(n.sum()) - (n * np.log2(n)).sum() / n.sum()


def page_told(pages, lines, part, rng, group=lambda page: ""):
    """bits about the page beyond chance, z, free bits of the part, share of the words that have a partner to be compared with"""
    rows = [(p, u[part], ("".join(line[i - 1].values())[-1:] if i else "", group(p), *(v for k, v in u.items() if k != part))) for p, line in zip(pages, lines) for i, u in enumerate(line)]
    spots = defaultdict(list)
    for i, (_, _, known) in enumerate(rows):
        spots[known].append(i)
    kept = [s for s in spots.values() if len({rows[i][1] for i in s}) > 1]
    order = [i for s in kept for i in s]
    page, sign, known = (numbered([rows[i][c] for i in order]) for c in range(3))
    edges = np.cumsum([0] + [len(s) for s in kept])

    def told(x):
        return -bits(page, x, known)

    chance = np.array([told(np.concatenate([rng.permutation(sign[a:b]) for a, b in zip(edges, edges[1:])])) for _ in range(DEALS)])
    return told(sign) - chance.mean(), (told(sign) - chance.mean()) / chance.std(), bits(sign, known) - bits(known), len(order) / len(rows)


def show(counts):
    return " ".join(f"{eva(x) or '–'}{n}" for x, n in counts.most_common(4))


def changing_words(pages, lines, part, group):
    """same rest of the word, same section and hand, the part differs by page"""
    seen = defaultdict(lambda: defaultdict(Counter))
    for p, line in zip(pages, lines):
        for u in line:
            seen[group(p), tuple(v if k != part else "·" for k, v in u.items())][p][u[part]] += 1
    scored = []
    for (where, rest), by_page in seen.items():
        total = sum(by_page.values(), Counter())
        excess = sum((n - total[x] * c.total() / total.total()) ** 2 / (total[x] * c.total() / total.total()) for c in by_page.values() for x, n in c.items()) - (len(by_page) - 1) * (len(total) - 1)
        scored.append((excess, where, rest, total, by_page))
    for _, where, rest, total, by_page in sorted(scored, key=lambda s: -s[0])[:SHOWN_WORDS]:
        print(f"    {eva(''.join(rest)):10} {'/'.join(where)}: all {show(total)} | " + ", ".join(f"{p} {show(c)}" for p, c in sorted(by_page.items(), key=lambda b: -b[1].total())[:SHOWN_PAGES]))


def report(name, pages, lines, group=None):
    words = Counter(tuple(u.values()) for line in lines for u in line)
    print(f"\n## {name}: {words.total()} words, {len(words)} different")
    for part in lines[0][0]:
        extra, z, free, share = page_told(pages, lines, part, np.random.default_rng(SEED))
        if group:
            inside = page_told(pages, lines, part, np.random.default_rng(SEED), group)
            print(f"  {part:20} inside one section and hand {inside[0]:.4f} bits (z {inside[1]:5.1f}) = {inside[0] / inside[2]:6.1%} of its free bits")
        left = Counter(tuple(v for k, v in u.items() if k != part) for line in lines for u in line)
        n = np.array(list(left.values()))
        print(f"  {part:20} tells the page {extra:.4f} bits (z {z:5.1f}) = {extra / free:6.1%} of its {free:.2f} free bits; compared {share:.0%} of words | dropped: {len(left)} different, {np.log2(n.sum()) - (n * np.log2(n)).sum() / n.sum():.2f} bits a word")
    if group:
        print("  words whose first sign of the body changes most from page to page:")
        changing_words(pages, lines, "first sign of body", group)


def main():
    for hand in "AB":
        kept = [(place[0], line) for place, line in LINES.items() if LANGUAGE[place[0]] == hand and len(line) > 1]
        pages, shape = [p for p, _ in kept], [line for _, line in kept]
        report(f"Voynich, Currier {hand}", pages, [[voynich_parts(w) for w in line] for line in shape], SECTION_AND_HAND.get)
    for language in ("Latin", "Bavarian"):
        units = [[syllable_parts(s) for s in line] for line in in_lines(syllables(language)[:sum(map(len, shape))], shape)]
        units = [line for line in units if line]
        report(f"{language} syllables, pages as in B", pages, units)
        report(f"{language} syllables behind a planted joint", pages, with_joint(units, random.Random(SEED)))


if __name__ == "__main__":
    main()
