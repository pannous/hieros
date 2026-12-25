#!/usr/bin/env python3
"""Cut the demotic numerals out of Kurt Sethe's table into signs/ and list them in signs.tsv.

Source: Cajori, A History of Mathematical Notations I (1928), fig. 5, public domain (Wikimedia Commons).
"""

import cv2
import numpy as np
from fetch_signs import SIGNS, read_sign_list, sign_row, write_sign_list
from PIL import Image

TABLE = SIGNS.parent / "sethe_numerals.png"
FIRST_CODE = 0x102780  # + 0x10 per power of ten + digit: 300 is U+1027A3
VARIANTS_CODE = 0x1027C0
HIEROGLYPHIC_ONES = [0x133FA, 0x13386, 0x13362, 0x131BC]  # the hieroglyphs for 1, 10, 100, 1000
LINE_HEIGHT = 400
INK_CENTER = 197  # vertical middle of the median drawing in signs/
ENLARGEMENT = 3  # Sethe's 1, 40 and 9 then match the drawings Z1, t and wꜥb
SIDE_MARGIN = 10
PADDING = 3
SPECK_AREA = 25  # smaller spots are scan noise
# left, top, right, bottom of the ink in the table; the grid line touching the tail of 100 stays outside
BOXES = {
    1: (456, 208, 467, 250), 2: (448, 422, 480, 470), 3: (441, 624, 476, 664),
    4: (446, 825, 493, 865), 5: (442, 1027, 467, 1083), 6: (446, 1233, 474, 1283),
    7: (414, 1445, 490, 1483), 8: (419, 1652, 485, 1682), 9: (440, 1825, 465, 1926),
    10: (874, 224, 901, 264), 20: (881, 419, 922, 458), 30: (860, 607, 919, 663),
    40: (870, 828, 915, 855), 50: (871, 1018, 902, 1071), 60: (870, 1235, 916, 1268),
    70: (871, 1436, 906, 1491), 80: (880, 1637, 919, 1682), 90: (880, 1824, 903, 1899),
    100: (1297, 226, 1462, 286), 200: (1305, 405, 1465, 472), 300: (1299, 633, 1470, 682),
    400: (1316, 828, 1465, 871), 500: (1301, 1034, 1449, 1123), 600: (1301, 1220, 1465, 1326),
    700: (1330, 1401, 1444, 1495), 800: (1301, 1622, 1470, 1701), 900: (1306, 1823, 1431, 1918),
    1000: (2070, 210, 2113, 260), 2000: (2059, 405, 2104, 462), 3000: (2071, 626, 2122, 668),
    4000: (2072, 821, 2146, 878), 5000: (2077, 1030, 2179, 1079), 6000: (2092, 1245, 2135, 1306),
    7000: (2048, 1437, 2186, 1493), 8000: (2082, 1638, 2143, 1711), 9000: (2102, 1850, 2154, 1908),
}  # fmt: skip
VARIANT_BOXES = {4: (482, 896, 512, 933)}
UNCERTAIN = {8000: "bracketed by Sethe", 9000: "with [?] by Sethe"}


def table_ink() -> Image.Image:
    """The table as white ink on black, without specks."""
    ink = 255 - cv2.imread(str(TABLE), cv2.IMREAD_GRAYSCALE)
    _, labels, stats, _ = cv2.connectedComponentsWithStats((ink > 32).astype(np.uint8), connectivity=8)
    ink[(stats[:, cv2.CC_STAT_AREA] < SPECK_AREA)[labels]] = 0
    return Image.fromarray(ink)


def cut_sign(table: Image.Image, box: tuple) -> Image.Image:
    left, top, right, bottom = box
    ink = table.crop((left - PADDING, top - PADDING, right + PADDING, bottom + PADDING))
    ink = ink.resize((ink.width * ENLARGEMENT, ink.height * ENLARGEMENT), Image.Resampling.BICUBIC)
    alpha = Image.new("L", (ink.width + 2 * SIDE_MARGIN, LINE_HEIGHT))
    alpha.paste(ink, (SIDE_MARGIN, INK_CENTER - ink.height // 2))
    sign = Image.new("RGBA", alpha.size)
    sign.putalpha(alpha)
    return sign


def numeral_row(value: int) -> dict:
    power, digit = len(str(value)) - 1, int(str(value)[0])
    doubt = f", uncertain: {UNCERTAIN[value]}" if value in UNCERTAIN else ""
    return sign_row(FIRST_CODE + 0x10 * power + digit, f"num-{value}", chr(HIEROGLYPHIC_ONES[power] + digit - 1), f"numeral {value}{doubt}")


def main() -> None:
    table = table_ink()
    rows = [numeral_row(value) for value in BOXES]
    boxes = {f"num-{value}": box for value, box in BOXES.items()}
    for index, (value, box) in enumerate(VARIANT_BOXES.items()):
        sign = f"num-{value}-2"
        boxes[sign] = box
        rows.append(sign_row(VARIANTS_CODE + index, sign, numeral_row(value)["hieroglyph"], f"numeral {value}, variant"))
    for sign, box in boxes.items():
        cut_sign(table, box).save(SIGNS / f"{sign}.png")
    write_sign_list([row for row in read_sign_list() if row["sign"] not in boxes] + rows)
    print(f"{len(rows)} numerals")


if __name__ == "__main__":
    main()
