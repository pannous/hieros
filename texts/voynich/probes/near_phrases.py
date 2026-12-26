#!/usr/bin/env python3
"""Phrases that come back almost the same: what does the scribe change? (night shift 2026-12-26, follow-up of phrases_across_spaces.py)
If every letter or syllable had many free spellings, a phrase would come back with small changes, and the changes would show which choices are free.
No list of free signs is needed: every stretch of WINDOWS words is laid beside every other one of the same hand, word by word. Two words score the more
bits the rarer it is that a word of the text comes so close (edit distance). Counted are pairs of lines above a score, beside the same words dealt
inside their line. Then the changes: which signs differ in the pairs, more often than in the dealt text?
Beside it Latin in words that look Voynich: one word a letter, a letter pair or a syllable, with front mark (qo o y or none), k/t and e/ee chosen freely.
usage: PYTHONPATH=. python3 near_phrases.py > near_phrases.out"""
import random
import re
from collections import Counter
from difflib import SequenceMatcher
from multiprocessing import Pool

import numpy as np

from free_spellings import LANGUAGES, eva, in_lines, one_sign, spelled, syllables
from letter_per_word import LANGUAGE
from own_or_next import FULL
from spell_key_without_x import LINES

SEED, DEALS, WINDOWS, BLOCK, CHANCE_PAIRS, SHOWN, CHANGES = 1, 4, (4, 6), 400, 40, 14, 14
FRONTS = ["qo", "o", "y", ""]


def distances(kinds):
    """edit distance of every word to every other one"""
    longest = max(map(len, kinds))
    table = np.array([[ord(c) for c in w.ljust(longest, "\0")] for w in kinds])
    ends, rows = np.array([len(w) for w in kinds]), []
    for word in kinds:
        last = np.tile(np.arange(longest + 1), (len(kinds), 1))
        for i, sign in enumerate(word, 1):
            now = np.empty_like(last)
            now[:, 0] = i
            best = np.minimum(last[:, 1:] + 1, last[:, :-1] + (table != ord(sign)))
            for k in range(longest):
                now[:, k + 1] = np.minimum(best[:, k], now[:, k] + 1)
            last = now
        rows.append(last[np.arange(len(kinds)), ends])
    return np.array(rows)


def closeness(kinds, counts):
    """bits: how rarely a running word comes as close to this one"""
    far = distances(kinds)
    share = np.array([np.bincount(row, counts, minlength=far.max() + 1) for row in far]).cumsum(1) / counts.sum()
    bits = -np.log2(share[np.arange(len(kinds))[:, None], far].clip(1e-9))
    return np.minimum(bits, bits.T).astype(np.float32)


def close_pairs(lines, number, bits, window, least):
    """(score, line, place, line, place), the best stretch of every pair of lines"""
    spots = [(i, k) for i, line in enumerate(lines) for k in range(len(line) - window + 1)]
    words = np.array([[number[w] for w in lines[i][k:k + window]] for i, k in spots])
    owner, best = np.array([i for i, _ in spots]), {}
    for start in range(0, len(spots), BLOCK):
        here = words[start:start + BLOCK]
        score = sum(bits[here[:, k][:, None], words[None, :, k]] for k in range(window))
        for a, b in zip(*np.nonzero((score >= least) & (owner[start:start + BLOCK, None] < owner[None]))):
            pair, found = (owner[start + a], owner[b]), (float(score[a, b]), *spots[start + a], *spots[b])
            best[pair] = max(best.get(pair, (0,)), found)
    return sorted(best.values(), reverse=True)


def changes(lines, pairs, window):
    out = Counter()
    for _, i, k, j, m in pairs:
        for a, b in zip(lines[i][k:k + window], lines[j][m:m + window]):
            for kind, p, q, r, s in SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
                if kind != "equal":
                    out[" / ".join(sorted((eva(a[p:q]) or "-", eva(b[r:s]) or "-")))] += 1
    return out


def measured(job):
    name, lines, places = job
    rng = random.Random(SEED)
    count = Counter(w for line in lines for w in line)
    kinds = sorted(count)
    number, bits = {w: i for i, w in enumerate(kinds)}, closeness(kinds, np.array([count[w] for w in kinds]))
    dealt, out = [[rng.sample(line, len(line)) for line in lines] for _ in range(DEALS)], [f"\n## {name}: {len(kinds)} different words"]
    for window in WINDOWS:
        least = 5. * window
        chance = [close_pairs(d, number, bits, window, least) for d in dealt]
        scores = sorted((p[0] for c in chance for p in c), reverse=True)
        cut = scores[min(CHANCE_PAIRS * DEALS, len(scores)) - 1] if scores else least
        found = close_pairs(lines, number, bits, window, cut)
        tops = [cut, cut + window / 2, cut + window]
        out.append(f"{window} words: " + "   ".join(f"from {t:4.1f} bits {sum(p[0] >= t for p in found):5} pairs, dealt {sum(s >= t for s in scores) / DEALS:6.1f}" for t in tops))
        if window == WINDOWS[0]:
            own, by_chance = changes(lines, found, window), Counter()
            for d, c in zip(dealt, chance):
                by_chance += changes(d, [p for p in c if p[0] >= cut], window)
            scale = sum(own.values()) / max(sum(by_chance.values()), 1)
            out.append("  changes (dealt text, same total): " + "   ".join(f"{x} {n} ({by_chance[x] * scale:.0f})" for x, n in own.most_common(CHANGES)))
            out += [f"    {s:4.1f}  " + "  |  ".join(f"{'.'.join(map(str, places[a]))} {' '.join(map(eva, lines[a][b:b + window]))}" for a, b in ((i, k), (j, m)))
                    for s, i, k, j, m in found[:SHOWN]]
    return "\n".join(out)


def in_voynich_words(units, shape, cores, rng):
    """the commonest unit gets the commonest word body; front mark, k/t and e/ee are chosen anew every time"""
    core = {u: cores[i % len(cores)] for i, (u, _) in enumerate(Counter(units).most_common())}
    vary = lambda w: rng.choice(FRONTS) + "".join(rng.choice("kt") if c == "t" else rng.choice(("e", "ee")) if c == "e" else c for c in w)
    return in_lines([vary(core[u]) for u in units], shape)


def main():
    rng, jobs = random.Random(SEED), []
    for hand in "AB":
        places = [p for p, line in LINES.items() if LANGUAGE[p[0]] == hand and len(line) > 1]
        lines = [[one_sign(w) for w in LINES[p]] for p in places]
        jobs.append((f"Voynich {hand}", lines, places))
        cores = [w for w, _ in Counter(re.sub("e+", "e", re.sub("^(qo|o|y)", "", w).replace("k", "t")) for line in lines for w in line).most_common() if w]
        size, plain = sum(map(len, lines)), spelled(LANGUAGES["Latin"], FULL)
        for name, units in (("a word a letter", list(plain[:size])), ("a word a letter pair", re.findall("..", plain[:2 * size])), ("a word a syllable", syllables("Latin")[:size])):
            jobs.append((f"Latin, {name}, as long as {hand}", in_voynich_words(units, lines, cores, rng), places))
    with Pool(4) as pool:
        for text in pool.imap(measured, jobs):
            print(text, flush=True)


if __name__ == "__main__":
    main()
