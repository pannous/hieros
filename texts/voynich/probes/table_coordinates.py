#!/usr/bin/env python3
"""Is a Voynich word a coordinate in a table (start = row, end = column, chosen independently, as in Llull's wheels,
Trithemius' tables or a Chinese rhyme table), or do its start and end depend on each other, as in a language?
(user 2026-12-22: "table coordinates")

For every text, each word is cut into a start (its first k units) and an end (its last k units); only words of at
least 2k units count, so the two never overlap.
  dependence  mutual information of start and end over the smaller of their entropies, minus the same for the ends
              shuffled among the words (the floor a perfectly free table reaches with this many words): 0 = table
  grid fill   cells filled among the most frequent starts × ends, over the cells a free table of the same size fills:
              1 = table, lower = a language's gaps
Calibration: Latin, Arabic, Hebrew words (letters); Chinese syllables in pinyin; Chinese characters respelled by
their 反切 fanqie (upper speller = initial row, lower speller = rhyme column: a historical table code), as speller
characters and as pinyin; a real table cipher
(Trithemius' Polygraphia III); optional files in probes/data (a missing one is reported, not skipped silently): languages with and without vowel harmony, magic-name lists; a free table drawn from the Voynich margins
(should score 0 and 1).

usage: PYTHONPATH=. python3 table_coordinates.py
"turkic": is the Voynich an agglutinative harmony language such as Old Uyghur (user's choice 2026-12-29)? (1) how many different word
ends (last 1, 2, 3 units) cover COVERED of the running words, Voynich against Turkish, Finnish, Basque, Japanese and Latin; (2) the
front mark (qo, o, y, none) against the first vowel sign of the body, observed over expected: harmony would split the marks by vowel.
PYTHONPATH=. python3 table_coordinates.py turkic > table_coordinates_turkic.out"""
import math
import random
import re
import sys
from collections import Counter

from entropy_languages import CHINESE, DATA, LATIN, body, han, unihan
from key_fit import ALPHABETS, CHINESE_INITIAL, HEBREW_FINALS, TEXTS, bare
from read_aloud import UNITS, VARIANT_SIGNS
from voynich_corpus import tokens

SEED = 1
WORDS = 20_000  # words per text, so the sampling floor is comparable
DISTINCT_WORDS = 2_500  # sample of distinct words per text: name lists hardly repeat, running text does
SPLITS = (1, 2)  # units in the start and in the end
SHUFFLES = 5
GRID = 15  # most frequent starts and ends in the fill measure
COVERED, END_UNITS, SHOWN_ENDS = 0.95, (1, 2, 3), 12
FRONT_MARKS, BODY_VOWELS = ("qo", "o", "y", ""), ("a", "e", "o", "")
UNIHAN_READINGS = "Unihan_Readings.txt"
# optional comparison files in probes/data: running text, or one name per line ("#" lines are comments)
FILE_TEXTS = {"Basque (no harmony)": "basque.txt", "Japanese romaji (no harmony)": "japanese_romaji.txt", "Turkish (harmony)": "turkish.txt",
              "Finnish (harmony)": "finnish.txt"}
NAME_FILES = "names_*.txt"
# Trithemius, Polygraphia III (1508/1518): 132 columns of invented words, fixed stem + an ending that carries the letter
# (transcribed by J. Hermes, github.com/hermesj/R_Voynich_Stats)
TRITHEMIUS_KEY = DATA / "trithemius" / "polygraphia_III_key.csv"
TRITHEMIUS_COLUMNS = {"Trithemius cipher, all 132 columns": 132, "Trithemius cipher, first 10 columns": 10}


def voynich_words():
    return [UNITS.findall(t.word.translate(VARIANT_SIGNS)) for t in tokens()]


def alphabetic_words(language):
    text = DATA.joinpath(TEXTS[language]).read_text() if language in TEXTS else body(LATIN)
    return [list(w) for w in re.findall(f"[{ALPHABETS[language]}]+", text.lower().translate(HEBREW_FINALS))]


def chinese_syllables():
    """pinyin syllables as initial + final letters (one unit for the initial, as the rhyme tables have it)"""
    readings = unihan("kMandarin")
    out = []
    for character in han(CHINESE["西遊記"]):
        if character in readings and (syllable := bare(readings[character])):
            initial = CHINESE_INITIAL.match(syllable).group()
            out.append(([initial] if initial else []) + list(syllable[len(initial):]))
    return out


def fanqie_words(as_pinyin):
    """each character of the novel replaced by its first fanqie pair: [upper, lower] speller characters, or their
    pinyin letters joined into one word"""
    fanqie = {}
    for line in (DATA / UNIHAN_READINGS).read_text().splitlines():
        if line.startswith("U+") and (parts := line.split("\t"))[1] == "kFanqie":
            fanqie[chr(int(parts[0][2:], 16))] = parts[2].split()[0]
    readings = unihan("kMandarin")
    words = []
    for character in han(CHINESE["西遊記"]):
        if character in fanqie:
            upper, lower = fanqie[character]
            if not as_pinyin:
                words.append([upper, lower])
            elif upper in readings and lower in readings:
                words.append(list(bare(readings[upper]) + bare(readings[lower])))
    return words


def file_words(name):
    """words of a running text, or one entry per line for name lists; None when the file is missing"""
    path = DATA / name
    if not path.exists():
        print(f"missing: {path}")
        return None
    lines = [line for line in path.read_text().lower().splitlines() if not line.startswith("#")]
    if name.startswith("names_"):
        return [list(re.sub(r"[^\w]", "", line)) for line in lines if line.strip()]
    return [list(w) for w in re.findall(r"[^\W\d_]+", " ".join(lines))]


def trithemius_words(columns):
    """the Latin text enciphered letter by letter, one table column after the other, as Trithemius prescribes"""
    letters, *rows = [[c.strip() for c in line.split(",")] for line in TRITHEMIUS_KEY.read_text().splitlines()]
    tables = [dict(zip(letters, row)) for row in rows[:columns]]
    plain = [c for c in body(LATIN).lower().translate(str.maketrans("jv", "iu")) if c in tables[0]]
    return [list(tables[i % len(tables)][c]) for i, c in enumerate(plain[:WORDS])]


def entropy(counts):
    total = sum(counts.values())
    return -sum(n / total * math.log2(n / total) for n in counts.values())


def normalized_information(pairs):
    starts, ends = Counter(s for s, _ in pairs), Counter(e for _, e in pairs)
    information = entropy(starts) + entropy(ends) - entropy(Counter(pairs))
    return information / min(entropy(starts), entropy(ends))


def grid_cells(pairs):
    starts = [s for s, _ in Counter(s for s, _ in pairs).most_common(GRID)]
    ends = [e for e, _ in Counter(e for _, e in pairs).most_common(GRID)]
    seen = set(pairs)
    return sum((s, e) in seen for s in starts for e in ends)


def measures(words, k, rng, size):
    words = [w for w in words if len(w) >= 2 * k]
    words = rng.sample(words, min(size, len(words)))
    pairs = [(tuple(w[:k]), tuple(w[-k:])) for w in words]
    ends = [e for _, e in pairs]
    floor, free_cells = 0.0, 0
    for _ in range(SHUFFLES):
        rng.shuffle(ends)
        shuffled = [(s, e) for (s, _), e in zip(pairs, ends)]
        floor += normalized_information(shuffled) / SHUFFLES
        free_cells += grid_cells(shuffled) / SHUFFLES
    return len(pairs), normalized_information(pairs) - floor, grid_cells(pairs) / free_cells


def free_table(words, k, rng):
    """words drawn as independent start × end from the margins of the given words: the pure-table control"""
    words = [w for w in words if len(w) >= 2 * k]
    starts, ends = [w[:k] for w in words], [w[-k:] for w in words]
    return [rng.choice(starts) + rng.choice(ends) for _ in range(WORDS)]


def main():
    rng = random.Random(SEED)
    voynich = voynich_words()
    texts = {"Latin": alphabetic_words("Latin"), "Arabic": alphabetic_words("Arabic"),
             "Hebrew": alphabetic_words("Hebrew"), "Chinese syllables (pinyin)": chinese_syllables(),
             "Chinese fanqie (speller characters)": fanqie_words(False),
             "Chinese fanqie (pinyin of both spellers)": fanqie_words(True)}
    texts.update({label: words for label, name in FILE_TEXTS.items() if (words := file_words(name))})
    texts.update({label: trithemius_words(columns) for label, columns in TRITHEMIUS_COLUMNS.items()})
    names = [w for path in sorted(DATA.glob(NAME_FILES)) for w in file_words(path.name)]
    if names:
        texts[f"magic names ({len(names)})"] = names
    texts["Voynich"] = voynich
    distinct = {name: [list(w) for w in sorted(set(map(tuple, words)))] for name, words in texts.items()}
    for title, group, size in (("running words", texts, WORDS), ("distinct words", distinct, DISTINCT_WORDS)):
        print(f"\n{title}\ntext | k | words | dependence (0 = free table) | grid fill (1 = free table)")
        for k in SPLITS:
            free = free_table(group["Voynich"], k, rng)
            for name, words in {**group, "free table from Voynich margins": free}.items():
                if not [w for w in words if len(w) >= 2 * k]:
                    continue
                n, dependence, fill = measures(words, k, rng, size)
                print(f"{name} | {k} | {n} | {dependence:.3f} | {fill:.2f}")


def ends_needed(words, k):
    ends = Counter("".join(w[-k:]) for w in words if len(w) > k)
    running, needed = 0, 0
    for needed, (_, n) in enumerate(ends.most_common(), 1):
        running += n
        if running >= COVERED * ends.total():
            break
    return needed, " ".join(e for e, _ in ends.most_common(SHOWN_ENDS))


def front_and_vowel(word):
    mark = next((m for m in FRONT_MARKS if m and word.startswith(m) and len(word) > len(m)), "")
    vowel = re.search("[aeo]", word[len(mark):])
    return mark, vowel.group() if vowel else ""


def turkic():
    texts = {"Voynich": voynich_words(), "Latin": alphabetic_words("Latin")}
    texts.update({label: words for label, name in FILE_TEXTS.items() if (words := file_words(name))})
    print(f"different word ends (last k units) that cover {COVERED:.0%} of the running words; the commonest")
    for name, words in texts.items():
        for k in END_UNITS:
            needed, common = ends_needed(words, k)
            print(f"{name:30} k={k}  {needed:5}   {common}")
    pairs = Counter(front_and_vowel(t.word) for t in tokens() if t.locus == "P")
    marks, vowels = Counter(), Counter()
    for (m, v), n in pairs.items():
        marks[m] += n
        vowels[v] += n
    print("\nfront mark against the first vowel sign of the body (paragraph text), observed / expected; '' = none")
    for m in FRONT_MARKS:
        print(f"  {m or '-':3} " + "  ".join(f"{v or 'none'}: {pairs[m, v]:5} ({pairs[m, v] * pairs.total() / (marks[m] * vowels[v]):.2f})" for v in BODY_VOWELS))


if __name__ == "__main__":
    turkic() if "turkic" in sys.argv else main()
