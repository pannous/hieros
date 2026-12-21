#!/usr/bin/env python3
"""Do the labels of one diagram recur elsewhere as captions (e.g. star-circle names as herbal plant captions)?

For every word of the source labels: where else it occurs, overall, in a target section (default herbal), and in caption
positions there: a label, the first word of a page, the first word of a paragraph. The same counts for random words of
matched corpus frequency give the expectation (permutation p).

usage: label_reuse.py SOURCE_FOLIO_REGEX [--locus REGEX] [--target I] [--min-glyphs N] [--rounds N]
  e.g. label_reuse.py 'f67r1' --locus R        (12 sector labels)
       label_reuse.py 'f68r[123]' --locus L    (star labels)"""
import argparse
import random
import re
from collections import Counter, defaultdict

from voynich_corpus import glyphs, tokens

FREQUENCY_TOLERANCE = 0.25  # matched words have a corpus count within ±25 % (at least ±1)
SEED = 1


def caption_kinds(token, first_of_page):
    kinds = []
    if token.locus == "L":
        kinds.append("label")
    if first_of_page:
        kinds.append("page-initial")
    if token.para_start and token.line_pos in ("first", "only"):
        kinds.append("paragraph-initial")
    return kinds


def profile(all_tokens, source):
    """per word: count outside the source pages, count in the target section, count per caption kind there"""
    stats = defaultdict(Counter)
    seen_pages = set()
    for t in all_tokens:
        first_of_page = t.folio not in seen_pages
        seen_pages.add(t.folio)
        if source.fullmatch(t.folio):
            continue
        stats[t.word]["elsewhere"] += 1
        stats[t.word]["section " + t.I] += 1
        for kind in caption_kinds(t, first_of_page):
            stats[t.word][f"{kind} {t.I}"] += 1
    return stats


def totals(words, stats, keys):
    return {k: sum(stats[w][k] for w in words) for k in keys}


def matched_sample(words, stats, pool_by_count, rng):
    sample = []
    for w in words:
        n = stats[w]["elsewhere"]
        lo, hi = n - max(1, round(n * FREQUENCY_TOLERANCE)), n + max(1, round(n * FREQUENCY_TOLERANCE))
        candidates = [c for count in range(max(lo, 0), hi + 1) for c in pool_by_count.get(count, ())]
        sample.append(rng.choice(candidates) if candidates else w)
    return sample


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("source")
    parser.add_argument("--locus", default="[LR]")
    parser.add_argument("--target", default="H", help="illustration type of the target section (H herbal, P pharma …)")
    parser.add_argument("--min-glyphs", type=int, default=2, help="skip shorter label words (single-glyph key columns)")
    parser.add_argument("--rounds", type=int, default=2000)
    args = parser.parse_args()
    rng = random.Random(SEED)
    source = re.compile(args.source)
    all_tokens = list(tokens())
    labels = [t for t in all_tokens if source.fullmatch(t.folio) and re.fullmatch(args.locus, t.locus)]
    words = list(dict.fromkeys(t.word for t in labels if len(glyphs(t.word)) >= args.min_glyphs))
    stats = profile(all_tokens, source)
    target = args.target
    keys = ["elsewhere", f"section {target}", f"label {target}", f"page-initial {target}", f"paragraph-initial {target}"]

    print(f"{len(words)} label words from {args.source} (locus {args.locus}); target section {target}\n")
    print(f"  {'word':14}" + "".join(f"{k:>22}" for k in keys) + "   target pages")
    pages_by_word = defaultdict(list)
    seen = set()
    for t in all_tokens:
        if t.word in words and t.I == target and not source.fullmatch(t.folio):
            pages_by_word[t.word].append(t.folio)
        seen.add(t.folio)
    for w in words:
        pages = " ".join(f"{p}×{n}" if n > 1 else p for p, n in Counter(pages_by_word[w]).items())
        print(f"  {w:14}" + "".join(f"{stats[w][k]:>22}" for k in keys) + f"   {pages[:70]}")

    used = [w for w in words if stats[w]["elsewhere"]]
    observed = totals(used, stats, keys[1:])
    pool_by_count = defaultdict(list)
    for w, s in stats.items():
        if w not in words:
            pool_by_count[s["elsewhere"]].append(w)
    null = [totals(matched_sample(used, stats, pool_by_count, rng), stats, keys[1:]) for _ in range(args.rounds)]
    print(f"\n  {len(used)} of {len(words)} label words occur outside the source; against frequency-matched random words:")
    for k in keys[1:]:
        values = [n[k] for n in null]
        mean = sum(values) / len(values)
        p_high = (1 + sum(v >= observed[k] for v in values)) / (1 + len(values))
        p_low = (1 + sum(v <= observed[k] for v in values)) / (1 + len(values))
        print(f"  {k:24} observed {observed[k]:5}  expected {mean:7.1f}  p(≥) {p_high:.3f}  p(≤) {p_low:.3f}")


if __name__ == "__main__":
    main()
