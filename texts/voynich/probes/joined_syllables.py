#!/usr/bin/env python3
"""Are the many rare Voynich words two common words written together, as two Chinese syllables without a space would be?
(user's choice 2026-12-30 "Words of two syllables"; spellings joined as in page_habit.py, Currier B running text)
1. how many rare words cut into two common ones, against made-up words with the same sign order (sign chain of order 2)
2. do the two parts also stand side by side as separate words, in this order, more than in stirred lines or turned round?
3. Chinese with a share of its syllables written in pairs: does it give the kinds, bits and once-only words of the Voynich?
usage: PYTHONPATH=. python3 joined_syllables.py   (writes joined_syllables.out)"""
import random
import re
import statistics
from collections import Counter, defaultdict
from pathlib import Path

from freq_candidates import setup
from genre_patterns import HAN, genre_text, glyphs
from page_habit import JOINED, OLD_VARIETIES, VARIETIES, VARIETY_NAMES, entropy_and_kinds, tones
from voynich_corpus import tokens

COMMON = 400        # so many of the commonest words count as possible syllables
RARE = 2            # a word seen at most this often is rare
PART_LEAST = 2      # signs a part needs
JOIN_SHARES = (0, 0.05, 0.1, 0.2, 0.3)
TEST_SHARE = 0.1    # Chinese with this share of pairs goes through the cutting test too
LINE = 9            # written words in a line of the Chinese
STIRS = 100
SHOWN = 60
SEED = 1
OUT = Path(__file__).with_suffix(".out")


def core(word):
    for _, pattern, new in JOINED:
        word = re.sub(pattern, new, word) if pattern else word
    return word


def cuts(word, common):
    return [(word[:k], word[k:]) for k in range(PART_LEAST, len(word) - PART_LEAST + 1) if word[:k] in common and word[k:] in common]


def sign_chain(words, rng, amount, known):
    """new words drawn sign by sign, each sign after the two before it"""
    follow = defaultdict(list)
    for w in words:
        padded = "^^" + w + "$"
        for k in range(len(padded) - 2):
            follow[padded[k:k + 2]].append(padded[k + 2])
    made = set()
    while len(made) < amount:
        word = "^^"
        while word[-1] != "$":
            word += rng.choice(follow[word[-2:]])
        if word[2:-1] not in known:
            made.add(word[2:-1])
    return made


def beside(lines, pairs):
    seen = Counter(pair for line in lines for pair in zip(line, line[1:]))
    return sum(seen[p] for p in pairs)


def cutting_test(title, lines, rng):
    counts = Counter(w for line in lines for w in line)
    common = {w for w, _ in counts.most_common(COMMON)}
    rare = [w for w, n in counts.items() if n <= RARE and w not in common]
    split = {w: c for w in rare if (c := cuts(w, common))}
    by_length = Counter(map(len, rare))
    made = sorted(sign_chain(list(counts.elements()), rng, 20 * len(rare), set(counts)))
    made_split, made_total = Counter(), Counter()
    for w in made:
        made_total[len(w)] += 1
        made_split[len(w)] += bool(cuts(w, common))
    expected = sum(n * made_split[k] / made_total[k] for k, n in by_length.items() if made_total[k])
    out = [f"{title}: {len(counts)} different words, {len(rare)} of them rare (at most {RARE} times)",
           f"  rare words that cut into two of the {COMMON} commonest: {len(split)} = {len(split) / len(rare):.0%}; made-up words of the same lengths and sign order: {expected / len(rare):.0%}",
           "  by number of signs (rare words, cut in two, made-up): " + "; ".join(
               f"{k}: {by_length[k]}, {sum(len(w) == k for w in split) / by_length[k]:.0%}, {made_split[k] / made_total[k]:.0%}" for k in sorted(by_length) if by_length[k] >= 20 and made_total[k])]
    pairs = {c for found in split.values() for c in found}
    made_pairs = {c for w in made for c in cuts(w, common)} - pairs
    out += [f"  {'the two parts side by side as words':38}{'this order':>11}{'stirred':>9}{'turned round':>14}{'stirred':>9}"]
    stirred_lines = [[rng.sample(line, len(line)) for line in lines] for _ in range(STIRS)]
    for label, chosen in (("parts of real rare words", pairs), ("parts of made-up words only", made_pairs)):
        cells = []
        for wanted in (chosen, {(b, a) for a, b in chosen}):
            cells += [beside(lines, wanted), statistics.mean(beside(stirred, wanted) for stirred in stirred_lines)]
        out.append(f"  {label + f' ({len(chosen)})':38}{cells[0]:11}{cells[1]:9.0f}{cells[2]:14}{cells[3]:9.0f}")
    return [*out, ""], split, pairs


def one_sign_more(word, common):
    if word[1:] in common:
        return "one sign in front"
    if word[:-1] in common:
        return "one sign behind"
    return "one sign inside" if any(word[:k] + word[k + 1:] in common for k in range(1, len(word) - 1)) else "other"


def whole_lines(whole, counts, common, rng):
    """what the rare words are that do not cut in two, against made-up words of the same lengths"""
    lengths, real = Counter(map(len, whole)), Counter(one_sign_more(w, common) for w in whole)
    kinds, total = Counter(), Counter()
    for w in sorted(sign_chain(list(counts.elements()), rng, 20 * len(whole), set(counts))):
        if len(w) >= 2 * PART_LEAST and not cuts(w, common):
            kinds[len(w), one_sign_more(w, common)] += 1
            total[len(w)] += 1
    return ["", f"rare words that do not cut in two ({len(whole)}): a common word with"] + [
        f"  {kind:20}{n / len(whole):6.0%}   made-up {sum(m * kinds[k, kind] / total[k] for k, m in lengths.items() if total[k]) / len(whole):.0%}" for kind, n in real.most_common()]


def place_lines(places, counts, split):
    out = ["", "where the rare words stand (share of all words there)", f"  {'':34}{'words':>7}{'cut in two':>12}{'do not cut':>12}"]
    for label, chosen in (("first word of a line", lambda t: t.line_pos == "first"), ("inside", lambda t: t.line_pos == "mid"), ("last word of a line", lambda t: t.line_pos == "last"),
                          ("last word of a paragraph", lambda t: t.line_pos == "last" and t.para_end), ("last word, paragraph goes on", lambda t: t.line_pos == "last" and not t.para_end)):
        words = [core(t.word) for t in places if chosen(t)]
        cut = sum(w in split for w in words)
        rare = sum(counts[w] <= RARE for w in words)
        out.append(f"  {label:34}{len(words):7}{cut / len(words):12.1%}{(rare - cut) / len(words):12.1%}")
    return out


def main():
    rng = random.Random(SEED)
    rows = defaultdict(list)
    places = [t for t in tokens() if t.L == "B" and t.locus_type[0] == "P" and t.word.isalpha()]
    for t in places:
        rows[t.folio, t.line].append(t.word)
    written = defaultdict(Counter)
    lines = []
    for row in rows.values():
        lines.append([core(w) for w in row])
        for w in row:
            written[core(w)][w] += 1
    counts = Counter(w for line in lines for w in line)
    out, split, pairs = cutting_test("Voynich B, spellings joined", lines, rng)

    seen = Counter(pair for line in lines for pair in zip(line, line[1:]))
    first, second = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)

    def name(c):
        return written[c].most_common(1)[0][0]

    def show(w):
        return f"{w} {glyphs(w)}"

    out += ["", "commonest first parts:  " + ", ".join(f"{show(name(a))} {n}" for a, n in first.most_common(20)),
            "commonest second parts: " + ", ".join(f"{show(name(b))} {n}" for b, n in second.most_common(20)), "",
            "rare words whose parts stand side by side most often (as written | parts in their commonest spelling | places side by side)"]
    ranked = sorted(((max(seen[c] for c in found), w) for w, found in split.items()), reverse=True)
    for n, w in ranked[:SHOWN]:
        a, b = max(split[w], key=lambda c: seen[c])
        out.append(f"  {show(name(w)):40} {show(name(a))} + {show(name(b))}   {n}")

    whole = [w for w, n in counts.items() if n <= RARE and len(w) >= 2 * PART_LEAST and w not in split]
    out += ["", f"rare words that do not cut into two common ones ({len(whole)}), {SHOWN} drawn by lot: " + ", ".join(show(name(w)) for w in rng.sample(whole, SHOWN))]
    out += whole_lines(whole, counts, {w for w, _ in counts.most_common(COMMON)}, rng) + place_lines(places, counts, split)
    total = counts.total()
    out += ["", f"Chinese medical books with a share of the syllables written in pairs, {total} written words{'':8}{'kinds':>7}{'bits':>9}{'first 400':>10}{'once only':>10}",
            f"  {'Voynich B, spellings joined':72}{entropy_and_kinds(counts.elements())}"]
    sounds, tested = setup()[1], []
    characters = "".join(HAN.findall(genre_text("medical")))
    for v in OLD_VARIETIES:
        toned = tones(VARIETIES[v])
        for label, spell in (("", lambda c: str(sounds[c][v][0])), (" with tones", lambda c: str(sounds[c][v][0]) + str(toned.get(c, "")))):
            syllables = [spell(c) for c in characters if v in sounds.get(c, {})]
            for share in JOIN_SHARES:
                units, k = [], 0
                while len(units) < total and k < len(syllables) - 1:
                    size = 1 + (rng.random() < share)
                    units.append("".join(syllables[k:k + size]))
                    k += size
                out.append(f"  {VARIETY_NAMES[v] + label + f', {share:.0%} of the words pairs':72}{entropy_and_kinds(units)}")
                if share == TEST_SHARE:
                    tested += cutting_test(f"{VARIETY_NAMES[v]}{label}, {share:.0%} pairs", [units[n:n + LINE] for n in range(0, len(units), LINE)], rng)[0]
    out += ["", "the cutting test on this Chinese", *tested]
    OUT.write_text("\n".join(out) + "\n", encoding="utf8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
