#!/usr/bin/env python3
"""Long labels only (user, 2026-12-25): a label has no word before it, so whatever the word before changes in running
text (qo-/ch-/sh- give way to o- in labels) is absent; short labels carry too little, so only labels of MIN_SIGNS signs
or more (multi-word labels joined) are read. Each is printed with its glyphs and read forwards through the shifted
ring (front o- dropped) and mirrored through the filled key (mirror_page.read); Latin words of 4+ letters are
capitalised (mirror_page.spot). For the eye only, no score."""
import re
from collections import defaultdict

from eyeball_lists import SCHEMA_SHIFTED, glyphs, schema_spell
from mirror_page import KEYS, as_v, read, spot
from ring_mapping import latin_words
from voynich_corpus import tokens

MIN_SIGNS = 9
SIGN = re.compile(r"c[ktpf]h|[cs]h|@\d+;|.")
FRONT_O = re.compile(r"^(qo|o|y)")
FORWARD = {k: v for k, v in SCHEMA_SHIFTED.items()} | {"e": "", "h": "", "i": "i"}
MIRROR = list(KEYS.values())[-1]


def long_labels():
    labels = defaultdict(list)
    for t in tokens():
        if t.locus.startswith("L"):
            labels[(t.folio, t.line, t.locus_type)].append(t.word)
    for (folio, line, kind), words in labels.items():
        if len(SIGN.findall("".join(words))) >= MIN_SIGNS:
            yield folio, line, kind, words


def main():
    latin = {w.lower() for w in latin_words()}
    for folio, line, kind, words in long_labels():
        forward = "".join(schema_spell(FRONT_O.sub("", w), FORWARD) for w in words).lower()
        mirrored = "".join(read(w, MIRROR) for w in reversed(words))
        print(f"{folio}.{line:<3} {kind:3} {' '.join(words):28} {' '.join(glyphs(w) for w in words):18} "
              f"fwd {as_v(spot(forward, latin)):20} mirror {as_v(spot(mirrored, latin))}")


if __name__ == "__main__":
    main()
