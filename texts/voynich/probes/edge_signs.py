#!/usr/bin/env python3
"""How special are the ring's signs at word edges? For every sign: share of its uses at word start, at word end,
alone (one-sign word), in the middle; on the f57v ring or not. Paragraph text, signs as in seed_words.SIGN."""
import sys
from collections import Counter

from ring_mapping import RING
from seed_words import SIGN
from voynich_corpus import tokens

MIN_USES = 100
ON_RING = {s for signs in RING for s in ([signs] if signs.startswith("@") else signs)}


def main():
    places, total = Counter(), Counter()
    for t in tokens():
        if t.locus != "P":
            continue
        signs = SIGN.findall(t.word)
        for i, s in enumerate(signs):
            where = "alone" if len(signs) == 1 else "start" if i == 0 else "end" if i == len(signs) - 1 else "middle"
            places[s, where] += 1
            total[s] += 1
    rows = []
    for s, n in total.items():
        if n >= MIN_USES:
            share = {w: places[s, w] / n for w in ("start", "end", "alone", "middle")}
            rows.append((share["start"] + share["end"] + share["alone"], s, n, share))
    print(f"{'sign':6}{'ring':>5}{'uses':>7}{'start':>7}{'end':>7}{'alone':>7}{'middle':>8}{'edge':>7}")
    for edge, s, n, share in sorted(rows, reverse=True):
        print(f"{s:6}{'yes' if s in ON_RING else '':>5}{n:7}" + "".join(f"{share[w]:7.0%}" for w in ("start", "end", "alone")) + f"{share['middle']:8.0%}{edge:7.0%}")
    for label, test in (("on ring", lambda s: s in ON_RING), ("off ring", lambda s: s not in ON_RING)):
        chosen = [(n, share) for _, s, n, share in rows if test(s)]
        uses = sum(n for n, _ in chosen)
        print(f"{label}: {len(chosen)} signs, edge share weighted by use {sum(n * (1 - sh['middle']) for n, sh in chosen) / uses:.0%}")


if __name__ == "__main__":
    sys.exit(main())
