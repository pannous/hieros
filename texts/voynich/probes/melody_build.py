#!/usr/bin/env python3
"""Puts the text and the two fonts into melody.html, the player that sounds the Voynich signs as notes (user 2026-12-26, for fun).
usage: PYTHONPATH=. python3 melody_build.py <output.html>"""
import base64
import json
import sys
import tempfile
from pathlib import Path

from fontTools import subset

from spell_key_without_x import LINES

FONTS = Path.home() / "Library/Fonts"
GLYPHS = dict(zip("oaldrvxkmfp1t234yc5qsnieh", "󿐔󿐐󿐚󿐉󿐃󿐛󿐜󿐢󿐄󿐠󿐡󿑩󿐣󿑏󿑪󿑫󿐗󿐌󿑀󿐝󿐊󿐁󿐀󿐆󿐏", strict=True))
NEUMES = "𝁆𝁇𝁏𝁑𝁕𝁐𝁖"
RING = "The ring, f57v"


def embedded(font, text):
    out = Path(tempfile.mkdtemp()) / "part.woff2"
    subset.main([str(FONTS / font), f"--text={text}", "--flavor=woff2", f"--output-file={out}"])
    missing = [c for c in text if ord(c) not in subset.load_font(str(FONTS / font), subset.Options()).getBestCmap()]
    if missing:
        sys.exit(f"{font} lacks {[hex(ord(c)) for c in missing]}")
    return base64.b64encode(out.read_bytes()).decode()


def main():
    pages = {RING: ["oldrvxkmf1t234yc5"] * 4}
    for place, words in LINES.items():
        pages.setdefault(place[0], []).append(" ".join(words))
    page = Path("melody.html").read_text()
    for name, value in {"VOY": embedded("VoynichUnicode.ttf", "".join(GLYPHS.values())), "NEUME": embedded("NotoMusic-Regular.ttf", NEUMES),
                        "PAGES": json.dumps(pages), "GLYPHS": json.dumps(GLYPHS, ensure_ascii=False)}.items():
        page = page.replace(f"%%{name}%%", value)
    Path(sys.argv[1]).write_text(page)


if __name__ == "__main__":
    main()
