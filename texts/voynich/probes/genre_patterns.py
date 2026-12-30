"""Does a training genre show the Voynich line patterns? (user 2026-12-23: wrong-genre attempt)
For each genre, a phrase between punctuation is a line and a character a word; the Voynich uses its own lines and words.
Measures, each as a z against shuffles: X X repeats, X _ X frames, X a X b frames (shuffled inside each line),
and same line opening at distance 1 and 2 (line order shuffled). Voynich: z −6.2 / +7.9 openings, +4.4 X_X, +6.1 XaXb.
--parallel: every Voynich X a X b beside the parallel phrases of the medical books (或緩或急), ranked by sound in one dialect.
--frame: every line with the frame of f81v.17-19, water word + qok- word + chckhy / shckhy, against lines with stirred words.
--frames: every run of three word families (front mark, vowel length and -d- ignored) that comes far more often than its two
halves explain, beside the same count for the characters of 傷寒論.
--return: how often a word comes back after one or two other words, against stirred lines, in the Voynich and in every Chinese book
and genre cut into lines of the same length (writes genre_patterns_return.out).
--refrains: runs of two or three word families that one page repeats and the other pages do not (writes notes/page_refrains.md).
usage: PYTHONPATH=. python3 genre_patterns.py [--parallel | --frame | --frames | --return | --refrains]   (writes genre_patterns.out; --parallel notes/parallel_lines.md;
--frame notes/water_frame.md; --frames notes/fixed_frames.md)"""
import random
import re
import statistics
import sys
from collections import Counter, defaultdict
from functools import cache
from pathlib import Path

import grammar as g
from bath_homophones import TEXTS
from chinese_varieties import readings
from entropy_languages import body
from freq_candidates import VARIETIES, plain
from homonyms import glyphs
from isomorph_cribs import FUZZY_VARIETIES, units
from read_aloud import shown
from sequence_fit import HAN, DEFAULT_GENRE, GENRES, genre_text
from sound_similarity import similarity, theirs
from voynich_corpus import tokens

SHUFFLES = 100
OUT = Path(__file__).with_suffix(".out")
PARALLEL_NOTE = Path(__file__).parent.parent / "notes" / "parallel_lines.md"
PARALLEL_SHOWN = 40
PHRASES_PER_FRAME = 3
FRAME_WORDS_SHOWN = 20
PARALLEL_CONTROLS = 20
FRAME_NOTE = PARALLEL_NOTE.with_name("water_frame.md")
WATER = re.compile("(ol|qol|o)?she+d?y")  # shedy, shey and their long forms, also written together with ol
MIDDLE = re.compile("(qo|o|ol|l|y)?k(a|e|o).*|qol(k|ch)e*d?y")
REMOVE = re.compile("[cs]h?ckh(e*)y|[cs]he*ckhe*y")
FRAMES_NOTE = PARALLEL_NOTE.with_name("fixed_frames.md")
FRONT_MARK = re.compile("^(qol|qo|ol|o|y|l)(?=[ktpfcs])")
FAMILY_MERGES = (("e+", "e"), ("i+", "i"), ("(?<=[ehktpfo])d(?=y$)", ""))
FRAMES_MIN = 6
FRAMES_SHOWN = 30
FRAME_EXAMPLES = 4
RECIPE_BOOK = "傷寒論"
RETURN_OUT = OUT.with_name("genre_patterns_return.out")
RETURN_LINE = 9  # characters in a line, as the Voynich words in a line
RETURN_GAPS = (1, 2, 3, 4)
RETURN_EXAMPLES = 12
REFRAINS_NOTE = PARALLEL_NOTE.with_name("page_refrains.md")
REFRAIN_LINES = 3  # a refrain stands in at least this many lines of its page
REFRAIN_SHARE = .4  # and this share of all its places is on that page
FRAME_REACH = 3  # at most this many words between the water word and the last one
FRAME_SHUFFLES = 1000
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
    """phrases in text order: the opening measures compare neighbouring lines, so never sample at random"""
    return [run for run in HAN.findall(genre_text(genre)) if len(run) > 1]


def is_parallel(four):
    x, a, again, b = four
    return x == again and a != b and x != a


def parallel_phrases():
    """X a X b phrase → how often the medical books have it"""
    return Counter(line[i:i + 4] for line in genre_lines(DEFAULT_GENRE) for i in range(len(line) - 3) if is_parallel(line[i:i + 4]))


@cache
def word_sound(word, character, variety):
    """best similarity of any syllable of the word to the character in the variety"""
    reading = readings(VARIETIES[variety]).get(character)
    return max((similarity(s, variety, *plain(reading, variety)) for s, _ in units([word], "syllable")), default=0) if reading else 0


def frame_fit(four, phrase):
    """(geometric mean of the three sound matches, dialect): X, a and b must all be read in the same dialect"""
    return max(((word_sound(four[0], phrase[0], v) * word_sound(four[1], phrase[1], v) * word_sound(four[3], phrase[3], v)) ** (1 / 3), v)
               for v in FUZZY_VARIETIES)


def spelled(word):
    return f"{word} {glyphs(word)} {shown(word)}"


def heard(phrase, variety):
    return " ".join(readings(VARIETIES[variety]).get(c, "–") for c in phrase)


def parallel():
    phrases = parallel_phrases()
    lines = defaultdict(list)
    for t in tokens():
        lines[t.folio, t.line].append(t.word)
    frames = [(place, line[i:i + 4]) for place, line in lines.items() for i in range(len(line) - 3)
              if is_parallel(line[i:i + 4]) and all(w.isalpha() and w.isascii() for w in line[i:i + 4])]
    found = [(sorted(((*frame_fit(four, p), p) for p in phrases), reverse=True)[:PHRASES_PER_FRAME], place, four) for place, four in frames]
    found.sort(key=lambda row: -row[0][0][0])
    pool = [w for line in lines.values() for w in line if w.isalpha() and w.isascii()]
    best = [row[0][0][0] for row in found]
    controls = []
    for _ in range(PARALLEL_CONTROLS):
        fakes = [(x := random.choice(pool), random.choice(pool), x, random.choice(pool)) for _ in frames]
        controls.append(statistics.mean(max(frame_fit(four, p)[0] for p in phrases) for four in fakes))
    out = ["# Voynich lines of the shape X a X b beside the parallel phrases of the medical books  ",
           "Made by `probes/genre_patterns.py --parallel`. Sound match 1 = X, a and b all fit in the same dialect. Candidates, not readings.  ", "",
           f"- {len(frames)} places in the Voynich, {len(phrases)} different phrases ({phrases.total()} places) in 黃帝內經, 傷寒論 and 本草.  ",
           f"- Mean best match {statistics.mean(best):.3f}; the same number of frames made of random Voynich words {statistics.mean(controls):.3f} "
           f"± {statistics.pstdev(controls):.3f} (z {z(statistics.mean(best), controls):+.1f}).  ", "",
           "## Frame words: which words stand twice  ", "| Voynich | times | second words | phrase words that sound like it |  ", "|---|---|---|---|  "]
    by_frame, chinese_frames = defaultdict(list), Counter(p[0] for p in phrases.elements())
    for _, four in frames:
        by_frame[four[0]].append(f"{four[1]} … {four[3]}")
    for word, pairs in sorted(by_frame.items(), key=lambda row: -len(row[1]))[:FRAME_WORDS_SHOWN]:
        fits = sorted(((max((word_sound(word, c, v), v) for v in FUZZY_VARIETIES), n, c) for c, n in chinese_frames.items()), reverse=True)
        out.append(f"| {spelled(word)} | {len(pairs)} | {', '.join(pairs[:4])} | "
                   + ", ".join(f"{c} {score:.2f} {FUZZY_VARIETIES[v]} ({n}×)" for (score, v), n, c in fits[:5]) + " |  ")
    out += ["", f"## The {PARALLEL_SHOWN} best by sound  "]
    for options, (folio, line), four in found[:PARALLEL_SHOWN]:
        out += [f"- **{folio}.{line}** {' · '.join(map(spelled, four))}  "]
        out += [f"  - {score:.2f} {FUZZY_VARIETIES[v]}: **{p}** ({heard(p, v)}), {phrases[p]}×  " for score, v, p in options]
        out += [f"  - line: {' '.join(lines[folio, line][:16])}  "]
    PARALLEL_NOTE.write_text("\n".join(out) + "\n")
    print("\n".join(out))


def water_frame(line):
    """(start, end) of the first water word, then only qok-like words, then chckhy / shckhy; None without one"""
    for i, word in enumerate(line):
        if WATER.fullmatch(word):
            for j in range(i + 2, min(i + 2 + FRAME_REACH, len(line))):
                if not MIDDLE.fullmatch(line[j - 1]):
                    break
                if REMOVE.fullmatch(line[j]):
                    return i, j
    return None


def frame_list():
    lines, sections = defaultdict(list), {}
    for t in tokens():
        lines[t.folio, t.line].append(t.word)
        sections[t.folio] = t.I
    found = {place: hit for place, line in lines.items() if (hit := water_frame(line))}
    stirred = [sum(water_frame(line) is not None for line in g.shuffled(lines.values())) for _ in range(FRAME_SHUFFLES)]
    backward = sum(water_frame(line[::-1]) is not None for line in lines.values())
    out = ["# Water word + qok- word + chckhy / shckhy in one line  ", "Made by `probes/genre_patterns.py --frame`. Frame seen on f81v.17–19.  ", "",
           f"- {len(found)} lines have it; with the words of each line stirred {statistics.mean(stirred):.1f} ± {statistics.pstdev(stirred):.1f}, at most {max(stirred)} "
           f"in {FRAME_SHUFFLES} rounds (z {z(len(found), stirred):+.1f}). Read from right to left: {backward}.  ",
           f"- By section: {', '.join(f'{s} {n}' for s, n in Counter(sections[f] for f, _ in found).most_common())}.  ",
           "- Middle words: " + ", ".join(f"{w} {n}" for w, n in Counter(" ".join(lines[k][i + 1:j]) for k, (i, j) in found.items()).most_common()) + "  ", ""]
    for (folio, line), (i, j) in found.items():
        words = lines[folio, line]
        out += [f"- **{folio}.{line}** ({sections[folio]}) {' '.join(words[:i])} **{' '.join(words[i:j + 1])}** {' '.join(words[j + 1:])}  ",
                f"  - {' · '.join(map(spelled, words[i:j + 1]))}  "]
    FRAME_NOTE.write_text("\n".join(out) + "\n")
    print("\n".join(out))


def family(word):
    """the word without front mark, vowel length and the -d- of -dy: qokeedy, okey, lkeey → key"""
    word = FRONT_MARK.sub("", word)
    for pattern, short in FAMILY_MERGES:
        word = re.sub(pattern, short, word)
    return word


def triples(lines):
    return Counter(three for line in lines for three in zip(line, line[1:], line[2:]))


def ranked_frames(lines):
    """[(triple, count, expected from its two pairs, mean of stirred lines, most in stirred lines)] and the share of lines with one of them.
    Expected = pair(a, b) x pair(b, c) / b in the middle: what word order between neighbours alone gives"""
    real, first, second = triples(lines), Counter(), Counter()
    middle = Counter(b for (_, b, _), n in real.items() for _ in range(n))
    for (a, b, c), n in real.items():
        first[a, b] += n
        second[b, c] += n
    stirred = [triples(g.shuffled(lines)) for _ in range(SHUFFLES)]
    rows = [(three, n, first[three[:2]] * second[three[1:]] / middle[three[1]], statistics.mean(s[three] for s in stirred), max(s[three] for s in stirred))
            for three, n in real.items() if n >= FRAMES_MIN]
    kept = sorted((row for row in rows if row[1] > row[4]), key=lambda row: -(row[1] - row[2]) / row[2] ** .5)
    names = {row[0] for row in kept}
    chance = statistics.mean(sum(n for three, n in s.items() if n >= FRAMES_MIN) for s in stirred)
    return kept, sum(any(three in names for three in triples([line])) for line in lines) / len(lines), sum(n for n in real.values() if n >= FRAMES_MIN), chance


def fixed_frames():
    places = defaultdict(list)
    for t in tokens():
        if t.word.isalpha() and t.word.isascii():
            places[t.folio, t.line].append(t.word)
    families = {k: [family(w) for w in line] for k, line in places.items()}
    kept, share, inside, chance = ranked_frames(list(families.values()))
    book = next(name for name in TEXTS if RECIPE_BOOK in str(name) or RECIPE_BOOK in str(TEXTS[name]))
    chinese = [list(run) for run in HAN.findall(body(TEXTS[book]))]
    theirs_kept, their_share, their_inside, their_chance = ranked_frames(chinese)
    out = ["# Runs of three word families that come more often than chance  ", "Made by `probes/genre_patterns.py --frames`. Front marks, vowel length and the -d- of -dy ignored.  ", "",
           "| text | lines | frames above every stirred version | lines with one | places in repeated runs | stirred |  ", "|---|---|---|---|---|---|  ",
           f"| Voynich | {len(families)} | {len(kept)} | {share:.0%} | {inside} | {chance:.0f} |  ",
           f"| {book}, characters | {len(chinese)} | {len(theirs_kept)} | {their_share:.0%} | {their_inside} | {their_chance:.0f} |  ", "",
           "neighbours = what the two pairs explain without a fixed frame.  ", "", "| frame | count | neighbours | stirred | most | examples |  ", "|---|---|---|---|---|---|  "]
    for three, n, expected, mean, most in kept[:FRAMES_SHOWN]:
        hits = [f"{k[0]}.{k[1]} {' '.join(places[k][i:i + 3])}" for k, line in families.items() for i in range(len(line) - 2) if tuple(line[i:i + 3]) == three]
        out.append(f"| **{' '.join(three)}** {' '.join(map(glyphs, three))} | {n} | {expected:.1f} | {mean:.1f} | {most} | {'; '.join(hits[:FRAME_EXAMPLES])} |  ")
    out += ["", f"{book}: " + ", ".join(f"{''.join(three)} {n} ({expected:.0f})" for three, n, expected, *_ in sorted(theirs_kept, key=lambda row: -row[1])[:FRAMES_SHOWN]) + "  "]
    FRAMES_NOTE.write_text("\n".join(out) + "\n")
    print("\n".join(out))


def returns(lines, gap):
    """places where a word comes back `gap` words later with none of the words between equal to it"""
    return [line[i:i + gap + 1] for line in lines for i in range(len(line) - gap) if line[i] == line[i + gap] and line[i] not in line[i + 1:i + gap]]


def return_rows(lines):
    """per gap: (times chance, z) against stirred lines"""
    stirred = [g.shuffled(lines) for _ in range(SHUFFLES)]
    row = []
    for gap in RETURN_GAPS:
        chance = [len(returns(s, gap)) for s in stirred]
        real = len(returns(lines, gap))
        row.append((real, real / (statistics.mean(chance) or 1), z(real, chance)))
    return row


def pair_shapes(lines):
    """(A B A B, A B A C): the whole pair comes back, or only its first word before a new one"""
    fours = [line[i:i + 4] for line in lines for i in range(len(line) - 3) if line[i] == line[i + 2] and line[i] not in (line[i + 1], line[i + 3])]
    whole = sum(four[1] == four[3] for four in fours)
    return whole, len(fours) - whole


def shape_row(lines):
    chance = list(zip(*(pair_shapes(g.shuffled(lines)) for _ in range(SHUFFLES))))
    return " | ".join(f"{real} against {statistics.mean(c):.1f}, at most {max(c)}" for real, c in zip(pair_shapes(lines), chance))


def cut(text):
    """the characters of a text in lines of RETURN_LINE, punctuation dropped"""
    characters = "".join(HAN.findall(text))
    return [characters[i:i + RETURN_LINE] for i in range(0, len(characters), RETURN_LINE)]


def word_returns():
    voynich = g.voynich()[1]
    hands = defaultdict(list)
    for t in tokens():
        if t.L in "AB":
            hands[t.L, t.folio, t.line].append(t.word)
    books = {name: cut(body(TEXTS[name])) for name in TEXTS}
    books |= {genre: cut(genre_text(genre)) for genre in GENRES}
    corpora = {"Voynich words": voynich} | {f"Voynich words, {hand}": [line for k, line in hands.items() if k[0] == hand] for hand in "AB"}
    corpora["Voynich families"] = [[family(w) for w in line] for line in voynich]
    corpora |= books
    out = ["times chance (z) that a word or character comes back after 0, 1, 2, 3 others; chance = the same line stirred", "",
           "| text | lines | " + " | ".join(f"after {gap - 1}" for gap in RETURN_GAPS) + " |", "|---" * (len(RETURN_GAPS) + 2) + "|"]
    for name, lines in corpora.items():
        out.append(f"| {name} | {len(lines)} | " + " | ".join(f"×{times:.2f} ({score:+.0f})" for _, times, score in return_rows(lines)) + " |")
    out += [""] + [f"{name}: " + ", ".join(f"{''.join(four)} {n}" for four, n in Counter("".join(x) for x in returns(lines, 2)).most_common(RETURN_EXAMPLES))
                   for name, lines in books.items()]
    out += ["", "| text | A B A B | A B A C |", "|---|---|---|"] + [f"| {name} | {shape_row(lines)} |" for name, lines in corpora.items()]
    RETURN_OUT.write_text("\n".join(out) + "\n")
    print("\n".join(out))


def page_runs(pages, length):
    """run → {page: the lines it stands in}"""
    found = defaultdict(lambda: defaultdict(set))
    for (page, line), words in pages.items():
        for i in range(len(words) - length + 1):
            found[tuple(words[i:i + length])][page].add(line)
    return found


def refrains(pages):
    """[(run, page, lines on the page, lines elsewhere)]"""
    out = []
    for length in (2, 3):
        for run, by_page in page_runs(pages, length).items():
            page, here = max(by_page.items(), key=lambda row: len(row[1]))
            everywhere = sum(map(len, by_page.values()))
            if len(here) >= REFRAIN_LINES and len(here) >= REFRAIN_SHARE * everywhere:
                out.append((run, page, sorted(here), everywhere - len(here)))
    return out


def page_refrains():
    places = defaultdict(list)
    for t in tokens():
        if t.word.isalpha() and t.word.isascii() and t.locus.startswith("P"):
            places[t.folio, t.line].append(t.word)
    families = {k: [family(w) for w in line] for k, line in places.items()}
    kept = sorted(refrains(families), key=lambda row: (-len(row[0]), -len(row[2]), row[3]))
    stirred = [Counter(len(run) for run, *_ in refrains(dict(zip(families, g.shuffled(families.values()))))) for _ in range(SHUFFLES)]
    real = Counter(len(run) for run, *_ in kept)
    out = ["# Line parts that one page repeats and other pages do not  ", "Made by `probes/genre_patterns.py --refrains`. Word families: front mark, vowel length and the -d- of -dy ignored.  ",
           f"A refrain stands in {REFRAIN_LINES} or more lines of its page and has at least {REFRAIN_SHARE:.0%} of its places there.  ", ""]
    for length in (3, 2):
        chance = [s[length] for s in stirred]
        out.append(f"- {length} words: {real[length]} refrains; words of each line stirred {statistics.mean(chance):.1f}, at most {max(chance)}.  ")
    for run, page, here, elsewhere in kept:
        out += ["", f"**{page}: {' '.join(run)}** {' '.join(map(glyphs, run))}, {len(here)} lines, elsewhere {elsewhere}  "]
        for line in here:
            i = next(i for i in range(len(families[page, line])) if tuple(families[page, line][i:i + len(run)]) == run)
            words = places[page, line]
            out.append(f"- {line}: {' '.join(words[:i])} **{' '.join(words[i:i + len(run)])}** {' '.join(words[i + len(run):])}  ")
    REFRAINS_NOTE.write_text("\n".join(out) + "\n")
    print("\n".join(out))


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
    MODES = {"--parallel": parallel, "--frames": fixed_frames, "--frame": frame_list, "--return": word_returns, "--refrains": page_refrains}
    next((run for flag, run in MODES.items() if flag in sys.argv), main)()
