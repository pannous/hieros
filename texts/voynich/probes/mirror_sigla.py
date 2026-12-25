#!/usr/bin/env python3
"""The commonest Voynich words as whole-word signs (sigla) for Latin words (user's choice 2026-12-25): the mirror key
reads every other word letter by letter; each of the TOP commonest words is tried as each Latin function word in
CANDIDATES, one word at a time, on the lines that contain it; the candidate that leaves the fewest letters outside
Latin words (mirror_segment.cut) is listed with the runners-up. Then sample lines are cut with all chosen sigla, for
the eye. The coverage only ranks candidates; the reading is judged by eye."""
from collections import Counter

from mirror_longest import runs, KEY
from mirror_page import KEYS, as_v, read
from mirror_segment import cut
from ring_mapping import latin_words

TOP, SHOWN = 12, 4
CANDIDATES = ("et in est non ad cum qui de ut eius quod sed per enim autem ex ab nec quia sicut omnes dominus "
              "deus super sunt erat esse hoc tibi ego quae").split()
SAMPLE = ("f38v.1", "f38v.3", "f38v.4", "f38v.6", "f103r.2", "f103r.4", "f103r.7", "f1r.3", "f1r.4")


def reading(words, sigla):
    return [sigla.get(w) or read(w, KEYS[KEY]) for w in reversed(words)]


def left_over(lines_eva, sigla, latin):
    return sum(cut("".join(reading(words, sigla)), latin)[0] for words in lines_eva)


def main():
    latin = {w.lower() for w, n in latin_words().items() if 2 <= len(w) <= 14 and n >= 3}
    all_lines = [(locus, eva.split()) for locus, eva, _ in runs()]
    top = [w for w, _ in Counter(w for _, ws in all_lines for w in ws).most_common(TOP)]
    sigla = {}
    print(f"# key: {KEY}; sigla chosen one word at a time (fewest letters left outside Latin words)\n")
    for word in top:
        lines_eva = [ws for _, ws in all_lines if word in ws]
        base = left_over(lines_eva, sigla, latin)
        scored = sorted((left_over(lines_eva, sigla | {word: c}, latin), c) for c in CANDIDATES)
        sigla[word] = scored[0][1]
        print(f"{word:9} {len(lines_eva):5} lines  letter reading {as_v(read(word, KEYS[KEY])):6} leftover {base:5}  →  "
              + as_v(", ".join(f"{c} {n}" for n, c in scored[:SHOWN])))
    print("\n# sample lines, right to left, cut into Latin words with these sigla")
    for locus, words in all_lines:
        if locus in SAMPLE:
            print(f"\n{locus:9} {' '.join(words)}\n{'':9} {as_v(' '.join(cut(''.join(reading(words, sigla)), latin)[1]))}")


if __name__ == "__main__":
    main()
