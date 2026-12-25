#!/usr/bin/env python3
"""Every sign of fonts/Demotic/signs.tsv must be drawn by Demotic.ttf as in its source drawing."""

import csv
import subprocess
import unicodedata
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont

FOLDER = Path(__file__).parent.parent / "fonts/Demotic"
HEIGHT = 1540  # ascent + descent, so one pixel is one font unit
ASCENT = 1050
FONT_SIZE = 1000
MIN_OVERLAP = 0.93


def drawing(file: Path) -> Image.Image:
    if file.suffix == ".svg":
        file = BytesIO(subprocess.run(["rsvg-convert", "-h", str(HEIGHT), file], capture_output=True, check=True).stdout)
    alpha = Image.open(file).convert("RGBA").getchannel("A")
    return alpha.resize((round(alpha.width * HEIGHT / alpha.height), HEIGHT), Image.Resampling.BICUBIC)


def ink(image: Image.Image) -> int:
    return sum(image.point(lambda a: a > 127).histogram()[1:])


def main() -> None:
    files = {unicodedata.normalize("NFC", f.stem): f for f in (FOLDER / "signs").iterdir()}
    font = ImageFont.truetype(FOLDER / "Demotic.ttf", FONT_SIZE)
    rows = list(csv.DictReader((FOLDER / "signs.tsv").open(), delimiter="\t"))
    worst = 1.0
    for row in rows:
        source = drawing(files[row["sign"]])
        rendered = Image.new("L", source.size)
        ImageDraw.Draw(rendered).text((0, ASCENT), row["character"], font=font, fill=255, anchor="ls")
        overlap = ink(ImageChops.darker(source, rendered)) / ink(ImageChops.lighter(source, rendered))
        worst = min(worst, overlap)
        assert overlap > MIN_OVERLAP, f"{row['sign']} {row['codepoint']}: overlap {overlap:.2f}"
    print(f"{len(rows)} signs match their drawings, worst overlap {worst:.3f}")


if __name__ == "__main__":
    main()
