#!/usr/bin/env python3
"""EgyptianHieratic33000.ttf draws every numeral, at its own codepoint and at the hieroglyph's twin, and has no invisible sign."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

FONT = Path(__file__).parent.parent / "fonts/EgyptianHieratic33000.ttf"
NUMERAL_BASE = 0x34E31  # + 0x10 per power of ten + digit
TWIN_OFFSET = 0x20000
HIEROGLYPHIC_UNITS = [0x133FA, 0x13386, 0x13362, 0x131BC]  # 1, 10, 100, 1000
SIGNS_AT_UNIT_TWINS = {0x33386, 0x33362, 0x331BC}  # hobble, rope and lotus drawings, already used in docs/hieratic.md
FORMERLY_BLANK = "𳀀𳁶𳁷𳁹𳈒𳈓𳏛𳏤𳏥𳏪"
TWINS = range(0x33000, 0x34000)
SIZE = 100


def drawing(font: ImageFont.FreeTypeFont, code: int) -> bytes:
    image = Image.new("L", (3 * SIZE, 2 * SIZE))
    ImageDraw.Draw(image).text((SIZE // 4, SIZE // 4), chr(code), font=font, fill=255)
    return image.tobytes()


def main() -> None:
    font = ImageFont.truetype(FONT, SIZE)
    missing = drawing(font, 0x10FFFF)
    blank = bytes(len(missing))
    numerals = {}
    for power, unit in enumerate(HIEROGLYPHIC_UNITS):
        for digit in range(1, 10):
            value = digit * 10**power
            numerals[value] = drawing(font, NUMERAL_BASE + 0x10 * power + digit)
            twin = unit + digit - 1 + TWIN_OFFSET
            if twin not in SIGNS_AT_UNIT_TWINS:
                assert drawing(font, twin) == numerals[value], f"U+{twin:X} is not the numeral {value}"
    assert len({missing, blank, *numerals.values()}) == len(numerals) + 2, "numerals missing, blank or not distinct"
    for character in FORMERLY_BLANK:
        assert drawing(font, ord(character)) not in (missing, blank), f"U+{ord(character):X} is not drawn"
    invisible = [f"U+{code:X}" for code in TWINS if drawing(font, code) == blank]
    assert not invisible, f"invisible signs: {invisible}"
    print(f"{len(numerals)} numerals drawn, no invisible twin")


if __name__ == "__main__":
    main()
