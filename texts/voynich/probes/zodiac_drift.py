#!/usr/bin/env python3
"""The zodiac labels change their endings after f72r3 (main session: -ar -al -am -aiin 35-55 % before, 7-26 % after).
Is it only the ending, or the vowel strokes of the whole word (a against e)? Is it a step or a drift? Does the running
text in the rings of the same pages change along? One hand (4) wrote all twelve pages."""
from collections import defaultdict

from voynich_corpus import tokens

PAGES = "f70v2 f70v1 f71r f71v f72r1 f72r2 f72r3 f72v3 f72v2 f72v1 f73r f73v".split()  # month order, Pisces first
SIGNS = "Pisces Aries Aries Taurus Taurus Gemini Cancer Leo Virgo Libra Scorpio Sagittarius".split()
KINDS = {"L": "labels", "C": "ring text"}
MEASURES = {"a": lambda w: "a" in w, "e": lambda w: "e" in w, "eo": lambda w: "eo" in w,
            "a-ending": lambda w: w.endswith(("ar", "al", "am", "aiin", "ain")), "-y": lambda w: w.endswith("y"),
            "ot-": lambda w: w.startswith("ot"), "ok-": lambda w: w.startswith("ok"), "ee/oe-": lambda w: w.startswith(("ee", "oe"))}


def main():
    words = defaultdict(list)
    for t in tokens():
        if t.folio in PAGES and t.locus in KINDS:
            words[t.locus, t.folio].append(t.word)
    for kind, name in KINDS.items():
        print(f"{name}: share of words with …\n{'page':18}{'words':>6}" + "".join(f"{m:>9}" for m in MEASURES))
        for page, sign in zip(PAGES, SIGNS):
            seen = words[kind, page]
            print(f"{page + ' ' + sign:18}{len(seen):6}" + "".join(
                f"{sum(map(test, seen)) / max(len(seen), 1):9.0%}" for test in MEASURES.values()))
        print()


if __name__ == "__main__":
    main()
