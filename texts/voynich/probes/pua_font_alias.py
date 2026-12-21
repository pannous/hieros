#!/usr/bin/env python3
"""Make the Claude desktop app (Chromium) draw the Plane-15 Voynich glyphs.

Chromium does no system fallback for Private Use Area characters: it only tries
the families its CSS names. So we install PUA-only copies of the Voynich font
under family names that the app's font stacks list but macOS lacks. Every other
character still falls through to the real fonts, since the copies hold only PUA glyphs.
"""
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

SOURCE = Path.home() / "Library/Fonts/VoynichUnicode.ttf"
TARGET_DIR = Path.home() / "Library/Fonts"
PUA_RANGE = range(0xFF400, 0xFF600)
# Absent on macOS, present in the app's stacks: sans (UI), serif (responses), mono (code)
ALIAS_FAMILIES = ["Segoe UI", "Nirmala UI", "Consolas"]
NAME_IDS = {1: "{f}", 4: "{f}", 6: "{p}-VoynichPUA", 16: "{f}", 3: "{p}-VoynichPUA"}


def pua_only(font: TTFont) -> TTFont:
    options = subset.Options()
    options.name_IDs = ["*"]
    options.notdef_outline = True
    subsetter = subset.Subsetter(options)
    subsetter.populate(unicodes=PUA_RANGE)
    subsetter.subset(font)
    return font


def renamed(family: str) -> TTFont:
    font = pua_only(TTFont(SOURCE))
    postscript = family.replace(" ", "")
    for record in font["name"].names:
        if record.nameID in NAME_IDS:
            record.string = NAME_IDS[record.nameID].format(f=family, p=postscript)
    return font


def main():
    for family in ALIAS_FAMILIES:
        path = TARGET_DIR / f"{family.replace(' ', '')}-VoynichPUA.ttf"
        renamed(family).save(path)
        glyphs = len(TTFont(path).getBestCmap())
        print(f"{path}: {family!r}, {glyphs} PUA glyphs")


if __name__ == "__main__":
    main()
