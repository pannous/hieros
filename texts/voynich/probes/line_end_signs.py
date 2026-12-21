#!/usr/bin/env python3
"""Rare or line-bound EVA signs: where they stand in the line, and which ordinary ending they could stand for
(the stem + that ending exists as a word mid-line).
Usage: line_end_signs.py [SIGN ...]   (default: g m j)"""
import sys
from collections import Counter

from voynich_corpus import tokens

ENDINGS = ["dy", "y", "l", "r", "in", "iin", "s", "o", "m", "g"]


def share(counter):
    total = sum(counter.values()) or 1
    return " ".join(f"{k} {100 * v / total:.0f}%" for k, v in counter.most_common())


def main():
    words = list(tokens())
    mid_line = Counter(t.word for t in words if t.line_pos == "mid")
    print(f"all words: line position {share(Counter(t.line_pos for t in words))}")
    for sign in sys.argv[1:] or ["g", "m", "j"]:
        final = [t for t in words if t.word.endswith(sign) and len(t.word) > 1]
        anywhere = sum(sign in t.word for t in words)
        print(f"\n## EVA {sign}: {anywhere} words contain it, {len(final)} end in it; "
              f"line position of those: {share(Counter(t.line_pos for t in final))}")
        stems = [t.word[:-len(sign)] for t in final]
        for ending in (e for e in ENDINGS if e != sign):
            found = [mid_line[s + ending] for s in stems if mid_line[s + ending]]
            print(f"   stem + {ending:4} is a mid-line word for {100 * len(found) / (len(stems) or 1):3.0f}% "
                  f"(mean frequency {sum(found) / (len(found) or 1):6.1f})")


if __name__ == "__main__":
    main()
