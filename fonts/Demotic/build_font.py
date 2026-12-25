#!/usr/bin/env python3
"""Trace the drawings in signs/ into Demotic.ttf, at the codepoints given by signs.tsv, plus the chart index.html."""

import csv
import html
import subprocess
import unicodedata
from io import BytesIO
from pathlib import Path

from fontTools.fontBuilder import FontBuilder
from fontTools.misc.transform import Transform
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.svgLib import SVGPath
from PIL import Image

HERE = Path(__file__).parent
SIGNS = HERE / "signs"
SIGN_LIST = HERE / "signs.tsv"
FONT_FILE = HERE / "Demotic.ttf"
CHART_FILE = HERE / "index.html"
FAMILY = "Demotic"
VERSION = "1.200"
UNITS_PER_EM = 1000
ASCENT, DESCENT = 1050, -490  # taller than the em: a typical sign then matches a Latin capital
IMAGE_HEIGHT = 400  # every drawing shares this line box, so relative size and position are meaningful
UNITS_PER_PIXEL = (ASCENT - DESCENT) / IMAGE_HEIGHT
UPSCALE = 4  # trace antialiased edges at sub-pixel precision
INK_THRESHOLD = 128
POTRACE_UNITS_PER_PIXEL = 10  # raw path coordinates, y pointing up from the bottom edge
MAX_CURVE_ERROR = 0.7
SPACE_WIDTH = 300
CREDITS = "Sign drawings by Vorziblix and RAPTOR7762, Wikimedia Commons, CC0; numerals after Kurt Sethe in Cajori 1928, public domain"
LICENSE_URL = "https://creativecommons.org/publicdomain/zero/1.0/"


def ink_bitmap(image_file: Path) -> tuple[bytes, float]:
    """A PBM of the opaque pixels, and the width in original pixels."""
    if image_file.suffix == ".svg":
        png = subprocess.run(["rsvg-convert", "-h", str(IMAGE_HEIGHT), image_file], capture_output=True, check=True).stdout
        image = Image.open(BytesIO(png))
    else:
        image = Image.open(image_file)
    assert image.height == IMAGE_HEIGHT, f"{image_file.name} is {image.height} px high"
    alpha = image.convert("RGBA").getchannel("A")
    assert alpha.getextrema()[0] == 0, f"{image_file.name} has no transparent background"
    alpha = alpha.resize((alpha.width * UPSCALE, alpha.height * UPSCALE), Image.Resampling.BICUBIC)
    pbm = BytesIO()
    alpha.point(lambda a: 0 if a >= INK_THRESHOLD else 255).convert("1").save(pbm, "PPM")
    return pbm.getvalue(), image.width


def traced_glyph(image_file: Path):
    bitmap, width = ink_bitmap(image_file)
    svg = subprocess.run(
        ["potrace", "--svg", "--flat", "--turdsize", "20", "-o", "-", "-"], input=bitmap, capture_output=True, check=True
    ).stdout
    outline = RecordingPen()
    SVGPath.fromstring(svg).draw(outline)
    scale = UNITS_PER_PIXEL / UPSCALE / POTRACE_UNITS_PER_PIXEL
    pen = TTGlyphPen(None)
    to_font = Transform(scale, 0, 0, scale, 0, DESCENT)
    outline.replay(TransformPen(Cu2QuPen(pen, MAX_CURVE_ERROR, reverse_direction=True), to_font))
    glyph = pen.glyph()
    assert glyph.numberOfContours, f"{image_file.name} is empty"
    glyph.recalcBounds(None)
    return glyph, round(width * UNITS_PER_PIXEL), glyph.xMin


def notdef_glyph():
    pen = TTGlyphPen(None)
    for box in ([(50, 0), (50, 700), (450, 700), (450, 0)], [(90, 40), (410, 40), (410, 660), (90, 660)]):
        pen.moveTo(box[0])
        for point in box[1:]:
            pen.lineTo(point)
        pen.closePath()
    return pen.glyph()


def build_font(rows: list[dict]) -> None:
    drawings = {unicodedata.normalize("NFC", file.stem): file for file in SIGNS.iterdir() if file.suffix in (".png", ".svg")}
    glyphs = {".notdef": notdef_glyph(), "space": TTGlyphPen(None).glyph()}
    metrics = {".notdef": (500, 50), "space": (SPACE_WIDTH, 0)}
    cmap = {0x20: "space"}
    for row in rows:
        code = int(row["codepoint"][2:], 16)
        name = f"u{code:X}"
        glyphs[name], width, left = traced_glyph(drawings[row["sign"]])
        metrics[name] = (width, left)
        cmap[code] = name

    font = FontBuilder(UNITS_PER_EM, isTTF=True)
    font.setupGlyphOrder(list(glyphs))
    font.setupCharacterMap(cmap)
    font.setupGlyf(glyphs)
    font.setupHorizontalMetrics(metrics)
    font.setupHorizontalHeader(ascent=ASCENT, descent=DESCENT)
    font.setupNameTable({
        "familyName": FAMILY, "styleName": "Regular", "uniqueFontIdentifier": f"{FAMILY}-Regular {VERSION}",
        "fullName": FAMILY, "psName": f"{FAMILY}-Regular", "version": f"Version {VERSION}",
        "copyright": CREDITS, "licenseDescription": "CC0 1.0", "licenseInfoURL": LICENSE_URL,
    })  # fmt: skip
    font.setupOS2(sTypoAscender=ASCENT, sTypoDescender=DESCENT, usWinAscent=ASCENT, usWinDescent=-DESCENT, achVendID="NONE", fsType=0)
    font.setupPost()
    font.save(FONT_FILE)


def write_chart(rows: list[dict]) -> None:
    cells = "\n".join(
        f'<figure title="{html.escape(row["note"])}"><b>{row["character"]}</b>'
        f"<figcaption>{html.escape(row['sign'])} {row['hieroglyph']}<br><small>{row['codepoint']}</small></figcaption></figure>"
        for row in rows
    )
    CHART_FILE.write_text(f"""<!DOCTYPE html>
<html lang="en"><meta charset="utf-8"><title>Demotic font</title>
<style>
@font-face {{ font-family: Demotic; src: url(Demotic.ttf) }}
body {{ font: 15px system-ui, sans-serif; margin: 2em }}
main {{ display: flex; flex-wrap: wrap; gap: 8px }}
figure {{ margin: 0; padding: 6px; width: 104px; border: 1px solid #ccc; text-align: center }}
b {{ font: 60px/1.2 Demotic }}
small {{ color: #666 }}
</style>
<h1>Demotic: {len(rows)} signs, private use {rows[0]["codepoint"]}–{rows[-1]["codepoint"]}</h1>
<p>Demotic runs right to left; private-use characters do not: set running text with
<code>direction: rtl; unicode-bidi: bidi-override</code>. {CREDITS}.</p>
<main>
{cells}
</main></html>
""")


def main() -> None:
    rows = list(csv.DictReader(SIGN_LIST.open(), delimiter="\t"))
    build_font(rows)
    write_chart(rows)
    print(f"{FONT_FILE}: {len(rows)} signs")


if __name__ == "__main__":
    main()
