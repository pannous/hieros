"""Two forms of one letter, or two letters? If the writer picks f or p freely, the word around the gallows must not matter.
Frame = the word with its gallows blanked. The spread of the pair's share over frames (chi-square) is compared with
the same tokens after shuffling the gallows inside each page; the same is done for k and t, and for the neighbour signs."""
import random
import sys
from collections import Counter, defaultdict

from voynich_corpus import tokens

PAIRS = ("fp", "kt")
ROUNDS = 2000
MIN_FRAME = 5
SHOWN = 14
SEED = 17
POWER_SAMPLES = 100  # k/t samples cut down to the size of f/p, to see whether so few words could show a word effect
POWER_ROUNDS = 200
CLEAR = 0.05
GAP = "_"


def occurrences(pair, first_lines_only):
    """(page, frame, previous sign, next sign, gallows) for words holding exactly one sign of the pair"""
    rows = []
    for t in tokens():
        if t.locus != "P" or (first_lines_only and not t.para_start):
            continue
        places = [i for i, sign in enumerate(t.word) if sign in pair]
        if len(places) == 1:
            i = places[0]
            word = f"^{t.word}$"
            rows.append((t.folio, t.word[:i] + GAP + t.word[i + 1:], word[i], word[i + 2], t.word[i]))
    return rows


def spread(keys, signs, target, share):
    seen, hits = Counter(keys), Counter(k for k, s in zip(keys, signs) if s == target)
    return sum((hits[k] - n * share) ** 2 / (n * share * (1 - share)) for k, n in seen.items() if n >= MIN_FRAME)


def shuffled_in_pages(pages, signs, rng):
    by_page = defaultdict(list)
    for i, page in enumerate(pages):
        by_page[page].append(i)
    result = list(signs)
    for places in by_page.values():
        values = [signs[i] for i in places]
        rng.shuffle(values)
        for i, value in zip(places, values):
            result[i] = value
    return result


def report(pair, first_lines_only):
    rng = random.Random(SEED)
    pages, frames, before, after, signs = zip(*occurrences(pair, first_lines_only))
    target = pair[0]
    share = signs.count(target) / len(signs)
    print(f"\n## {pair[0]} or {pair[1]}, {'paragraph-first lines' if first_lines_only else 'all paragraph text'}: "
          f"{len(signs)} words, {target} {share:.0%}")
    shuffles = [shuffled_in_pages(pages, signs, rng) for _ in range(ROUNDS)]
    for name, keys in (("frame", frames), ("sign before", before), ("sign after", after)):
        real = spread(keys, signs, target, share)
        chance = [spread(keys, s, target, share) for s in shuffles]
        as_large = sum(c >= real for c in chance) / ROUNDS
        print(f"  {name}: spread {real:.1f}, shuffled mean {sum(chance) / ROUNDS:.1f}, share as large {as_large:.4f}")
        seen, hits = Counter(keys), Counter(k for k, s in zip(keys, signs) if s == target)
        print("    " + ", ".join(f"{k} {hits[k]}/{n} {hits[k] / n:.0%}" for k, n in seen.most_common(SHOWN)))


def power(pair, control, first_lines_only):
    """How often the frame effect of the control pair shows up in samples as small and as lopsided as the pair's"""
    rng = random.Random(SEED)
    rows, control_rows = occurrences(pair, first_lines_only), occurrences(control, first_lines_only)
    size, rare = len(rows), sum(r[-1] == pair[0] for r in rows)
    groups = [[r for r in control_rows if r[-1] == sign] for sign in control]
    for name, rarer, commoner in (("k as the rare sign", *groups), ("t as the rare sign", *groups[::-1])):
        found = 0
        for _ in range(POWER_SAMPLES):
            sample = rng.sample(rarer, rare) + rng.sample(commoner, min(size - rare, len(commoner)))
            pages, frames, _, _, signs = zip(*sample)
            target = rarer[0][-1]
            share = signs.count(target) / len(signs)
            real = spread(frames, signs, target, share)
            chance = [spread(frames, shuffled_in_pages(pages, signs, rng), target, share) for _ in range(POWER_ROUNDS)]
            found += sum(c >= real for c in chance) / POWER_ROUNDS < CLEAR
        print(f"  {name}: word effect found in {found} of {POWER_SAMPLES} samples of {size}")


def across_space(pair):
    """Words that open with the pair, by the last sign of the word before in the same line: a pen effect needs contact, a sound effect does not"""
    rng = random.Random(SEED)
    rows, previous = [], None
    for t in tokens():
        if t.locus == "P" and t.word[0] in pair and previous and (previous.folio, previous.line) == (t.folio, t.line) and not t.after_gap:
            rows.append((t.folio, previous.word[-1], t.word[0]))
        previous = t
    pages, endings, signs = zip(*rows)
    share = signs.count(pair[0]) / len(signs)
    print(f"\n## {pair[0]} or {pair[1]} at the word start, by the end of the word before: {len(rows)} words, {pair[0]} {share:.0%}")
    seen, hits = Counter(endings), Counter(e for e, s in zip(endings, signs) if s == pair[0])
    shuffles = [Counter(e for e, s in zip(endings, shuffled_in_pages(pages, signs, rng)) if s == pair[0]) for _ in range(ROUNDS)]
    for ending, n in seen.most_common(SHOWN):
        if n >= MIN_FRAME:
            as_large = sum(c[ending] >= hits[ending] for c in shuffles) / ROUNDS
            print(f"  after {ending}: {hits[ending]}/{n} {hits[ending] / n:.0%}, shuffled {sum(c[ending] for c in shuffles) / ROUNDS / n:.0%}, share as large {as_large:.4f}")


def main():
    for pair in PAIRS:
        for first_lines_only in (True, False):
            report(pair, first_lines_only)
    for pair in PAIRS:
        across_space(pair)
    print("\n## Could so few words show it? k/t cut down to f/p, all paragraph text")
    power(*PAIRS, False)


if __name__ == "__main__":
    sys.exit(main())
