#!/usr/bin/env python3
"""Install "Menlo Indus": Menlo's monospaced letters plus the Indus signs of NFM-Indus Script.

NFM-Indus Script has no Latin letters or space, so an editor using it draws text in proportional
Helvetica and tab columns break; with plain Menlo, macOS shows the Indus signs as placeholder boxes.
The result contains Apple's glyphs: keep it on this Mac, never commit it.
"""
from pathlib import Path

from fontTools.ttLib import TTCollection, TTFont

FONT_DIR = Path.home() / "Library/Fonts"
INDUS_FONT = FONT_DIR / "NFM-IndusScript_Pure.ttf"
MENLO_COLLECTION = Path("/System/Library/Fonts/Menlo.ttc")
OLD_FAMILY, NEW_FAMILY = "Menlo", "Menlo Indus"
GLYPH_PREFIX = "indus."
POSTSCRIPT_NAME_ID = 6
STALE_TABLES = ["hdmx"]  # per-glyph device widths, which would lack the added signs


def add_signs(font: TTFont, indus: TTFont):
    if font["head"].unitsPerEm != indus["head"].unitsPerEm:
        raise ValueError("fonts use different units per em")
    indus_order = indus.getGlyphOrder()
    source_glyphs = {name: indus["glyf"][name] for name in indus_order}
    font.setGlyphOrder(font.getGlyphOrder() + [GLYPH_PREFIX + name for name in indus_order])
    font["glyf"].setGlyphOrder(font.getGlyphOrder())
    for name, glyph in source_glyphs.items():
        if glyph.isComposite():
            for component in glyph.components:
                component.glyphName = GLYPH_PREFIX + component.glyphName
        glyph.removeHinting()
        font["glyf"].glyphs[GLYPH_PREFIX + name] = glyph
        font["hmtx"][GLYPH_PREFIX + name] = indus["hmtx"][name]
    for table in font["cmap"].tables:
        if table.isUnicode() and table.format in (4, 12):
            for codepoint, name in indus.getBestCmap().items():
                table.cmap.setdefault(codepoint, GLYPH_PREFIX + name)


def rename(font: TTFont):
    for record in font["name"].names:
        family = NEW_FAMILY.replace(" ", "") if record.nameID == POSTSCRIPT_NAME_ID else NEW_FAMILY
        record.string = record.toUnicode().replace(OLD_FAMILY, family)


def main():
    for font in TTCollection(MENLO_COLLECTION).fonts:
        add_signs(font, TTFont(INDUS_FONT))
        rename(font)
        for table in STALE_TABLES:
            if table in font:
                del font[table]
        path = FONT_DIR / f"{font['name'].getDebugName(POSTSCRIPT_NAME_ID)}.ttf"
        font.save(path)
        print(f"{path}: {len(TTFont(path).getBestCmap())} characters")


if __name__ == "__main__":
    main()
