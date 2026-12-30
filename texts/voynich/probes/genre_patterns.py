"""Does a training genre show the Voynich line patterns? (user 2026-12-23: wrong-genre attempt)
For each genre, a phrase between punctuation is a line and a character a word; the Voynich uses its own lines and words.
Measures, each as a z against shuffles: X X repeats, X _ X frames, X a X b frames (shuffled inside each line),
and same line opening at distance 1 and 2 (line order shuffled). Voynich: z −6.2 / +7.9 openings, +4.4 X_X, +6.1 XaXb.
usage: PYTHONPATH=. python3 genre_patterns.py   (writes genre_patterns.out)"""
import random
import statistics
from pathlib import Path

import grammar as g
from chinese_varieties import readings
from freq_candidates import VARIETIES, plain
from sequence_fit import HAN, DEFAULT_GENRE, GENRES, genre_text
from sound_similarity import theirs

SHUFFLES = 100
MEDICAL_LINES = 60000  # the medical corpus is 100x the others: a random sample of phrases keeps the run short
OUT = Path(__file__).with_suffix(".out")
random.seed(1)


def gapped(lines, gap, distinct_after=False):
    """count positions where a word recurs `gap` words later (XaXb: a fourth word that differs from the second)"""
    return sum(line[i] == line[i + gap] and (not distinct_after or line[i + 1] != line[i + 3])
               for line in lines for i in range(len(line) - (3 if distinct_after else gap)))


def openings(lines, distance):
    firsts = [line[0] for line in lines]
    return sum(a == b for a, b in zip(firsts, firsts[distance:]))


def z(real, controls):
    spread = statistics.pstdev(controls) or 1
    return (real - statistics.mean(controls)) / spread


INSIDE = {"X X": lambda ls: gapped(ls, 1), "X _ X": lambda ls: gapped(ls, 2),
          "X a X b": lambda ls: gapped(ls, 2, distinct_after=True)}
DISTANCES = (1, 2)
INITIAL_VARIETIES = ("K", "D")  # Hakka, Dunhuang Tibetan letters
NAMES = [*INSIDE, *(f"open d{d}" for d in DISTANCES)]


def measures(lines):
    row = {name: z(f(lines), [f(g.shuffled(lines)) for _ in range(SHUFFLES)]) for name, f in INSIDE.items()}
    for distance in DISTANCES:
        row[f"open d{distance}"] = z(openings(lines, distance),
                                     [openings(random.sample(lines, len(lines)), distance) for _ in range(SHUFFLES)])
    return row


def initials(variety):
    """character → the initial consonant of its reading in `variety` ("∅" for none, None when the character is unknown)"""
    table = readings(VARIETIES[variety])

    def initial(character):
        if character not in table:
            return None
        return theirs(plain(table[character], variety)[0])[0] or "∅"
    return initial


def genre_lines(genre):
    lines = [run for run in HAN.findall(genre_text(genre)) if len(run) > 1]
    return random.sample(lines, MEDICAL_LINES) if len(lines) > MEDICAL_LINES else lines


def main():
    voynich = g.voynich()[1]
    by_letter = [[g.first_letter(line[0]), *line[1:]] for line in voynich]  # grammar.md compares opening letters
    genres = {genre: genre_lines(genre) for genre in [DEFAULT_GENRE, *GENRES]}
    corpora = {"voynich": voynich, "voynich, opening letter": by_letter, **genres}
    for variety in INITIAL_VARIETIES:  # the fair comparison with opening letters: the first sound of the line, not its character
        initial = initials(variety)
        corpora |= {f"{genre}, opening initial ({variety})": [[initial(line[0]), *line[1:]] for line in lines if initial(line[0])]
                    for genre, lines in genres.items()}
    report = ["| text | lines | words/line | " + " | ".join(NAMES) + " |", "|---" * (len(NAMES) + 3) + "|"]
    for name, lines in corpora.items():
        row = measures(lines)
        report.append(f"| {name} | {len(lines)} | {statistics.mean(map(len, lines)):.1f} | "
                      + " | ".join(f"{row[n]:+.1f}" for n in NAMES) + " |")
    OUT.write_text("\n".join(report) + "\n")
    print("\n".join(report))


if __name__ == "__main__":
    main()
