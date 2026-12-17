#!/usr/bin/env python3
"""Rank proto-cuneiform glyphs by chamfer distance to a template sign, whole or as a part, and draw a contact sheet.

usage: find_sign_parts.py <template codepoint hex> [<template codepoint hex> …] --out sheet.png
"""

import argparse
import re
import subprocess
from pathlib import Path

import cv2
import numpy as np
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
PC_FONT = ROOT / "PDFs/extracted_fonts/PCSL-Regular.ttf"
PC_SIGN_LIST_PDF = ROOT / "PDFs/25211-proto-cuneiform.pdf"
PC_NAMES_PDF_TEXT = ROOT / "probes/25211.txt"  # text cache of PC_SIGN_LIST_PDF
PC_RANGES = [(0x12550, 0x12BFF), (0xF2000, 0xF5FFF)]
NUMERALS_END = 0x1268F
RENDER_SIZE = 160
TEMPLATE_HEIGHTS = (0.35, 0.45, 0.55, 0.65, 0.8, 1.0)  # template height as share of candidate height
INK_THRESHOLD = 0.5
TOP_N = 40
LABEL_FONT = "/System/Library/Fonts/Helvetica.ttc"
NAME_PATTERN = re.compile(r"([0-9A-F]{5})\s+\S+\s+PROTO-CUNEIFORM SIGN (.+?)(?=\s{2,}|$)")


def sign_names() -> dict[int, str]:
    if not PC_NAMES_PDF_TEXT.exists():
        subprocess.run(["pdftotext", "-layout", PC_SIGN_LIST_PDF, PC_NAMES_PDF_TEXT], check=True)
    names = {}
    for line in PC_NAMES_PDF_TEXT.read_text().splitlines():
        for code, name in NAME_PATTERN.findall(line):
            names[int(code, 16)] = name.strip()
    return names


def ink(codepoint: int, font: ImageFont.FreeTypeFont) -> np.ndarray | None:
    """Black-on-white rendering cropped to its ink, as a float array (1 = ink)."""
    image = Image.new("L", (RENDER_SIZE * 3, RENDER_SIZE * 2), 0)
    ImageDraw.Draw(image).text((RENDER_SIZE // 2, RENDER_SIZE // 2), chr(codepoint), font=font, fill=255)
    box = image.getbbox()
    if box is None:
        return None
    return np.asarray(image.crop(box), dtype=np.float32) / 255


def resized(array: np.ndarray, height: int) -> np.ndarray:
    width = max(1, round(array.shape[1] * height / array.shape[0]))
    return cv2.resize(array, (width, height), interpolation=cv2.INTER_AREA)


def mask(array: np.ndarray) -> np.ndarray:
    return (array > INK_THRESHOLD).astype(np.float32)


def distance_to_ink(ink_mask: np.ndarray, pad: int = 0) -> np.ndarray:
    padded = cv2.copyMakeBorder(ink_mask, pad, pad, pad, pad, cv2.BORDER_CONSTANT, value=0)
    return cv2.distanceTransform((padded == 0).astype(np.uint8), cv2.DIST_L2, 3)


def window_sums(image: np.ndarray, kernel: np.ndarray) -> np.ndarray:
    """Sum of image × kernel for every placement of the kernel fully inside the image."""
    return cv2.matchTemplate(image, kernel, cv2.TM_CCORR)


def part_score(template: np.ndarray, candidate: np.ndarray) -> float:
    """Smallest two-way chamfer distance (in pixels) between the template and any window of the candidate."""
    target = mask(resized(candidate, RENDER_SIZE))
    target_distance = distance_to_ink(target)
    best = float("inf")
    for share in TEMPLATE_HEIGHTS:
        part = mask(resized(template, max(8, round(RENDER_SIZE * share))))
        if part.shape[0] > target.shape[0] or part.shape[1] > target.shape[1] or not part.any():
            continue
        template_to_candidate = window_sums(target_distance, part) / part.sum()
        part_distance = distance_to_ink(part)
        candidate_ink_in_window = window_sums(target, np.ones_like(part))
        candidate_to_template = window_sums(target, part_distance) / np.maximum(candidate_ink_in_window, 1)
        empty = candidate_ink_in_window < part.sum() / 2
        combined = np.where(empty, np.inf, (template_to_candidate + candidate_to_template) / 2)
        best = min(best, float(combined.min()))
    return best


def contact_sheet(rows: list[tuple[int, float, str]], templates: list[int], font_path: Path, out: Path) -> None:
    glyph_font = ImageFont.truetype(str(font_path), 64)
    label_font = ImageFont.truetype(LABEL_FONT, 11)
    columns, cell_w, cell_h = 8, 170, 130
    entries = [(t, None, "TEMPLATE") for t in templates] + rows
    sheet = Image.new("RGB", (columns * cell_w, -(-len(entries) // columns) * cell_h), "white")
    draw = ImageDraw.Draw(sheet)
    for index, (codepoint, score, name) in enumerate(entries):
        x, y = index % columns * cell_w, index // columns * cell_h
        color = "#b00" if score is None else "black"
        draw.text((x + 10, y + 25), chr(codepoint), font=glyph_font, fill=color)
        caption = f"{codepoint:X} {'' if score is None else f'{score:.2f}'}"
        draw.text((x + 5, y + 2), caption, font=label_font, fill=color)
        draw.text((x + 5, y + 112), name[:28], font=label_font, fill=color)
    sheet.save(out)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("templates", nargs="+", help="hex codepoints of the template sign(s)")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--numerals", action="store_true", help="also search numeral signs")
    args = parser.parse_args()

    font = ImageFont.truetype(str(PC_FONT), RENDER_SIZE)
    cmap = TTFont(PC_FONT).getBestCmap()
    names = sign_names()
    templates = [int(t, 16) for t in args.templates]
    template_inks = [ink(t, font) for t in templates]
    candidates = [
        cp for cp in cmap
        if any(lo <= cp <= hi for lo, hi in PC_RANGES)
        and cp not in templates
        and (args.numerals or cp > NUMERALS_END)
    ]
    scored = []
    for codepoint in candidates:
        glyph = ink(codepoint, font)
        if glyph is None:
            continue
        score = max(part_score(t, glyph) for t in template_inks)
        scored.append((codepoint, score, names.get(codepoint, "")))
    scored.sort(key=lambda row: row[1])
    for codepoint, score, name in scored[:TOP_N]:
        print(f"{codepoint:X} {chr(codepoint)} {score:.3f} {name}")
    contact_sheet(scored[:TOP_N], templates, PC_FONT, args.out)
    print(args.out)


if __name__ == "__main__":
    main()
