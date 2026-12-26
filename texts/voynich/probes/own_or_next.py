#!/usr/bin/env python3
"""Free choice between a letter's own ring sign and its neighbour (night shift 2026-12-26). Isidore's shift "for A write B" used only when
the pen prefers it: a letter is written with its own ring sign or with the next one, whichever flows better after the word before. So the
word before would influence the next word without any key, and the same letter would have two signs.
Reading: every ring sign has two letters (its place, or the place before / after); the row of choices that looks most like Latin is taken.
Beside it: the same freedom with the ring signs dealt to the places at random, and a real text that was written this way.
Second question: not a free choice, but the ending of the word before decides (after -y, -n, -r, -l, other: own sign or neighbour).
Languages: Latin, Bavarian (Megenberg), German recipes (CoReMA).
usage: PYTHONPATH=. python3 own_or_next.py > own_or_next.out"""
import random
from multiprocessing import Pool

from recipe_repetition import RECIPES, recipe_book
from ring_dot_vowels import german_words
from ring_syllables import DIRECTIONS, ISIDORE_LATIN, LATIN_WORDS, interpolated_chance
from spell_key_checks import RING
from spell_key_without_x import LINES
from spell_shift import LATIN

DEALS, SIZE, SEED, BEST_LINES = 100, 5000, 1, 8
SHOWN = [("f1r", 1), ("f1r", 2), ("f3r", 1), ("f78r", 3), ("f78r", 4), ("f103r", 1), ("f103r", 2), ("f116r", 1)]
FULL = LATIN.upper().replace("V", "")  # u and v are one letter; W and J do not exist
FULL = FULL.replace("T", "TU")
ALPHABETS = {"Isidore's 17": ISIDORE_LATIN, "full 22": FULL}
CHOICES = {"own or the letter before": (0, -1), "own or the letter after": (0, 1)}
OFF_RING = {"a": "AU", "e": "EI", "i": "I", "n": "NM"}  # o has a ring place but may also be the plain vowel; h only marks the bench
SIGNS = [s for s in RING if s != "o"]
ENDINGS = "ynrl"  # what the word before may end in; everything else is one more class
RECIPE_WORDS = [w for path in sorted(RECIPES.glob("b*.xml")) for w in recipe_book(path)[1]]


def spelled(words, alphabet):
    """the text in the letters of this alphabet; h is not a letter for Isidore ("only a sign of breath")"""
    small = {"J": "I", "V": "U", "W": "U"} | ({"K": "C", "Q": "C", "Z": "S", "Y": "I", "X": "S"} if alphabet == ISIDORE_LATIN else {})
    return "".join(x for x in "".join(words).upper().translate(str.maketrans(small)) if x in alphabet)


LANGUAGES = {"Bavarian": german_words(), "German recipes": RECIPE_WORDS, "Latin": LATIN_WORDS}
RUNS = {(name, alphabet): spelled(words, letters) for name, words in LANGUAGES.items() for alphabet, letters in ALPHABETS.items()}
CHANCES = {key: interpolated_chance(run) for key, run in RUNS.items()}


def letters_of(places, alphabet, choice):
    """sign → the letters it may stand for"""
    size = len(alphabet)
    table = {s: "".join(dict.fromkeys(alphabet[(p - 1 + step) % size] for step in choice)) for s, p in places.items()}
    return OFF_RING | table | {"o": "OA"}


def likeliest(options, chance):
    """(bits a letter, reading) of the choices that together look most like the language; options = the letters each sign may stand for"""
    paths = {("", ""): (0.0, None)}
    for letters in options:
        new = {}
        for (a, b), (score, past) in paths.items():
            for c in letters:
                value = score - (chance(a, b, c) if a else 0)
                if (b, c) not in new or value < new[b, c][0]:
                    new[b, c] = value, (past, c)
        paths = new
    score, past = min(paths.values(), key=lambda x: x[0])
    read = []
    while past:
        past, letter = past
        read.append(letter)
    return score / max(1, len(options) - 2), "".join(read[::-1])


def bare(line):
    return [w for w in (w.replace("h", "") for w in line) if w]


def written(direction):
    """all lines in this pen direction, h taken off"""
    return {place: DIRECTIONS[direction](bare(line)) for place, line in LINES.items()}


def free(words, places, case):
    """every ring sign: own letter or neighbour"""
    _, alphabet, choice, _ = case
    table = letters_of(places, ALPHABETS[alphabet], CHOICES[choice])
    return [table[s] for w in words for s in w]


def ending_class(word):
    return word[-1] if word[-1] in ENDINGS else "other"


def decided(words, places, case, moved):
    """after a word with an ending in `moved` all ring signs are read as the neighbour, else as their own letter"""
    _, alphabet, choice, _ = case
    tables = [letters_of(places, ALPHABETS[alphabet], [step]) for step in CHOICES[choice]]
    return [tables[bool(i) and ending_class(words[i - 1]) in moved][s] for i, w in enumerate(words) for s in w]


def spaced(words, read):
    letters = iter(read)
    return " ".join("".join(next(letters) for _ in w) for w in words)


def sample(direction):
    """lines from the entire book"""
    text = written(direction)
    places = random.Random(SEED).sample(sorted(text), len(text))
    chosen, size = [], 0
    for p in places:
        chosen.append(text[p])
        size += sum(map(len, text[p]))
        if size >= SIZE:
            return chosen


def measured_free(job):
    case, places = job
    return likeliest([o for line in sample(case[0]) for o in free(line, places, case)], CHANCES[case[3], case[1]])[0], None


def measured_decided(job):
    """the best set of endings that move the next word, found by turning them on and off one at a time"""
    case, places = job
    lines, moved = sample(case[0]), frozenset()

    def bits(some):
        return likeliest([o for line in lines for o in decided(line, places, case, some)], CHANCES[case[3], case[1]])[0]
    best = bits(moved)
    for ending in [*ENDINGS, "other"] * 2:
        new = bits(moved ^ {ending})
        if new < best:
            best, moved = new, moved ^ {ending}
    return best, moved


def written_so(case):
    """the language put into this cipher with random choices and read back: (bits, share of letters right, letters without a sign)"""
    _, alphabet, choice, language = case
    table, rng = letters_of(RING, ALPHABETS[alphabet], CHOICES[choice]), random.Random(SEED)
    signs_for = {}
    for sign, letters in table.items():
        for x in letters:
            signs_for.setdefault(x, []).append(sign)
    plain = [x for x in RUNS[language, alphabet][:SIZE * 2] if x in signs_for][:SIZE]
    bits, read = likeliest([table[rng.choice(signs_for[x])] for x in plain], CHANCES[language, alphabet])
    return bits, sum(a == b for a, b in zip(plain, read)) / len(plain), "".join(x for x in ALPHABETS[alphabet] if x not in signs_for)


def show(case, options):
    text, chance = written(case[0]), CHANCES[case[3], case[1]]
    for place in SHOWN:
        print(f"  {place[0]}.{place[1]:<3} {spaced(text[place], likeliest(options(text[place]), chance)[1])}")
    read = sorted((*likeliest(options(words), chance), place) for place, words in text.items() if len("".join(words)) >= 25)
    print("  closest lines of the book:")
    for bits, letters, place in read[:BEST_LINES]:
        print(f"  {bits:.2f} {place[0]}.{place[1]:<3} {spaced(text[place], letters)}   <  {' '.join(LINES[place])}")


def main():
    rng = random.Random(SEED)
    dealt = [RING | dict(zip(SIGNS, rng.sample([RING[s] for s in SIGNS], len(SIGNS)))) for _ in range(DEALS)]
    pens = [d for d in DIRECTIONS if d != "every second word backwards"]
    for language in LANGUAGES:
        cases = [(d, a, c, language) for d in pens for a in ALPHABETS for c in CHOICES]
        for title, measure in (("free choice", measured_free), ("the ending before decides", measured_decided)):
            with Pool() as pool:
                found = pool.map(measure, [(case, places) for case in cases for places in [RING, *dealt]], chunksize=8)
            print(f"\n# {language}, {title}: bits a letter, lower = closer")
            results = []
            for i, case in enumerate(cases):
                (real, moved), *others = found[i * (DEALS + 1):(i + 1) * (DEALS + 1)]
                others = [bits for bits, _ in others]
                results.append((sum(o <= real for o in others) / DEALS, real, case, moved))
                own, right, missing = written_so(case)
                print(f"  {', '.join(case[:3]):70} ring {real:.2f}   dealt {sum(others) / DEALS:.2f}, best {min(others):.2f}, as good or better {results[-1][0]:.0%}"
                      + (f"   | neighbour after {' '.join(sorted(moved)) or 'none'}" if moved is not None else f"   | the language written so {own:.2f}, {right:.0%} of letters come back, no sign for {missing or '-'}"))
            for _, _, case, moved in sorted(results, key=lambda x: x[:2])[:2]:
                print(f"\n### {', '.join(case)}" + (f"; neighbour after {' '.join(sorted(moved)) or 'none'}" if moved is not None else ""))
                show(case, lambda words, case=case, moved=moved: free(words, RING, case) if moved is None else decided(words, RING, case, moved))


if __name__ == "__main__":
    main()
