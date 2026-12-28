#!/usr/bin/env python3
"""How long does a choice stick? (user's choice, 2026-12-28) Neighbouring words like the same start again (word_edges.py starts).
Rate of "the same again" at distance 1 to MAX_DISTANCE inside the line, against the same words dealt inside their line (O/E), for
the front mark (qo/q, o, y, none), the onset (first sign of the body, onset_coda.py) and the coda; the onset also split into
"same coda too" and "other coda" (onset_coda.py found no alliteration with another coda, 2026-12-20).
Across the line break: the last words of a line against the first words of the next (the first word itself left out, it has its own
habits), against the next line swapped for another line of the same page.
Beside it, compared with Chinese rhymes (user, 2026-12-28): Chinese syllables (西遊記) in Min, Wu, Hakka, Cantonese and Tang readings
cut into lines, initial = the letters before the first vowel, rime = the rest; and Latin words, first letter and last two letters.
usage: PYTHONPATH=. python3 sticky_choice.py > sticky_choice.out"""
import random
import re
from collections import defaultdict

from far_phrases import hands
from onset_coda import syllable
from own_or_next import LANGUAGES
from spell_key_without_x import LINES
from word_edges import CHINESE_BOOK, cut

SEED, DEALS, MAX_DISTANCE, BREAK_REACH = 1, 20, 5, 3
FRONT = re.compile(r"^(qo|q|o|y)(?=.)")
VOWELS = "aeiouyɑɐɒæəɛɜɤɔɨɯɿʅɪʊʏøœʌʮʯ"


def voynich_parts(word):
    found = syllable(word)
    front = FRONT.match(word)
    return {"front": front.group(1).replace("qo", "q") if front else "", "onset": found[0] if found else None,
            "coda": found[1] if found else None}


def split_syllable(s):
    i = next((k for k, x in enumerate(s) if x in VOWELS), len(s))
    return {"onset": s[:i] or "0", "coda": s[i:] or "0"}


def latin_parts(word):
    return {"onset": word[0], "coda": word[-2:]}


def same_rates(lines, distance):
    """kind -> (same, pairs) for pairs of words `distance` apart in a line"""
    out = defaultdict(lambda: [0, 0])
    for line in lines:
        for a, b in zip(line, line[distance:]):
            for kind in a:
                if a[kind] is not None and b[kind] is not None:
                    out[kind][0] += a[kind] == b[kind]
                    out[kind][1] += 1
            if all(x.get(k) is not None for x in (a, b) for k in ("onset", "coda")):
                key = "onset, same coda too" if a["coda"] == b["coda"] else "onset, other coda"
                out[key][0] += a["onset"] == b["onset"]
                out[key][1] += 1
    return out


def ratio(real, dealt):
    rate = lambda c: c[0] / c[1] if c[1] else 0
    expected = sum(rate(d) for d in dealt) / len(dealt)
    return rate(real) / expected if expected else float("nan")


def within(name, lines, rng):
    print(f"\n## {name}: the same again at distance 1-{MAX_DISTANCE} inside the line, O/E against the line dealt")
    table = {}
    for distance in range(1, MAX_DISTANCE + 1):
        real = same_rates(lines, distance)
        dealt = [same_rates([rng.sample(l, len(l)) for l in lines], distance) for _ in range(DEALS)]
        for kind in real:
            table.setdefault(kind, []).append(ratio(real[kind], [d[kind] for d in dealt]))
    for kind, row in table.items():
        print(f"  {kind:22} " + "  ".join(f"{x:5.2f}" for x in row))


def across(name, pages, rng):
    """the last BREAK_REACH words of a line against words 2.. of the next line"""
    def rates(pairs_of_lines):
        out = defaultdict(lambda: [0, 0])
        for above, below in pairs_of_lines:
            for a in above[-BREAK_REACH:]:
                for b in below[1:1 + BREAK_REACH]:
                    for kind in ("front", "onset", "coda"):
                        if a[kind] is not None and b[kind] is not None:
                            out[kind][0] += a[kind] == b[kind]
                            out[kind][1] += 1
        return out
    real_pairs = [(p[i], p[i + 1]) for p in pages.values() for i in range(len(p) - 1)]
    real = rates(real_pairs)
    dealt = [rates([(p[i], rng.choice(p[:i] + p[i + 2:])) for p in pages.values() for i in range(len(p) - 1) if len(p) > 2])
             for _ in range(DEALS)]
    print(f"  across the line break ({name}, last {BREAK_REACH} words above, words 2-{1 + BREAK_REACH} below, O/E against another line of the page): "
          + ", ".join(f"{kind} {ratio(real[kind], [d[kind] for d in dealt]):.2f}" for kind in real))


def main():
    rng = random.Random(SEED)
    for hand, lines in hands().items():
        pages = defaultdict(list)
        for (folio, _), line in sorted(lines.items(), key=lambda item: item[0]):
            pages[folio].append([voynich_parts(w) for w in line])
        within(f"Currier {hand}", [l for p in pages.values() for l in p], rng)
        across(f"Currier {hand}", pages, rng)
    from chinese_varieties import CORE, readings
    from entropy_languages import CHINESE, han
    text = han(CHINESE[CHINESE_BOOK])
    for name, source in CORE.items():
        known = readings(source)
        within(f"{name} ({CHINESE_BOOK})", [[split_syllable(s) for s in line] for line in cut([known[c] for c in text if c in known])], rng)
    within("Latin", [[latin_parts(w) for w in line] for line in cut(LANGUAGES["Latin"])], rng)


if __name__ == "__main__":
    main()
