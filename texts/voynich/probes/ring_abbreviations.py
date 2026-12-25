#!/usr/bin/env python3
"""Isidore's "write the next letter" for the ring signs + ordinary Latin handwriting for the signs missing from the ring
(user: E and I are to be sought in the parts of ring signs 13-15): e = E, i strokes = I N M, 9 = -us at the end, con- at the start.
Lists the Latin words; side note: the same with every other turn of the ring, handwriting signs unchanged."""
import re
from collections import Counter

from read_aloud import eva_to_unicode
from ring_mapping import LATIN, homed_table, latin_words
from voynich_corpus import tokens

SHIFT, SHORTEST, ATTESTED, TOP = 1, 3, 3, 60
HANDWRITING = [(r"^y(?=.)", "CON"), (r"y$", "US"), (r"i*iin", "M"), (r"in", "N"), (r"i", "I"), (r"e+", "E")]
UNITS = [(r"[cs]h", "c")]
SAMPLES = [("f1r", 1), ("f3r", 1), ("f78r", 1), ("f103r", 1)]
SAMPLE_LINES = 4

latin = Counter({w: n for w, n in latin_words().items() if n >= ATTESTED and len(w) >= SHORTEST})
words = Counter(t.word for t in tokens())


def spell(word, table, handwriting=HANDWRITING):
    for pattern, letters in handwriting + UNITS:
        word = re.sub(pattern, letters, word)
    return "".join(c if c.isupper() else table.get(c, "?") for c in re.findall(r"@\d+;|.", word))


def hits(shift):
    table = homed_table(shift)
    return Counter({(w, s): n for w, n in words.items() if (s := spell(w, table)) in latin})


def show():
    table = homed_table(SHIFT)
    print("letters:", " ".join(f"{s}={l}" for s, l in table.items()), "| e=E i=I in=N iin=M y=US/CON")
    print("30 commonest:", " ".join(f"{w}={spell(w, table)}" for w, _ in words.most_common(30)))
    found = hits(SHIFT)
    print(f"\nLatin words: {found.total()} of {words.total()}, {len({s for _, s in found})} different")
    print("  " + " ".join(f"{w}={s} {n}x" for (w, s), n in found.most_common(TOP)))
    print("\nside note, by turn (words / different Latin words): "
          + " ".join(f"{t}:{(h := hits(t)).total()}/{len({s for _, s in h})}" for t in range(len(LATIN))))
    ends = Counter()
    for w, n in words.items():
        ends[spell(w, table)[-3:]] += n
    print("endings:", " ".join(f"-{s} {100 * n / words.total():.0f}%" for s, n in ends.most_common(12)))
    glyph = eva_to_unicode()
    lines = {}
    for t in tokens():
        if t.locus == "P":
            lines.setdefault((t.folio, t.line), []).append(t.word)
    for folio, first in SAMPLES:
        for key in sorted(k for k in lines if k[0] == folio and k[1] >= first)[:SAMPLE_LINES]:
            print(f"\n{key[0]}.{key[1]}  {' '.join(''.join(glyph.get(c, c) for c in w) for w in lines[key])}\n   {' '.join(lines[key])}"
                  f"\n   {' '.join(spell(w, table) for w in lines[key])}")


if __name__ == "__main__":
    show()
