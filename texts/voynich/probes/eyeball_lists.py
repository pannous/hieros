"""The well-defined lists for reading by eye (user rule: no statistics on them): each item as written, in glyphs, and with
the stop form (-y, -dy, -am after l or r) taken off, which labels standing alone should carry most. Lists: the f67v1
rim labels and the 17 text rays, the f57v rings and labels."""
import re

from read_aloud import eva_to_unicode
from voynich_corpus import CORPUS, LINE, clean

STOP_FORM = re.compile(r"(?<=[lr])(dy|y|am)$")
LISTS = (
    ("f67v1 rim labels (12)", "f67v1", range(1, 13)),
    ("f67v1 text rays (17)", "f67v1", range(13, 30)),
    ("f57v labels and rings", "f57v", range(1, 40)),
)
WORD_SPLIT = re.compile(r"[.,\s]+")
RING_CODES = {"@169;": "\U000ff469", "@170;": "\U000ff46a", "@171;": "\U000ff46b", "@172;": "\U000ff440"}
TABLE = eva_to_unicode() | RING_CODES


def glyphs(word):
    """PUA glyphs; signs the table lacks (rare @-codes, capitals) stay as written, in brackets"""
    out = ""
    while word:
        n = next((n for n in range(len(word), 0, -1) if word[:n] in TABLE), 0)
        out, word = (out + TABLE[word[:n]], word[n:]) if n else (out + f"[{word[0]}]", word[1:])
    return out


def lines(folio, numbers):
    for raw in CORPUS.read_text().splitlines():
        if (m := LINE.match(raw)) and m.group(1) == folio and int(m.group(2)) in numbers:
            yield int(m.group(2)), m.group(4) + m.group(5), [w for w in WORD_SPLIT.split(clean(m.group(6))) if w and w != "-"]


def show(word):
    plain = STOP_FORM.sub("", word)
    mark = f"  →  {plain} {glyphs(plain)}" if plain != word else ""
    return f"{word} {glyphs(word)}{mark}"


def main():
    for title, folio, numbers in LISTS:
        print(f"\n## {title}")
        for number, locus, words in lines(folio, numbers):
            print(f"{number:3} {locus:4} " + "   ".join(show(w) for w in words))


if __name__ == "__main__":
    main()
