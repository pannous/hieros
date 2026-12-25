#!/usr/bin/env python3
"""Download the CC0 Demotic sign drawings from Wikimedia Commons into signs/ and list them in signs.tsv.

Codepoints in signs.tsv are permanent: new signs are appended to their block, existing rows never move.
"""

import csv
import html
import json
import re
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

SIGNS = Path(__file__).parent / "signs"
SIGN_LIST = Path(__file__).parent / "signs.tsv"
FIELDS = ["codepoint", "character", "sign", "hieroglyph", "note"]
# U+102500..102AFF is the only private-use gap left free by all fonts of this project
BLOCKS = {"uniliteral": 0x102600, "group": 0x102680, "gardiner": 0x102700}  # 0x102780: extract_numerals.py
BLOCK_SIZE = 0x80
ALPHABET = "ꜣ j e ꜥ y w b p f m n r l h ḥ ḫ h̭ ẖ s š q k g t d ṱ ṯ ḏ".split()
GARDINER = re.compile(r"([A-Z][a-z]?)(\d+)([A-Z]?)")
BOILERPLATE = re.compile(r"Rendering of a Demotic Egyptian character/grapheme[.:]?\s*")
SKIPPED = {"niwt.png": "low-resolution duplicate of niwt.svg"}
API = "https://commons.wikimedia.org/w/api.php"
CATEGORY = "Category:Demotic characters"
PREFIX = "File:Demotic-character-"
LICENSE = "CC0"
HEADERS = {"User-Agent": "demotic-font-builder/1.0"}
PAUSE_SECONDS = 5
DEFAULT_RETRY_SECONDS = 600


def get(url: str) -> bytes:
    while True:
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS)) as response:
                return response.read()
        except urllib.error.HTTPError as error:
            if error.code != 429:
                raise
            wait = int(error.headers.get("Retry-After", DEFAULT_RETRY_SECONDS)) + 5
            print(f"rate limited, waiting {wait}s", flush=True)
            time.sleep(wait)


def commons_signs() -> dict[str, dict]:
    query = {
        "action": "query", "format": "json", "generator": "categorymembers",
        "gcmtitle": CATEGORY, "gcmtype": "file", "gcmlimit": 500,
        "prop": "imageinfo", "iiprop": "url|extmetadata",
    }  # fmt: skip
    pages = json.loads(get(f"{API}?{urllib.parse.urlencode(query)}"))["query"]["pages"]
    images = {page["title"].removeprefix(PREFIX): page["imageinfo"][0] for page in pages.values() if page["title"].startswith(PREFIX)}
    for name, reason in SKIPPED.items():
        print(f"skipping {name}: {reason}")
        images.pop(name, None)
    return {name: image for name, image in images.items() if image["extmetadata"]["LicenseShortName"]["value"] == LICENSE}


def split_variant(sign: str) -> tuple[str, int]:
    base, _, variant = sign.rpartition("-")
    return (base, int(variant)) if variant.isdigit() else (sign, 1)


def hieroglyphs(sign: str) -> str:
    """The hieroglyphs named by Gardiner codes: A1-Z2 → 𓀀𓏥"""
    found = ""
    for letters, number, suffix in GARDINER.findall(split_variant(sign)[0]):
        found += unicodedata.lookup(f"EGYPTIAN HIEROGLYPH {letters.upper()}{int(number):03}{suffix}")
    return found


def block_and_order(sign: str) -> tuple[str, tuple]:
    base, variant = split_variant(sign)
    if base in ALPHABET:
        return "uniliteral", (ALPHABET.index(base), variant)
    if GARDINER.match(base):
        letters, number, suffix = GARDINER.match(base).groups()
        return "gardiner", (letters, int(number), suffix, base, variant)
    return "group", ([ALPHABET.index(c) if c in ALPHABET else len(ALPHABET) for c in base], base, variant)


def note(image: dict) -> str:
    description = html.unescape(re.sub(r"<[^>]*>", "", image["extmetadata"]["ImageDescription"]["value"]))
    return BOILERPLATE.sub("", " ".join(description.split()))


def read_sign_list() -> list[dict]:
    return list(csv.DictReader(SIGN_LIST.open(), delimiter="\t")) if SIGN_LIST.exists() else []


def write_sign_list(rows: list[dict]) -> None:
    with SIGN_LIST.open("w", newline="") as file:
        writer = csv.DictWriter(file, FIELDS, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(sorted(rows, key=lambda row: int(row["codepoint"][2:], 16)))


def sign_row(code: int, sign: str, hieroglyph: str, note: str) -> dict:
    return dict(zip(FIELDS, [f"U+{code:X}", chr(code), sign, hieroglyph, note]))


def update_sign_list(images: dict[str, dict]) -> None:
    rows = read_sign_list()
    listed = {row["sign"] for row in rows}
    taken = {int(row["codepoint"][2:], 16) for row in rows}
    new = {unicodedata.normalize("NFC", Path(name).stem): image for name, image in images.items()}
    for sign in sorted(new.keys() - listed, key=block_and_order):
        start = BLOCKS[block_and_order(sign)[0]]
        code = max((c + 1 for c in taken if start <= c < start + BLOCK_SIZE), default=start)
        assert code < start + BLOCK_SIZE, f"block of {sign} is full"
        taken.add(code)
        rows.append(sign_row(code, sign, hieroglyphs(sign), note(new[sign])))
    write_sign_list(rows)


def main() -> None:
    SIGNS.mkdir(exist_ok=True)
    images = commons_signs()
    update_sign_list(images)
    missing = [name for name in images if not (SIGNS / name).exists()]
    print(f"{len(images)} signs, {len(missing)} missing", flush=True)
    for name in missing:
        (SIGNS / name).write_bytes(get(images[name]["url"]))
        time.sleep(PAUSE_SECONDS)
    print("done")


if __name__ == "__main__":
    main()
