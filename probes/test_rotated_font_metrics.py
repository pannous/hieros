#!/usr/bin/env python3
"""Rotated 90° fonts: every glyph fits the line band and its advance hugs its ink."""

import sys
from pathlib import Path

from fontTools.ttLib import TTFont

FONTS_DIR = Path(__file__).resolve().parent.parent / "fonts"
ROTATED_FONTS = ["ProtoCuneiform90°.ttf", "ProtoCuneiform90°-dilmun.ttf"]
MAX_SIDE_BEARING = 60  # font units at 1000 upm
ROUNDING_SLACK = 2


def problems(path: Path) -> list[str]:
    font = TTFont(path)
    os2 = font["OS/2"]
    top, bottom = os2.sTypoAscender, os2.sTypoDescender
    glyf, hmtx = font["glyf"], font["hmtx"]
    found = []
    for name in font.getGlyphOrder():
        glyph = glyf[name]
        if glyph.numberOfContours == 0:
            continue
        advance, _ = hmtx[name]
        left = glyph.xMin
        right = advance - glyph.xMax
        if glyph.yMax > top + ROUNDING_SLACK or glyph.yMin < bottom - ROUNDING_SLACK:
            found.append(f"{name}: y {glyph.yMin}..{glyph.yMax} outside {bottom}..{top}")
        if not (0 <= left <= MAX_SIDE_BEARING and 0 <= right <= MAX_SIDE_BEARING):
            found.append(f"{name}: side bearings {left}/{right}")
    return found


failed = False
for font_name in ROTATED_FONTS:
    found = problems(FONTS_DIR / font_name)
    print(f"{font_name}: {len(found)} problems", *found[:5], sep="\n  ")
    failed |= bool(found)
sys.exit(failed)
