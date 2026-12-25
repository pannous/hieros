#!/usr/bin/env python3
"""Read only the word bodies with the f57v ring, after taking off what tonight's rules explain:
the line-start mark y/d/s/t before ch/sh/a/o bodies, the prefix qo-/o-/y- (chosen by the ending before),
and the hiatus d- before a-/o- bodies after -y/-l/-o (probes/break_sign.py). Bodies are spelled with the ring
(line before, ring_mapping.homed_table) forwards and backwards. Latin check: share of bodies of 3+ letters within one
letter of a Latin Bible word (fuzzy), against the same with the ring letters stirred among signs (STIRS draws)."""
import random
import re
import sys
from collections import defaultdict

from ring_mapping import homed_table, latin_words, spell
from seed_words import close
from voynich_corpus import split_prefix, tokens

SHOWN_LINES = 10
STIRS = 20
VOWEL_BODY = re.compile(r"[ao]")
VOWEL_ENDING = ("y", "l", "o")
LINE_MARK = re.compile(r"^[ydst](?=c?[cs]h|[ao])")
TOP_LATIN = 3000


def bodies(lines):
    out = []
    for toks in lines:
        words, before = [], ""
        for i, t in enumerate(toks):
            w = t.word
            if i == 0 and not t.para_start:
                w = LINE_MARK.sub("", w)
            w = split_prefix(w)[1]
            if w.startswith("d") and VOWEL_BODY.match(w[1:2] or "-") and before.endswith(VOWEL_ENDING):
                w = w[1:]
            words.append(w)
            before = t.word
        out.append(words)
    return out


def latin_share(spelled, latin):
    by_length = defaultdict(list)
    for word in latin:
        by_length[len(word)].append(word)
    long = [s for s in spelled if len(s) >= 3 and "?" not in s]
    hits = sum(any(close(s, w) for n in (len(s) - 1, len(s), len(s) + 1) for w in by_length[n]) for s in long)
    return hits / max(len(long), 1)


def main():
    rng = random.Random(1)
    lines = defaultdict(list)
    for t in tokens():
        if t.locus == "P":
            lines[t.folio, t.line].append(t)
    keys = list(lines)
    table = homed_table(1)
    latin = [w for w, _ in latin_words().most_common(TOP_LATIN) if len(w) >= 2]
    chosen = [lines[k] for k in keys[:SHOWN_LINES]] + [lines[k] for k in keys if k[0] == "f75r"][:SHOWN_LINES]
    for toks, words in zip(chosen, bodies(chosen)):
        print(f"{toks[0].folio}.{toks[0].line}")
        print("  EVA      " + " ".join(t.word for t in toks))
        print("  bodies   " + " ".join(words))
        print("  ring     " + " ".join(spell(w, table) for w in words))
        print("  backward " + " ".join(spell(w, table)[::-1] for w in words))
    sample = [w for words in bodies([lines[k] for k in rng.sample(keys, 400)]) for w in words]
    unique = sorted(set(sample))
    for direction, flip in (("forward", 1), ("backward", -1)):
        real = latin_share([spell(w, table)[::flip] for w in unique], latin)
        stirred = []
        for _ in range(STIRS):
            letters = list(table.values())
            rng.shuffle(letters)
            other = dict(zip(table, letters))
            stirred.append(latin_share([spell(w, other)[::flip] for w in unique], latin))
        stirred.sort()
        print(f"{direction}: {real:.1%} of {len(unique)} body kinds near a Latin word; stirred ring {stirred[0]:.1%}-{stirred[-1]:.1%}")


if __name__ == "__main__":
    sys.exit(main())
