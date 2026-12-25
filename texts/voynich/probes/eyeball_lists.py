"""The well-defined lists for reading by eye (user rule: no statistics on them): each item as written, in glyphs, and with
the stop form (-y, -dy, -am after l or r) taken off, which labels standing alone should carry most. Lists: the f67v1
rim labels and the 17 text rays, the f57v rings and labels.
--moving-key: the f67v1 rays and rim labels read with the f57v ring as a 17-letter table that turns by one place per
ray or label (a key that moves on item by item, Alberti-like), forwards and backwards, from the own-line and the
line-before start; the fixed table for comparison. Read by eye only."""
import sys
import re

from read_aloud import eva_to_unicode
from ring_mapping import homed_table, spell
from voynich_corpus import CORPUS, LINE, clean

STOP_FORM = re.compile(r"(?<=[lr])(dy|y|am)$")
LISTS = (
    ("f67v1 rim labels (12)", "f67v1", range(1, 13)),
    ("f67v1 text rays (17)", "f67v1", range(13, 30)),
    ("f57v labels and rings", "f57v", range(1, 40)),
)
MOVING_KEY_LISTS = (("f67v1 text rays", "f67v1", range(13, 30)), ("f67v1 rim labels", "f67v1", range(1, 13)))
STARTS = {"own": 0, "line before": 1}
STEPS = {"fixed": 0, "turns forwards": 1, "turns backwards": -1}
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


def moving_key():
    for title, folio, numbers in MOVING_KEY_LISTS:
        items = list(lines(folio, numbers))
        for start_name, start in STARTS.items():
            for step_name, step in STEPS.items():
                print(f"\n## {title}: start {start_name}, key {step_name}")
                for place, (number, _, words) in enumerate(items, 1):
                    table = homed_table(start + step * place)
                    print(f"{place:3}  {' '.join(spell(w, table) for w in words):40} {' '.join(words)}")


if __name__ == "__main__":
    moving_key() if "--moving-key" in sys.argv else main()
