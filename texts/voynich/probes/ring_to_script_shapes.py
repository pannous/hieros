#!/usr/bin/env python3
"""Picture sheet for the weak places of the f57v ring: the sign in all four copies beside the forms of its letter
in Latin hands (A. Cappelli, Lexicon abbreviaturarum, 1929, archive.org lexiconabbreviat29capp, page numbers = scans)."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageOps

DATA = Path(__file__).parent / "data"
SIGNS = DATA / "ring_letters/signs_in_order.png"  # made by ring_letters.py: two columns, one row per sign
LETTERS = DATA / "ring_to_script/cappelli/big"
SHEET = DATA / "ring_to_script/weak_places.png"
LEFT, RIGHT, ROW, TOP = (62, 1090), (1215, 2290), 346, 0
ROWS = [  # caption, column, row in the sign sheet, scan of the letter
    ("4: r, line C/G", LEFT, 3, 240), ("4 and 12: r, small r of Latin hands", LEFT, 3, 411), ("6: x, line E", LEFT, 5, 206),
    ("7: k, line F/Z", LEFT, 6, 226), ("8: m, line G/I", LEFT, 7, 240), ("9: f/p, line I/K", LEFT, 8, 261),
    ("9: f/p, line I/K", LEFT, 8, 288), ("11: t, line M", RIGHT, 1, 301), ("12: r, line N", RIGHT, 2, 322),
    ("13: @170, line O", RIGHT, 3, 337), ("14: @171, line P", RIGHT, 4, 349)]
HEIGHT, SIGN_WIDTH, LETTER_WIDTH, LETTER_BAND = 330, 800, 900, (0.04, 0.27)


def main():
    signs = Image.open(SIGNS).convert("RGB")
    sheet = Image.new("RGB", (SIGN_WIDTH + LETTER_WIDTH, HEIGHT * len(ROWS)), "white")
    draw = ImageDraw.Draw(sheet)
    for i, (caption, (left, right), row, scan) in enumerate(ROWS):
        crop = ImageOps.autocontrast(signs.crop((left, TOP + row * ROW, right, TOP + (row + 1) * ROW - 6)))
        crop.thumbnail((SIGN_WIDTH - 20, HEIGHT - 25))
        sheet.paste(crop, (0, i * HEIGHT + 20))
        page = Image.open(LETTERS / f"{scan}.jpg").convert("RGB")
        page = page.crop((0, int(page.height * LETTER_BAND[0]), page.width, int(page.height * LETTER_BAND[1])))
        page = ImageOps.autocontrast(page)
        page.thumbnail((LETTER_WIDTH, HEIGHT - 5))
        sheet.paste(page, (SIGN_WIDTH, i * HEIGHT))
        draw.text((5, i * HEIGHT + 4), caption, fill="red")
    sheet.save(SHEET)
    print(SHEET, sheet.size)


if __name__ == "__main__":
    main()
