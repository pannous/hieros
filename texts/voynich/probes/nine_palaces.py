#!/usr/bin/env python3
"""Rosettes (fRos) labels per circle, read with our key, against the nine palaces 九宮 (user 2026-12-23: number, colour, element, direction).
Circles (ZL): 1 4 7 / 2 5 8 / 3 6 9. Labels carry Petersen loci <!circle:locus>.
usage: PYTHONPATH=. python3 nine_palaces.py > nine_palaces.out"""
import re
from collections import defaultdict

from homonyms import glyphs
from read_aloud import UNICODE_TABLE, glossed

ZL = UNICODE_TABLE.parent / "voynich.zl3b.txt"
LABEL = re.compile(r"^<fRos\.\d+,[@+=/]L0>\s+<!([1-9]):\d+>\s*(.*)$")
PALACES = {1: "white, north", 2: "black, south-west", 3: "blue, east", 4: "green, south-east", 5: "yellow, centre",
           6: "white, north-west", 7: "red, west", 8: "white, north-east", 9: "red, south"}  # user's list


def clean(text):
    text = re.sub(r"<[^>]*>|\{[^}]*\}", "", text)
    text = re.sub(r"\[([^:\]]*):[^\]]*\]", r"\1", text)
    return [w for w in re.split(r"[.,\s]+", text) if w and "?" not in w and "@" not in w]


def main():
    words = defaultdict(list)
    for line in ZL.read_text().splitlines():
        if m := LABEL.match(line):
            words[int(m.group(1))] += clean(m.group(2))
    for circle in sorted(words):
        print(f"\n## circle {circle} ({PALACES[circle]}), {len(words[circle])} labels")
        for w in words[circle]:
            print(f"  {w:14} {glyphs(w)}  {glossed(w)}")


if __name__ == "__main__":
    main()
