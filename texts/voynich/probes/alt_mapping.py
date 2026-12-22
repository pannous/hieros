#!/usr/bin/env python3
"""Read the month and sky label lists under an alternative mapping (d = q, r = n; the rest plain Latin values),
to look at by eye beside our key's reading."""
from read_aloud import UNITS, VARIANT_SIGNS, eva_to_unicode, shown

ALTERNATIVE = {"d": "q", "r": "n", "dy": "qi", "iin": "n", "in": "n", "ee": "i", "eee": "ī", "eo": "o", "e": "ə",
               "ch": "ch", "sh": "sh", "ckh": "kh", "cth": "th", "cph": "ph", "cfh": "fh", "qo": "qo", "q": "q",
               "y": "i", "g": "ŋ", "a": "a", "o": "o", "i": "i", "l": "l", "s": "s", "k": "k", "t": "t", "p": "p",
               "f": "f", "m": "m", "n": "n"}
LISTS = {
    "f67r1 ring": "otaldy otoky seeaiir ykees.ary sosaiir oteey.dar yto.daiir sheosam ykeeody okeol.sal okeey.sar dalary",
    "f67r2 face labels": "qotoear dchdar y.saldal ytodal tol.daiin otar.dy cho.dal.g ytchodly octhys ytokar otolor okodar",
    "f68v2 star spokes": "otey.dalar otoseysary yshesas.ar.shy socths.chety oteoysorasaly yteody.chetey oteeos.alamchy "
                         "otchdychetal adairchdy.aiin dchedal.daiin ykeeepolypchy choteey.dary",
    "zodiac candidates (zodiacs.md)": "otaleky char shar sharam alif otalef otam osarsheeeo orchey oteesed opalg okary "
                                      "ykeeory okeos",
    "sky words": "dar dary dalar daiin saiir oteey okeey",
}


def alternative(word):
    return "".join(ALTERNATIVE.get(unit, unit) for unit in UNITS.findall(word.translate(VARIANT_SIGNS)))


def main():
    glyph = eva_to_unicode()
    for title, entries in LISTS.items():
        print(f"## {title}\n| EVA | glyphs | our reading | d=q r=n |\n|---|---|---|---|")
        for entry in entries.split():
            words = entry.split(".")
            print(f"| {' '.join(words)} | {' '.join(''.join(glyph.get(c, c) for c in w) for w in words)} | "
                  f"{' '.join(shown(w) for w in words)} | {' '.join(alternative(w) for w in words)} |")
        print()


if __name__ == "__main__":
    main()
