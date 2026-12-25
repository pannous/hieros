#!/usr/bin/env python3
"""The f57v diagram alone: lay a list of 17 names on the 17 ring signs in every way and read the diagram's own words.
Alignment = start place (17) x step (1-16; 17 is prime, so every step uses each name once; step 16 = backwards).
Lists: Isidore's 17 Latin letters, the first 17 Greek letters, the 17 named runes of Clm 276 (notes/theories/ping_pong.md).
Signs not on the ring take the user's home slot (ring_mapping.HOMES); ch/sh, e-runs, i-runs+n are one pen group each.
Scored by Latin letter triples (ring_syllables.chance) over the diagram's words; real Latin words are listed for eyeballing."""
import re
import sys
from pathlib import Path

from read_aloud import eva_to_unicode
from ring_mapping import HOMES, PEN_GROUPS, RING, latin_words
from ring_syllables import chance

TRANSCRIPTION = Path(__file__).parent.parent / "voynich.zl3b.txt"  # same file as voynich_corpus.py (ZL 3b, 2025)
FOLIO, RING_LINE = "f57v", 3
NAMES = {
    "Isidore Latin": "A B C D E F G I L M N O P R S T U",
    "Greek, first 17": "A B G D E Z E TH I K L M N X O P R",
    "Clm 276 runes": "F U TH O R K H N I A S T B M L Y C",
}
SIZE = len(RING)
TOP, SHOWN_WORDS, MIN_REAL = 6, 18, 3
SIGN = re.compile(r"@\d+;|[cs]h|e+|i+n?|.")


def diagram_words():
    lines = {}
    for row in TRANSCRIPTION.read_text(errors="replace").splitlines():
        m = re.match(rf"<{FOLIO}\.(\d+),[^>]*>\s*(.*)", row)
        if m and int(m.group(1)) != RING_LINE:
            text = re.sub(r"<[^>]*>|\[([^:\]]*):[^\]]*\]|\{|\}|'", lambda g: g.group(1) or "", m.group(2))
            lines[int(m.group(1))] = [w for w in re.split(r"[.,]", text) if w and "?" not in w]
    return lines


def slot_of(sign):
    for pattern, group in PEN_GROUPS:
        if re.fullmatch(pattern, sign):
            sign = group
    slots = [i for i, s in enumerate(RING) if sign == s or (not s.startswith("@") and sign in s)]
    return slots[0] if slots else HOMES.get(sign[0], 0) - 1 if sign[0] in HOMES else None


def read(word, names, start, step):
    out = []
    for sign in SIGN.findall(word):
        slot = slot_of(sign)
        out.append("?" if slot is None else names[(start + step * slot) % SIZE])
    return "".join(out)


def score(readings):
    total = count = 0
    for r in readings:
        r = r.replace("?", "")
        total += sum(map(chance, r, r[1:], r[2:]))
        count += max(len(r) - 2, 0)
    return total / max(count, 1)


def main():
    glyph = eva_to_unicode()
    lines = diagram_words()
    words = [w for ws in lines.values() for w in ws]
    latin = {w for w, n in latin_words().items() if n >= 3 and len(w) >= MIN_REAL}
    print(f"{len(words)} words in the diagram (lines {sorted(lines)}), ring line {RING_LINE} left out\n")
    for list_name, spaced in NAMES.items():
        names = spaced.split()
        results = []
        for start in range(SIZE):
            for step in range(1, SIZE):
                readings = [read(w, names, start, step) for w in words]
                real = sorted({r for r in readings if r in latin}, key=len, reverse=True)
                results.append((score(readings), start, step, readings, real))
        results.sort(key=lambda r: -r[0])
        line_before = next(r for r in results if r[1] == SIZE - 1 and r[2] == 1)
        print(f"######## {list_name}: best {results[0][0]:.2f}, Isidore 'line before' alignment "
              f"rank {results.index(line_before) + 1}/{len(results)}" if list_name == "Isidore Latin" else
              f"######## {list_name}: best {results[0][0]:.2f}")
        shown = results[:TOP] + ([line_before] if list_name == "Isidore Latin" and line_before not in results[:TOP] else [])
        for value, start, step, readings, real in shown:
            ring = " ".join(f"{''.join(glyph.get(s, s) for s in SIGN.findall(sign[0] if len(sign) == 2 else sign))}"
                            f"={names[(start + step * i) % SIZE]}" for i, sign in enumerate(RING))
            print(f"\n  start {start:2} step {step:2}: {value:.2f}   real Latin words: {' '.join(real) or '-'}")
            print(f"    ring: {ring}")
            for number in (1, 6, 7, 8, 9, 10, 11, 12, 13, 4):
                ws = lines.get(number, [])[:SHOWN_WORDS]
                print(f"    {number:2}: " + " ".join(read(w, names, start, step) for w in ws))
        print()


if __name__ == "__main__":
    sys.exit(main())
