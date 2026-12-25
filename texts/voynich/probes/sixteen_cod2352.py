#!/usr/bin/env python3
"""Fetch Vienna ÖNB Cod. 2352 f. 95r, crop its letter circle, unroll the rings, and check the transcription."""

import json
import urllib.request
from collections import Counter
from pathlib import Path

import numpy as np
from PIL import Image

MANIFEST = "https://api.onb.ac.at/iiif/presentation/v3/manifest/DTL_2794775"
CANVAS = 193  # f. 95r
DATA = Path(__file__).parent / "data"
CENTER, RADII, WIDTH, ROWS, OVERLAP = (1248, 2091), (430, 920), 6400, 3, 60

LETTERS = "a b c d e f g h i k l m n o p q r s t v x y z".split()
MAIUS = [3, 3, 28, 24, 25, 3, 7, 6, 15, 16, 21, 23, 16, 9, 13, 21, 12, 9, 9, 15, 15, 6, 3]
MINUS = [3, 3, 22, 24, 15, 3, 7, 6, 11, 16, 22, 13, 15, 8, 13, 20, 13, 9, 9, 5, 6, 3, 4]
OUTER_RING = "o l d r v x k m f @169 t r(12) @170 @171 y c @172".split()  # slot 12 is drawn as r, like slot 4
INNER_RING = [1, 5, 2, 4, 8, 3, 13, 16, 9, 12, 15, 2, 7, 6, 2, 4, 14]  # without aiin


def fetch(url):
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(request, timeout=90)


def save_images():
    canvas = json.load(fetch(MANIFEST))["items"][CANVAS - 1]
    page = Image.open(fetch(canvas["items"][0]["items"][0]["body"]["id"]))
    page.save(DATA / "cod2352_f95r.jpg")
    outer = RADII[1]
    page.crop((CENTER[0] - outer, CENTER[1] - outer, CENTER[0] + outer, CENTER[1] + outer)).save(
        DATA / "cod2352_f95r_circle.jpg"
    )
    angle = np.linspace(0, 2 * np.pi, WIDTH, endpoint=False)
    radius = np.arange(RADII[1], RADII[0], -1)[:, None]
    x = (CENTER[0] + radius * np.sin(angle)).round().astype(int)
    y = (CENTER[1] - radius * np.cos(angle)).round().astype(int)
    strip = np.asarray(page)[y, x]
    strip = np.concatenate([strip, strip[:, :OVERLAP]], axis=1)
    step = WIDTH // ROWS
    rows = [strip[:, i * step : i * step + step + OVERLAP] for i in range(ROWS)]
    Image.fromarray(np.concatenate(rows)).save(DATA / "cod2352_f95r_rings.jpg")


def describe(name, signs, values):
    assert len(signs) == len(values), name
    print(f"## {name}: {len(signs)} signs, {len(set(values))} different values")
    print("  " + " ".join(f"{sign}={value}" for sign, value in zip(signs, values)))
    print("  repeated:", ", ".join(f"{v} x{n}" for v, n in Counter(values).most_common() if n > 1), "\n")


def main():
    save_images()
    describe("Alphabetum maius", LETTERS, MAIUS)
    describe("Alphabetum minus", LETTERS, MINUS)
    print("different in the two:", " ".join(letter for letter, a, b in zip(LETTERS, MAIUS, MINUS) if a != b), "\n")
    describe("f57v: outer sign = inner number, aiin left out", OUTER_RING, INNER_RING)


if __name__ == "__main__":
    main()
