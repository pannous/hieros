#!/usr/bin/env python3
"""Syllables without a full vowel (zi, shi, er, ng, m) in every dialect table we have, beside our bare pieces s, ch/sh, l, y (user 2026-12-26:
"measure for all different dialects including our unknown language dialect"). Shares of all syllables in old medical texts.
Our side: pieces of the Chinese syllable split (syllable_count.py), front marks o-, qo- and y- left out.
usage: PYTHONPATH=. python3 vowelless_dialects.py > vowelless_dialects.out"""
import re
from collections import Counter
from multiprocessing import Pool

from bath_homophones import TEXTS
from chinese_varieties import CORE, FOLDER, HISTORICAL, readings
from entropy_languages import DATA, HAN, body
from syllable_count import MEDICAL, WORDS, without_mark

MIN_CHARACTERS, MIN_COVERAGE, SHOWN = 1500, .7, 25
APICAL = "[ɿʅʮʯɨ]"
KINDS = {"s": rf"(s|z|ʂ|ʐ|ʃ|ʒ|ɕ|θ|ɬ){APICAL}+", "ts": rf"(ts|dz|ʦ|ʣ|tʂ|dʐ|tʃ|dʒ|ʧ|tθ)[ʰh]?{APICAL}+", "l": r"[øʔɦ]?(l|ɭ|ɻ|ɹ|ɚ|əl|əɭ|ər|əɻ|er|ɐr|ɝ)[̩]?", "ŋ": r"[øʔɦ]?(ŋ|m|n|ng)[̩]?"}
OURS = {"s": ("s",), "ts": ("ch", "sh"), "l": ("l",), "ŋ": ("y",)}
COUNTS = Counter(c for name in MEDICAL for run in HAN.findall(body(DATA / TEXTS[name])) for c in run)


def shares(job):
    name, table = job
    try:
        sounds = readings(table)
    except (UnicodeDecodeError, ValueError, IndexError, KeyError) as error:
        return name, f"{type(error).__name__}"
    known = {c: n for c, n in COUNTS.items() if sounds.get(c)}
    total = sum(known.values())
    if len(sounds) < MIN_CHARACTERS or total < MIN_COVERAGE * COUNTS.total():
        return name, "too few characters"
    hits = {k: Counter({c: n for c, n in known.items() if re.fullmatch(p, sounds[c])}) for k, p in KINDS.items()}
    return name, ({k: h.total() / total for k, h in hits.items()}, len({sounds[c] for c in known}), {k: " ".join(f"{c}{sounds[c]}" for c, _ in h.most_common(3)) for k, h in hits.items()})


def our_shares():
    pieces, places = Counter(), Counter()
    for w in WORDS:
        parts = without_mark(w)
        parts = parts[1:] if parts[0] == "y" and len(parts) > 1 else parts
        pieces.update(parts)
        for i, x in enumerate(parts):
            places[x, "alone" if len(parts) == 1 else "first" if not i else "last" if i == len(parts) - 1 else "middle"] += 1
    total = pieces.total()
    for kind, signs in OURS.items():
        print(f"  {'/'.join(signs):6} as {kind:3} {sum(pieces[x] for x in signs) / total:.1%}   " + "  ".join(f"{w} {sum(places[x, w] for x in signs) / total:.1%}" for w in ("alone", "first", "middle", "last")))
    return {kind: sum(pieces[x] for x in signs) / total for kind, signs in OURS.items()}, len(pieces)


def row(name, result):
    share, kinds, examples = result
    print(f"  {name[:44]:44} " + "  ".join(f"{k} {share[k]:5.1%}" for k in KINDS) + f"  {kinds:4} syllables without tone   " + " | ".join(filter(None, examples.values())))


def main():
    print("## Our text")
    ours, _ = our_shares()
    named = CORE | HISTORICAL
    jobs = list(named.items()) + [(p.stem, p.name) for p in sorted(FOLDER.glob("*.tsv")) if p.name not in named.values()]
    with Pool() as pool:
        results = pool.map(shares, jobs, chunksize=8)
    usable = [(n, r) for n, r in results if not isinstance(r, str)]
    print(f"\n## Tables: {len(jobs)}, usable {len(usable)}, left out: " + ", ".join(f"{k} {n}" for k, n in Counter(r for _, r in results if isinstance(r, str)).items()))
    print("\n## Named varieties")
    for n, r in usable:
        if n in named:
            row(n, r)
    print("\n## All tables: share lowest, quarter, middle, three quarters, highest; how many reach ours")
    for k in KINDS:
        values = sorted(r[0][k] for _, r in usable)
        print(f"  {k:3} " + "  ".join(f"{values[int(q * (len(values) - 1))]:.1%}" for q in (0, .25, .5, .75, 1)) + f"   ours {ours[k]:.1%}, reached by {sum(v >= ours[k] for v in values)}")
    print("\n## Nearest in all four shares (sum of the differences)")
    for n, r in sorted(usable, key=lambda x: sum(abs(x[1][0][k] - ours[k]) for k in KINDS))[:SHOWN]:
        row(n, r)
    print("\n## Most bare l")
    for n, r in sorted(usable, key=lambda x: -x[1][0]["l"])[:8]:
        row(n, r)


if __name__ == "__main__":
    main()
