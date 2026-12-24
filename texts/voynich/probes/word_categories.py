#!/usr/bin/env python3
"""Word categories from neighbours alone, with the spelling taken out (user 2026-12-24: "find out word categories if they are followed
or prepended by certain categories"). No language is assumed.
A category model says: words of category X are followed by words of category Y more (or less) than expected. Categories are found by the
exchange method (move each word to the category that explains the neighbours best). "Expected" is one of
  frequency   the words' own frequencies: the usual word-class induction
  junction    also the last sign of the first word and the first sign of the next: what a spelling or sound rule at the gap would do
Whatever a category model still explains beyond the junction, on pages it has not seen, is structure between words, not at the gap.
Scores are bits per word on held-out pages, less the same in the text with words reordered within the page (topic, dialect).
usage: PYTHONPATH=. python3 word_categories.py > word_categories.out"""
from collections import Counter, defaultdict

import numpy as np

from function_words import chinese_lines, latin_lines
from homonyms import glyphs
from read_aloud import is_foreign
from voynich_corpus import stem, tokens

SEED = 1
CATEGORIES = (4, 8, 12)
SHOWN_CATEGORIES = 8
OWN_TYPE = 8  # rarer words are pooled by first and last sign
FOLDS, RESTARTS, ROUNDS = 5, 4, 12
PRIOR = 5.  # pseudo-counts pulling every category pair to the expected number
UNIGRAM_PRIOR = .5
SAMPLE = 22000  # words of the calibration texts, about Currier B
MEMBERS_SHOWN, PAIRS_SHOWN = 14, 12
PERSONALITY_MIN, PERSONALITY_SHUFFLES, PARTNERS_SHOWN = 90, 40, 4
EDGE = "¶"  # line boundary
BENCHES = ("cth", "ckh", "cph", "cfh", "ch", "sh")


def first_sign(w):
    return next((b for b in BENCHES if w.startswith(b)), w[0])


def last_sign(w):
    return w[-1]


def voynich(language, joined=False, merged=False):
    """pages of lines; joined: a one-sign word is put back in front of the next word; merged: forms with and without prefix are one word"""
    pages = defaultdict(lambda: defaultdict(list))
    for t in tokens():
        if t.locus == "P" and t.L == language and not is_foreign(t.word) and t.word.isascii() and t.word.isalpha():
            pages[t.folio][t.line].append(t.word)
    out = [[line for line in page.values()] for page in pages.values()]
    if joined:
        out = [[rejoined(line) for line in page] for page in out]
    if merged:
        out = [[[stem(w) for w in line] for line in page] for page in out]
    return out


def rejoined(line):
    out, held = [], ""
    for w in line:
        if len(w) == 1:
            held += w
        else:
            out.append(held + w)
            held = ""
    return out + [held] * bool(held)


def sampled(paged_lines):
    pages, size = defaultdict(list), 0
    for page, words in paged_lines:
        pages[page].append(words)
        size += len(words)
        if size > SAMPLE:
            break
    return list(pages.values())


class Text:
    """word types (rare ones pooled), and the pairs of neighbours page by page"""
    def __init__(self, pages):
        counts = Counter(w for p in pages for line in p for w in line)
        self.counts = counts
        self.name = {w: w if n >= OWN_TYPE else f"{first_sign(w)}…{last_sign(w)}" for w, n in counts.items()}
        self.types = [EDGE] + sorted(set(self.name.values()))
        index = {t: i for i, t in enumerate(self.types)}
        self.pages = [[np.array([0] + [index[self.name[w]] for w in line] + [0]) for line in p] for p in pages]
        self.n = len(self.types)
        starts, ends = [t if t == EDGE else first_sign(t) for t in self.types], [t if t == EDGE else last_sign(t) for t in self.types]
        self.start = np.unique(starts, return_inverse=True)[1]
        self.end = np.unique(ends, return_inverse=True)[1]

    def pairs(self, pages, gap=1):
        found = np.zeros((self.n, self.n))
        for p in pages:
            for line in p:
                np.add.at(found, (line[:-gap], line[gap:]), 1)
        return found

    def reordered(self, rng):
        out = []
        for p in self.pages:
            words = rng.permutation(np.concatenate([line[1:-1] for line in p]))
            cuts = np.cumsum([len(line) - 2 for line in p])[:-1]
            out.append([np.r_[0, part, 0] for part in np.split(words, cuts)])
        return out


def grouped(matrix, rows, columns):
    out = np.zeros((rows.max() + 1, columns.max() + 1))
    np.add.at(out, (rows[:, None], columns[None, :]), matrix)
    return out


def adjusted(base, seen, expected, rows, columns):
    """base probabilities corrected by how often each pair of groups is seen against expected"""
    s, e = grouped(seen, rows, columns), grouped(expected, rows, columns)
    out = base * ((s + PRIOR) / (e + PRIOR))[rows][:, columns]
    return out / out.sum(1, keepdims=True)


def base_models(train):
    share = train.sum(0) + UNIGRAM_PRIOR
    frequency = np.tile(share / share.sum(), (len(train), 1))
    return frequency


def exchange(seen, expected, k, rng):
    """one category per type; category pairs should differ from the expected number as much as possible"""
    n = len(seen)
    used = np.flatnonzero(seen.sum(0) + seen.sum(1))
    best, best_score = None, -np.inf

    def score(s, e):
        return ((s + PRIOR) * np.log((s + PRIOR) / (e + PRIOR)) - s + e).sum((-2, -1))
    for _ in range(RESTARTS):
        labels = rng.integers(1, k + 1, n)
        labels[0] = 0  # the line boundary stays its own category
        one = np.eye(k + 1)
        s_rows, s_cols = seen @ one[labels], one[labels].T @ seen  # type × category after it; category before × type
        e_rows, e_cols = expected @ one[labels], one[labels].T @ expected
        s, e = one[labels].T @ s_rows, one[labels].T @ e_rows
        for _ in range(ROUNDS):
            moved = 0
            for t in rng.permutation(used):
                if t == 0:
                    continue
                old = labels[t]

                def without(m, rows, cols, full):
                    out = m.copy()
                    out[old] -= rows[t]
                    out[:, old] -= cols[:, t]
                    out[old, old] += full[t, t]
                    r, c = rows[t].copy(), cols[:, t].copy()
                    r[old] -= full[t, t]
                    c[old] -= full[t, t]
                    return out, r, c
                s0, sr, sc = without(s, s_rows, s_cols, seen)
                e0, er, ec = without(e, e_rows, e_cols, expected)
                a = np.arange(k + 1)
                many_s, many_e = np.tile(s0, (k + 1, 1, 1)), np.tile(e0, (k + 1, 1, 1))
                many_s[a, a] += sr
                many_s[a, :, a] += sc
                many_s[a, a, a] += seen[t, t]
                many_e[a, a] += er
                many_e[a, :, a] += ec
                many_e[a, a, a] += expected[t, t]
                scores = score(many_s, many_e)
                scores[0] = -np.inf
                new = int(scores.argmax())
                if scores[new] <= scores[old] + 1e-9:
                    continue
                moved += 1
                labels[t], s, e = new, many_s[new], many_e[new]
                s_rows[:, old] -= seen[:, t]
                s_rows[:, new] += seen[:, t]
                e_rows[:, old] -= expected[:, t]
                e_rows[:, new] += expected[:, t]
                s_cols[old] -= seen[t]
                s_cols[new] += seen[t]
                e_cols[old] -= expected[t]
                e_cols[new] += expected[t]
            if not moved:
                break
        if score(s, e) > best_score:
            best, best_score = labels.copy(), score(s, e)
    return best


def expected_pairs(model, seen):
    return seen.sum(1, keepdims=True) * model


def held_out(text, pages, k_values, rng):
    """model → bits saved per word on unseen pages against word frequency alone"""
    order = rng.permutation(len(pages))
    saved, total = Counter(), 0
    for fold in range(FOLDS):
        test = text.pairs([pages[i] for i in order[fold::FOLDS]])
        train = text.pairs([pages[i] for j, i in enumerate(order) if j % FOLDS != fold])
        frequency = base_models(train)
        junction = adjusted(frequency, train, expected_pairs(frequency, train), text.end, text.start)
        models = {"junction": junction}
        for k in k_values:
            for name, base in (("frequency", frequency), ("junction", junction)):
                expected = expected_pairs(base, train)
                labels = exchange(train, expected, k, rng)
                models[f"{k} categories" + (" + junction" if name == "junction" else "")] = adjusted(base, train, expected, labels, labels)
        total += test.sum()
        for name, m in models.items():
            saved[name] += (test * np.log2(m / frequency)).sum()
    return {name: v / total for name, v in saved.items()}


def agreement(a, b, weights):
    """adjusted share of word pairs on which two categorisations agree (0 = chance, 1 = same); frequent types only"""
    keep = weights > 0
    a, b = a[keep], b[keep]
    same_a, same_b = a[:, None] == a[None], b[:, None] == b[None]
    upper = np.triu(np.ones_like(same_a), 1).astype(bool)
    x, y = same_a[upper], same_b[upper]
    chance = x.mean() * y.mean()
    return ((x & y).mean() - chance) / ((x.mean() + y.mean()) / 2 - chance)


def show_categories(text, title, by_junction, rng):
    seen = text.pairs(text.pages)
    frequency = base_models(seen)
    base = adjusted(frequency, seen, expected_pairs(frequency, seen), text.end, text.start) if by_junction else frequency
    expected = expected_pairs(base, seen)
    labels = exchange(seen, expected, SHOWN_CATEGORIES, rng)
    halves = [exchange(p, expected_pairs(base, p), SHOWN_CATEGORIES, rng) for p in (text.pairs(text.pages[h::2]) for h in (0, 1))]
    size = seen.sum(1)
    frequent = np.where(size >= 30, size, 0)
    frequent[0] = 0
    print(f"\n### {title}: agreement between categories learnt on odd and even pages {agreement(*halves, frequent):.2f}; "
          f"with first sign {agreement(labels, text.start, frequent):.2f}, with last sign {agreement(labels, text.end, frequent):.2f}\n")
    s, e = grouped(seen, labels, labels), grouped(expected, labels, labels)
    order = sorted(range(1, SHOWN_CATEGORIES + 1), key=lambda c: -size[labels == c].sum())
    letter = {0: EDGE} | {c: chr(65 + i) for i, c in enumerate(order)}
    for c in order:
        members = [i for i in np.argsort(-size) if labels[i] == c and size[i]]
        print(f"- {letter[c]} ({size[labels == c].sum():.0f} words): " + " ".join(text.types[i] for i in members[:MEMBERS_SHOWN]))
    z = (s - e) / np.sqrt(e + 1)
    top = [(z[a, b], a, b) for a in range(SHOWN_CATEGORIES + 1) for b in range(SHOWN_CATEGORIES + 1) if a or b]

    def line(items):
        return ", ".join(f"{letter[a]}→{letter[b]} {s[a, b] / max(e[a, b], .1):.1f}× ({s[a, b]:.0f})" for _, a, b in items)
    print("- sought: " + line(sorted(top, reverse=True)[:PAIRS_SHOWN]))
    print("- avoided: " + line(sorted(top)[:PAIRS_SHOWN]))


def personalities(text, rng, label):
    """frequent words whose neighbours differ from what frequency and junction expect, in the same way on odd and even pages"""
    def residual(p):
        frequency = base_models(p)
        e = expected_pairs(adjusted(frequency, p, expected_pairs(frequency, p), text.end, text.start), p)
        return (p - e) / np.sqrt(e + .5)

    def reliability(pages):
        a, b = (residual(text.pairs(pages[h::2])) for h in (0, 1))
        return {side: (x * y).sum(1) for side, x, y in (("after", a, b), ("before", a.T, b.T))}
    real = reliability(text.pages)
    null = [reliability(text.reordered(rng)) for _ in range(PERSONALITY_SHUFFLES)]
    seen = text.pairs(text.pages)
    whole = residual(seen)
    found = []
    for i in np.flatnonzero(seen.sum(1) >= PERSONALITY_MIN):
        for side in ("after", "before"):
            values = np.array([n[side][i] for n in null])
            found.append(((real[side][i] - values.mean()) / values.std(), i, side))
    print(f"\nword, side | steadiness z | seeks | avoids\n---|---|---|---\n(half of them above {np.median([f[0] for f in found]):.1f})")
    for z, i, side in sorted(found, reverse=True)[:30]:
        row, count = (whole[i], seen[i]) if side == "after" else (whole[:, i], seen[:, i])
        order = np.argsort(-row)
        print(f"{label(text.types[i])} {side} | {z:.1f} | " + ", ".join(f"{text.types[j]} {count[j]:.0f}" for j in order[:PARTNERS_SHOWN]) + " | "
              + ", ".join(f"{text.types[j]} {count[j]:.0f}" for j in order[::-1][:PARTNERS_SHOWN]))


def reach(text, rng):
    """how far the influence of a word goes: held-out bits of 8 categories, pairs 1, 2, 3 words apart, less reordered text"""
    out = []
    for gap in (1, 2, 3):
        def gain(pages):
            a, b = text.pairs(pages[::2], gap), text.pairs(pages[1::2], gap)
            f = base_models(a)
            labels = exchange(a, expected_pairs(f, a), 8, rng)
            return (b * np.log2(adjusted(f, a, expected_pairs(f, a), labels, labels) / f)).sum() / b.sum()
        out.append(gain(text.pages) - np.mean([gain(text.reordered(rng)) for _ in range(2)]))
    return out


def main():
    rng = np.random.default_rng(SEED)
    texts = {"Voynich B": voynich("B"), "Voynich B, one-sign words joined": voynich("B", True), "Voynich A": voynich("A"),
             "Voynich A, one-sign words joined": voynich("A", True), "Voynich B, prefixes merged": voynich("B", True, True), "Voynich A, prefixes merged": voynich("A", True, True),
             "Latin (Caesar)": sampled(latin_lines()), "Chinese (西遊記)": sampled(chinese_lines())}
    texts = {n: Text(p) for n, p in texts.items()}
    names = ["junction"] + [f"{k} categories{j}" for k in CATEGORIES for j in ("", " + junction")]
    print("## 1 Bits per word saved on unseen pages, less the same in page-wise reordered text\n\ntext | words | " + " | ".join(names) + "\n" + "---|" * (len(names) + 1) + "---")
    for n, t in texts.items():
        real, null = held_out(t, t.pages, CATEGORIES, rng), held_out(t, t.reordered(rng), CATEGORIES, rng)
        print(f"{n} | {sum(t.counts.values())} | " + " | ".join(f"{real[m] - null[m]:+.3f}" for m in names), flush=True)
    print("\n## 2 Reach: bits saved by 8 categories 1, 2 and 3 words apart, less reordered text\n")
    for n, t in texts.items():
        print(f"- {n}: " + ", ".join(f"{g:+.3f}" for g in reach(t, rng)), flush=True)
    print("\n## 3 The categories")
    for n, t in texts.items():
        for by_junction in (False, True):
            show_categories(t, f"{n}, {'beyond the junction' if by_junction else 'neighbours as they are'}", by_junction, rng)
    print("\n## 4 Words with steady neighbours of their own, beyond frequency and junction")
    for n in ("Voynich B, one-sign words joined", "Voynich A, one-sign words joined", "Latin (Caesar)"):
        print(f"\n### {n}")
        personalities(texts[n], rng, (lambda w: f"{w} {glyphs(w)}" if w.isalpha() else w) if n.startswith("V") else str)


if __name__ == "__main__":
    main()
