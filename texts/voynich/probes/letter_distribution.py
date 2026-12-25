#!/usr/bin/env python3
"""Letter counts of our text through the 17.md key (every sign the same wherever it stands) beside a Latin text
(Vulgate: Genesis, Psalms, Isaiah, Matthew), Hildegard's Physica (PL 197, OCR), a German one (Megenberg, Buch der
Natur, c. 1350), Hebrew and Arabic (Wikipedia astronomy, letter-by-letter transliteration, consonant scripts: few
vowels), all folded to Isidore's 17 letters + H. Then 󿐀 i / 󿐀󿐀 ii as shift markers (user's idea): the marker is not a letter, it moves the
next sign one place up or down the ring. Only the letter distribution is compared (total variation distance)."""
import html
import re
from collections import Counter
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from eyeball_lists import ISIDORE, SCHEMA_SHIFTED, SCHEMA_UNSHIFTED, WORD_SPLIT, schema_spell
from ring_mapping import LATIN_TEXTS
from voynich_corpus import CORPUS, LINE, clean

DATA = Path(__file__).parent / "data"
GERMAN_TEXT = DATA / "german/megenberg.txt"
HILDEGARD_TEXT, PHYSICA_START = DATA / "hildegard/pl197.txt", "PHYSICA.  —  PROLEGOMENA"
HEBREW_TEXT, ARABIC_TEXT = DATA / "hebrew.txt", DATA / "arabic.txt"
HEBREW = dict(zip("אבגדהוזחטיכךלמםנןסעפףצץקרשת", "ABGDHUSHTICCLMMNNSOPPSSCRST"))
ARABIC = dict(zip("اأإآءبتثجحخدذرزسشصضطظعغفقكلمنهةويىؤئ", "AAAAABTTGHCDDRSSSSDTDOGFCCLMNHHUIAUI"))
CHART = Path(__file__).parent / "letter_distribution.png"
LETTERS = ISIDORE + "H"
FOLD = {"J": "I", "Y": "I", "V": "U", "W": "U", "K": "C", "Z": "S", "X": "S", "Ä": "A", "Ö": "O", "Ü": "U", "ß": "S"}
KEYS = {"shifted": SCHEMA_SHIFTED, "unshifted": SCHEMA_UNSHIFTED}
MARKER = re.compile(r"i+")
MARKER_RULES = {"no markers (i = I)": None, "i up, ii down": {1: 1, 2: -1}, "i down, ii up": {1: -1, 2: 1},
                "any i-run up": "up", "any i-run down": "down", "run length up": "length up",
                "run length down": "length down"}
TITLES = {"Vulgate": "Latin: Vulgate (Genesis, Psalms, Isaiah, Matthew)", "Hildegard": "Latin: Hildegard, Physica (PL 197)",
          "Megenberg": "German: Megenberg, Buch der Natur (c. 1350)", "Hebrew": "Hebrew, transliterated (no vowels)",
          "Arabic": "Arabic, transliterated (short vowels unwritten)"}
BAR, OUTLINE, TEXT, MUTED = "#257de0", "#191919", "#191919", "#666666"


def shares(counts):
    total = sum(counts[c] for c in LETTERS)
    return {c: counts[c] / total for c in LETTERS}


def plain_letters(text, script=None):
    if script:
        return Counter(script[c] for c in text if c in script)
    return Counter(FOLD.get(c, c) for c in text.upper() if c.isalpha() and c.isascii() or c in FOLD)


def latin():
    return plain_letters(" ".join(html.unescape(re.sub(r"<[^>]+>", " ", p.read_text(errors="replace")))
                                  for p in LATIN_TEXTS.glob("*.html")))


def voynich_words():
    for raw in CORPUS.read_text().splitlines():
        if m := LINE.match(raw):
            yield from (schema_spell(w, {}) for w in WORD_SPLIT.split(clean(m.group(6))) if w and w.isalpha())


def step(rule, run):
    if rule is None:
        return None
    if isinstance(rule, dict):
        return rule.get(len(run), 0)
    size = len(run) if rule.startswith("length") else 1
    return size if rule.endswith("up") else -size


def key_letters(words, key, rule):
    counts = Counter()
    for word in words:
        shift = 0
        for piece in re.findall(r"i+|.", word):
            move = step(rule, piece) if piece[0] == "i" else None
            if move is not None:
                shift += move
                continue
            letter = key.get(piece, "")
            for c in (letter if piece != "i" else "I" * len(piece)).upper():
                if c in ISIDORE and shift:
                    c = ISIDORE[(ISIDORE.index(c) + shift) % len(ISIDORE)]
                counts[c] += 1
            shift = 0
    return counts


def distance(a, b):
    return sum(abs(a[c] - b[c]) for c in LETTERS) / 2


def chart(references, voynich):
    """small multiples: one panel per text, the Voynich shares drawn over each as an outline"""
    panels = {TITLES[name]: share for name, share in references.items()} | {
        "Voynich through the 17.md key (shifted), alone": voynich}
    fig, axes = plt.subplots(len(panels), 1, figsize=(11, 2.1 * len(panels)), dpi=150, sharex=True, sharey=True)
    xs = range(len(LETTERS))
    for ax, (name, share) in zip(axes, panels.items()):
        ax.bar(xs, [100 * share[c] for c in LETTERS], 0.7, color=BAR)
        if share is not voynich:
            ax.step([x - 0.5 for x in xs] + [len(LETTERS) - 0.5], [100 * voynich[c] for c in LETTERS]
                    + [100 * voynich[LETTERS[-1]]], where="post", color=OUTLINE, linewidth=1.2)
        ax.set_title(name, color=TEXT, loc="left", fontsize=10)
        ax.grid(axis="y", color="#e5e5e5")
        ax.set_axisbelow(True)
        for side in ("top", "right"):
            ax.spines[side].set_visible(False)
    axes[-1].set_xticks(xs, list(LETTERS), color=TEXT)
    fig.supylabel("% of letters", color=MUTED)
    fig.suptitle("Letter shares per text (blue bars); black outline = Voynich through the 17.md key", color=TEXT,
                 x=0.01, ha="left")
    fig.tight_layout()
    fig.savefig(CHART)


def hildegard():
    text = HILDEGARD_TEXT.read_text(errors="replace")
    return plain_letters(text[text.index(PHYSICA_START):])


def main():
    references = {"Vulgate": shares(latin()), "Hildegard": shares(hildegard()),
                  "Megenberg": shares(plain_letters(GERMAN_TEXT.read_text(errors="replace"))),
                  "Hebrew": shares(plain_letters(HEBREW_TEXT.read_text(), HEBREW)),
                  "Arabic": shares(plain_letters(ARABIC_TEXT.read_text(), ARABIC))}
    words = list(voynich_words())
    print("letter    " + " ".join(f"{c:>5}" for c in LETTERS))
    for name, share in references.items():
        print(f"{name:9} " + " ".join(f"{100 * share[c]:5.1f}" for c in LETTERS))
    for key_name, key in KEYS.items():
        print(f"\n# key {key_name}: distance to each text (0 = same, 1 = nothing shared)")
        for rule_name, rule in MARKER_RULES.items():
            share = shares(key_letters(words, key, rule))
            print(f"  {rule_name:20} " + "  ".join(f"{name} {distance(share, ref):.3f}"
                                                      for name, ref in references.items())
                  + "  " + " ".join(f"{c}{100 * share[c]:.0f}" for c in LETTERS))
            if key_name == "shifted" and rule is None:
                chart(references, share)


if __name__ == "__main__":
    main()
