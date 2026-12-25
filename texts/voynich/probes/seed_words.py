#!/usr/bin/env python3
"""Signal + filler idea: if most words are copies varied from nearby words (self-citation), the message may sit in the 'new' words.
A word is new on its page when no earlier word on that page is within edit distance 1 (signs, ch/sh one sign).
Prints how many words are new, where they sit in the line, and the new words of sample pages read with the shifted ring."""
import re
import sys
from collections import Counter, defaultdict

from ring_mapping import homed_table, spell
from read_aloud import eva_to_unicode
from voynich_corpus import tokens

SIGN = re.compile(r"c[ktpf]h|[cs]h|@\d+;|.")
SAMPLES, SHOWN = ["f1r", "f3r", "f78r", "f103r"], 40


def close(a, b):
    if abs(len(a) - len(b)) > 1:
        return False
    if len(a) == len(b):
        return sum(x != y for x, y in zip(a, b)) <= 1
    if len(a) > len(b):
        a, b = b, a
    return any(a == b[:i] + b[i + 1:] for i in range(len(b)))


def main():
    pages = defaultdict(list)
    for t in tokens():
        if t.locus == "P":
            pages[t.folio].append(t)
    new_at, all_at, new_pages = Counter(), Counter(), {}
    for folio, toks in pages.items():
        seen, new = [], []
        for t in toks:
            signs = SIGN.findall(t.word)
            is_new = not any(close(signs, s) for s in seen)
            all_at[t.line_pos] += 1
            if is_new:
                new_at[t.line_pos] += 1
                new.append(t)
            seen.append(signs)
        new_pages[folio] = new
    total = sum(all_at.values())
    print(f"new words: {sum(new_at.values())} of {total} ({sum(new_at.values()) / total:.0%})")
    print("share new by place in line: "
          + " ".join(f"{p}:{new_at[p] / all_at[p]:.0%}" for p in sorted(all_at)))
    glyph, table = eva_to_unicode(), homed_table(1)
    for folio in SAMPLES:
        words = [t.word for t in new_pages[folio]][:SHOWN]
        print(f"\n{folio}: {len(new_pages[folio])} new of {len(pages[folio])}")
        print("  EVA   " + " ".join(words))
        print("  signs " + " ".join("".join(glyph.get(s, s) for s in SIGN.findall(w)) for w in words))
        print("  ring  " + " ".join(spell(w, table) for w in words))


if __name__ == "__main__":
    sys.exit(main())
