#!/usr/bin/env python3
"""Subset the oracle font to the glyphs the paper uses and give them neutral names: luaotfload otherwise re-derives code points from uniXXXX names."""
import io
import re
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools import subset

HERE = Path(__file__).resolve().parent
SOURCE_FONT = HERE / "../../fonts/oracle_bone_script_F5000.ttf"
PAPER = HERE / "si-child-worm-fetus.tex"
OUTPUT = HERE / "si-oracle-glyphs.ttf"

codepoints = {int(cp, 16) for cp in re.findall(r"\\(?:og|bigog)\{([0-9A-F]+)\}", PAPER.read_text())}
font = TTFont(SOURCE_FONT)
subsetter = subset.Subsetter(subset.Options(glyph_names=False, notdef_outline=True))
subsetter.populate(unicodes=codepoints)
subsetter.subset(font)
font["post"].formatType = 3.0
nameless = io.BytesIO()
font.save(nameless)
font = TTFont(io.BytesIO(nameless.getvalue()))
font["post"].formatType = 2.0
font["post"].extraNames, font["post"].mapping = [], {}
font.save(OUTPUT)
print(f"{OUTPUT.name}: {len(codepoints)} glyphs")
