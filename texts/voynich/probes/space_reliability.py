#!/usr/bin/env python3
"""Follow-up of the fact 'lone s / r is the detached first sign of the next word' (notes/statistics.md): which word spaces
are unreliable? For every adjacent pair a b on a line whose joined form ab also occurs as a word, count split against
joined. Summed by junction (last sign of a | first sign of b) and by the first word, against the junction's
expectation; also where on the line the split forms stand, and how the vocabulary shrinks when the unreliable spaces
are closed."""
import random
import re
from collections import Counter

from eyeball_lists import WORD_SPLIT, glyphs
from voynich_corpus import CORPUS, LINE, clean

SIGN = re.compile(r"c[ktpf]h|[cs]h|.")
MIN_PAIRS, SHOWN = 8, 30
LONE = ("s", "r", "l", "d", "y", "o")


def lines():
    for raw in CORPUS.read_text().splitlines():
        if (m := LINE.match(raw)) and m.group(4).startswith("P"):
            words = [w for w in WORD_SPLIT.split(clean(m.group(6))) if w and w.isalpha()]
            if words:
                yield words


def main():
    all_lines = list(lines())
    vocabulary = Counter(w for ws in all_lines for w in ws)
    split, junction_pairs, junction_split, first_word, place = Counter(), Counter(), Counter(), Counter(), Counter()
    for words in all_lines:
        for i, (a, b) in enumerate(zip(words, words[1:])):
            junction = f"{SIGN.findall(a)[-1]}|{SIGN.findall(b)[0]}"
            junction_pairs[junction] += 1
            if vocabulary[a + b]:
                split[(a, b)] += 1
                junction_split[junction] += 1
                first_word[a] += 1
                if a in LONE:
                    place["line start" if i == 0 else "line end" if i == len(words) - 2 else "inside"] += 1
    total_split, total_pairs = sum(junction_split.values()), sum(junction_pairs.values())
    print(f"{total_split} of {total_pairs} adjacent pairs ({100 * total_split / total_pairs:.1f} %) also occur joined as one word")
    print("\n# junctions (end of word | start of next) by share of pairs that also exist joined")
    rows = [(junction_split[j] / n, j, n) for j, n in junction_pairs.items() if n >= 50]
    for share, j, n in sorted(rows, reverse=True)[:SHOWN]:
        print(f"  {j:8} {junction_split[j]:5}/{n:<6} {100 * share:5.1f} %")
    print("\n# split pairs: written apart vs written as one word (pairs seen 8+ times apart)")
    rows = [(n / (n + vocabulary[a + b]), a, b, n) for (a, b), n in split.items() if n >= MIN_PAIRS]
    for share, a, b, n in sorted(rows, key=lambda r: -r[3])[:SHOWN]:
        print(f"  {a:>8} {b:<8} apart {n:4}  joined {a + b:12} {vocabulary[a + b]:4}  {glyphs(a)} {glyphs(b)}")
    print("\n# where a lone sign (s r l d y o) stands when its pair also exists joined:", dict(place))
    closed = Counter()
    for words in all_lines:
        out = [words[0]]
        for b in words[1:]:
            if out[-1] in LONE and vocabulary[out[-1] + b]:
                out[-1] += b
            else:
                out.append(b)
        closed.update(out)
    print(f"\n# closing the spaces after lone signs: {sum(vocabulary.values())} -> {sum(closed.values())} words, "
          f"{len(vocabulary)} -> {len(closed)} types; lone-sign words left: "
          + ", ".join(f"{s} {vocabulary[s]}->{closed[s]}" for s in LONE))



HARD_ENDINGS = ("y", "n", "m")


def units(words, hard=HARD_ENDINGS):
    """words merged until one ends in a hard ending (the line end closes a unit too)"""
    out, current = [], ""
    for w in words:
        current += w
        if w.endswith(hard):
            out.append(current)
            current = ""
    return out + ([current] if current else [])


def profile(name, unit_lines):
    tokens = [u for us in unit_lines for u in us]
    counts = Counter(tokens)
    singles = sum(1 for n in counts.values() if n == 1)
    length = sum(map(len, tokens)) / len(tokens)
    print(f"  {name:38} {len(tokens):6} tokens {len(counts):6} types  mean length {length:4.1f}  "
          f"once-only types {100 * singles / len(counts):4.1f} %  top: {', '.join(f'{u} {n}' for u, n in counts.most_common(8))}")


def hard_units():
    rng = random.Random(4)
    all_lines = list(lines())
    soft_share = sum(w.endswith(HARD_ENDINGS) for ws in all_lines for w in ws) / sum(map(len, all_lines))
    print(f"\n# units up to a hard ending (y n m); {100 * soft_share:.0f} % of words end hard")
    profile("plain words", all_lines)
    profile("units up to y/n/m", [units(ws) for ws in all_lines])
    profile("same, words shuffled in the line first", [units(rng.sample(ws, len(ws))) for ws in all_lines])
    cut_random = []
    for ws in all_lines:
        out, current = [], ""
        for w in ws:
            current += w
            if rng.random() < soft_share:
                out.append(current)
                current = ""
        cut_random.append(out + ([current] if current else []))
    profile("same number of cuts, at random words", cut_random)



UNIT_KEYS = ("shifted, e = E", "shifted, e = E, a = O", "unshifted, e = E, o = O", "unshifted, e-run = E, o = O, a = A")


def unit_latin():
    """units up to a hard ending read through the key as ONE Latin word each (forwards and mirrored)"""
    from gap_vowels import KEYS, read
    from mirror_page import as_v
    from ring_mapping import latin_words
    latin = {w.lower(): n for w, n in latin_words().items() if len(w) >= 3}
    rng = random.Random(5)
    all_lines = list(lines())
    real = [u for ws in all_lines for u in units(ws)]
    mixed = [u for ws in all_lines for u in units(rng.sample(ws, len(ws)))]
    print("\n# units up to y/n/m read as one Latin word each (3+ letters, any Vulgate word)")
    for key_name in UNIT_KEYS:
        for mirrored in (False, True):
            def latin_of(unit):
                r = read(unit, KEYS[key_name])
                return r[::-1] if mirrored else r
            hits = Counter(latin_of(u) for u in real if latin_of(u) in latin)
            control = sum(1 for u in mixed if latin_of(u) in latin)
            print(f"  {key_name:36} {'mirrored' if mirrored else 'forwards':9} real {sum(hits.values()):5}  shuffled {control:5}  "
                  f"longest: {as_v(', '.join(f'{w} {hits[w]}' for w in sorted(hits, key=lambda w: (-len(w), -hits[w]))[:10]))}")


if __name__ == "__main__":
    main()
    hard_units()
    unit_latin()
