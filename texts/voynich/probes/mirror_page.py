#!/usr/bin/env python3
"""A whole page read with the mirror key (user's request 2026-12-25): every word with its front mark (qo, q, o, y)
and final y dropped, reversed, letters from the shifted ring (o/a = U, t = M, d = B, c = S …, e/h silent), and the
line read right to left, as true backwards writing would. Each line word by word and run together; Latin words of
SPOT_MIN+ letters inside the run (Vulgate pages) are put in capitals to help the eye, not as a score.
Usage: mirror_page.py [folio]   (no folio: a random text page, seeded by SEED)"""
from collections import Counter
import random
import re
import sys

from eyeball_lists import FINAL_Y, FRONT_MARK, IN_RUN, SCHEMA_SHIFTED, glyphs, lines, schema_spell
from ring_mapping import latin_words
from voynich_corpus import CORPUS, LINE

SEED = 1225
MIN_LINES = 8
SPOT_MIN = 4
KEYS = {"ring letters (l = A, r = C, n = P)": SCHEMA_SHIFTED | {"e": "", "h": "", "N": "P"},
        "sounds (l = L, r = R, iin = IN)": SCHEMA_SHIFTED | {"e": "", "h": "", "l": "L", "r": "R", "N": "IN"},
        # filled by eye from the letter table of the first two keys: e gives the missing E, k the missing T
        # (F was overfull by what T lacks), o/a split into U and O
        "filled: e = E, k = T, o = U, a = O": SCHEMA_SHIFTED | {"e": "E", "h": "", "k": "T", "a": "O", "N": "P"},
        "filled: e = E, k = T, o = O, a = U": SCHEMA_SHIFTED | {"e": "E", "h": "", "k": "T", "o": "O", "N": "P"},
        # M was still overfull: cth read as one sign (T, the missing letter), the other bench gallows likewise,
        # i-run + n as IN for the missing I
        "filled, bench gallows one sign: cth = T, ckh = T, cph/cfh = I, iin = IN":
            SCHEMA_SHIFTED | {"e": "E", "h": "", "k": "T", "a": "O", "N": "IN", "bench gallows": True,
                              "T": "T", "K": "T", "P": "I", "F": "I"},
        # N was overfull and R missing: s/sh as R, ring place 12 being the second r of the ring (f57v_dial.md)
        "filled, bench gallows one sign, s/sh = R":
            SCHEMA_SHIFTED | {"e": "E", "h": "", "k": "T", "a": "O", "N": "IN", "bench gallows": True, "s": "R",
                              "T": "T", "K": "T", "P": "I", "F": "I"},
        # f103r: E overfull (e-runs), B overfull and D missing: an e-run as one E, d as D
        "filled, s/sh = R, e-run = one E, d = D":
            SCHEMA_SHIFTED | {"e": "E", "h": "", "k": "T", "a": "O", "N": "IN", "bench gallows": True, "s": "R",
                              "e-run": True, "d": "D", "T": "T", "K": "T", "P": "I", "F": "I"}}


def as_v(text):
    """readings are shown with v for u (user's convenience); matching still uses the Vulgate's u"""
    return text.replace("u", "v").replace("U", "V")


BENCH_GALLOWS = re.compile(r"c([tkpf])h")


def read(word, table):
    body = IN_RUN.sub("N", FRONT_MARK.sub("", FINAL_Y.sub("", word)))
    if table.get("e-run"):
        body = re.sub(r"e+", "e", body)
    if table.get("bench gallows"):
        body = BENCH_GALLOWS.sub(lambda m: m.group(1).upper(), body)
    return schema_spell(body[::-1], {k: v for k, v in table.items() if isinstance(v, str)}).lower()


def spot(run, latin):
    """capitals for the longest Latin words found inside the run, left to right, no overlaps"""
    out, at = "", 0
    while at < len(run):
        hit = next((n for n in range(min(12, len(run) - at), SPOT_MIN - 1, -1) if run[at:at + n] in latin), 0)
        out, at = (out + run[at:at + hit].upper(), at + hit) if hit else (out + run[at], at + 1)
    return out


def text_pages():
    counts = {}
    for raw in CORPUS.read_text().splitlines():
        if (m := LINE.match(raw)) and m.group(4).startswith("P"):
            counts[m.group(1)] = counts.get(m.group(1), 0) + 1
    return sorted(f for f, n in counts.items() if n >= MIN_LINES)


def letter_shares(text):
    letters = Counter(c for c in text.upper() if c.isalpha())
    total = sum(letters.values()) or 1
    return {c: 100 * n / total for c, n in letters.items()}


def compare_letters(page_text, latin_counts):
    """page letters beside Vulgate letters, for the eye: which Latin letters the key never makes, which it overfills"""
    page = letter_shares(page_text)
    latin = letter_shares("".join(w * min(n, 50) for w, n in latin_counts.items()))
    print("\n    letter  page %  Latin %")
    for c in sorted(set(page) | set(latin), key=lambda c: -latin.get(c, 0)):
        print(f"    {as_v(c):6} {page.get(c, 0):6.1f} {latin.get(c, 0):7.1f}")


def main():
    folio = sys.argv[1] if len(sys.argv) > 1 else random.Random(SEED).choice(text_pages())
    latin_counts = latin_words()
    latin = {w.lower() for w, n in latin_counts.items() if len(w) >= SPOT_MIN and n >= 2}
    page = list(lines(folio, range(1, 200)))
    print(f"# {folio}, {len(page)} lines")
    for name, table in KEYS.items():
        print(f"\n## key: {name}")
        whole = ""
        for number, locus, words in page:
            readings = [read(w, table) for w in reversed(words)]
            run = "".join(readings)
            whole += run
            print(f"\n{number:3} {' '.join(words)}\n    {' '.join(glyphs(w) for w in words)}\n    {as_v(' '.join(readings))}\n    {as_v(spot(run, latin))}")
        compare_letters(whole, latin_counts)


if __name__ == "__main__":
    main()
