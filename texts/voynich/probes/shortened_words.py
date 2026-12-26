#!/usr/bin/env python3
"""One Voynich word = one whole word, shortened by a fluent rule (night shift 2026-12-26, follow-up of letter_per_word.py).
1 forwards: Latin and Bavarian written by such rules, with and without a shift carried over from the word before; which comes out like Voynich?
  Then the same with wordy letters: the first and the last letter are each written with two signs (a table of five by five), the middle with one.
2 back: for the closest rules the best key from Voynich signs to letters, read by eye; every shortened form with the commonest words it may stand for.
usage: PYTHONPATH=. python3 shortened_words.py > shortened_words.out"""
import random
import re
from collections import Counter, defaultdict
from functools import cache
from multiprocessing import Pool
from statistics import median

from entropy_languages import entropies
from letter_per_word import LANGUAGE, bits, cut_like, dealt
from own_or_next import LANGUAGES, SHOWN
from recipe_repetition import average
from ring_full_alphabet import joined
from spell_key_checks import RING, hits
from spell_key_without_x import LINES, SIGNS, WORDS
from spell_shift import LATIN, SEED, best_keys, costs

SIZE, CLOSEST, MEANINGS, MARK = 23000, 3, 2, "q"
V = "aeiouy"
ALIKE = str.maketrans("bdgkqvzxyh", "ptccpfssic")  # letters that sound alike written with one sign, h apart from that as breath
VOWELS_ALIKE = str.maketrans("aeiou", "aeeoo")


def last_syllable(w):
    return re.search(f"[^{V}]?[{V}]+[^{V}]*$|.$", w)[0]


def first_syllable(w):
    return re.match(f"[^{V}]*[{V}]*", w)[0]


def once(first, last, w):
    """beginning + end, never overlapping"""
    return w if len(first) + len(last) >= len(w) else first + last


RULES = {"whole word": lambda w: w,
         "first letter + last two": lambda w: once(w[0], w[-2:], w),
         "first two + last two": lambda w: once(w[:2], w[-2:], w),
         "first letter + last syllable": lambda w: once(w[0], last_syllable(w), w),
         "first syllable + last letter": lambda w: once(first_syllable(w), w[-1], w),
         "first syllable + last syllable": lambda w: once(first_syllable(w), last_syllable(w), w),
         "last three letters": lambda w: w[-3:],
         "last four letters": lambda w: w[-4:],
         "consonants + last vowel on": lambda w: re.sub(f"[{V}]", "", w[:-len(last_syllable(w))]) + last_syllable(w)}
SPELLINGS = {"": lambda w: w, ", sounds alike = one sign": lambda w: w.translate(ALIKE),
             ", sounds and vowels alike = one sign": lambda w: w.translate(ALIKE).translate(VOWELS_ALIKE)}


def moved(line):
    """Isidore's next letter for the first sign after a word that ends in a consonant"""
    return [LATIN[(LATIN.index(w[0]) + 1) % len(LATIN)] + w[1:] if i and line[i - 1][-1] not in V else w for i, w in enumerate(line)]


def marked(line):
    """a mark before the word after a word that ends in a vowel, as qo- after -y"""
    return [MARK + "o" + w if i and line[i - 1][-1] in V else w for i, w in enumerate(line)]


CARRIED = {"": lambda line: line, ", first letter shifted by the end before": moved, ", mark set by the end before": marked}


WORDY_RULES = {"first + last": lambda w: once(w[0], w[-1], w)[:3],
               "first + first vowel + last": lambda w: once(w[0], (re.findall(f"[{V}]", w[1:-1]) or [""])[0] + w[-1], w)[:3],
               "first + last vowel + last": lambda w: once(w[0], (re.findall(f"[{V}]", w[1:-1]) or [""])[-1] + w[-1], w)[:3],
               "first two + last": lambda w: once(w[:2], w[-1], w)[:3],
               "first two + last two": lambda w: once(w[:2], w[-2:], w)}
SIGN_TABLES = {"own signs for start and end": ("ABCDE", "FGHIK", "abcde", "fghik"),  # start: row and column sign; end: row and column sign
               "second sign of the start = first of the end": ("ABCDE", "FGHIK", "FGHIK", "fghik")}
TURNING = "fg"  # after a word that ends in one of these signs the next word's first sign moves one on in its table


def wordy(w, tables):
    """k…m → two signs for the first letter, two for the last, the letters between as they are"""
    row, column, end_row, end_column = tables
    first, last = divmod(LATIN.index(w[0]), 5), divmod(LATIN.index(w[-1]), 5)
    return row[first[0]] + column[first[1]] + (w[1:-1].translate(MIDDLE) + end_row[last[0]] + end_column[last[1]] if len(w) > 1 else "")


def turned(line, row):
    """the carried shift as the pen meets it: the last sign written decides about the next first sign"""
    return [row[(row.index(w[0]) + 1) % 5] + w[1:] if i and line[i - 1][-1] in TURNING else w for i, w in enumerate(line)]


MIDDLE = {ord(x): chr(0x3b1 + i) for i, x in enumerate(LATIN)}  # signs of their own for the middle


def plain(words):
    return [w for w in (re.sub(f"[^{LATIN}]", "", w.lower().replace("u", "v").replace("j", "i").replace("w", "v")) for w in words) if w]


def vowelled(words):
    """u stays u inside a word, so that the rules find the vowels"""
    return [re.sub("^u(?=[aeiou])", "v", w.lower().replace("j", "i").replace("w", "v")) for w in words]


def profile(lines):
    words = [w for line in lines for w in line]
    h1, h2, _ = entropies(" ".join(words))
    end_start = links_between(lines)
    kinds, top, twice, twins = average(words)
    return [sum(map(len, words)) / len(words), h1, h2, kinds, top, twice, twins, end_start]


def links_between(lines):
    """bits the last sign of a word tells about the first of the next, chance taken off"""
    pairs = [(a[-1], b[0]) for line in lines for a, b in zip(line, line[1:])]
    return bits(pairs) - bits(dealt(pairs, random.Random(SEED)))


NAMES = ("signs a word", "h1", "h2", "different in 3000", "top ten %", "twice %", "near twins %", "end-start link")
SPREAD = (1, .3, .3, 250, 8, .5, 1.5, .06)  # what counts as one step of distance, by the spread between ordinary texts


def distance(a, b):
    return sum(abs(x - y) / s for x, y, s in zip(a, b, SPREAD)) / len(SPREAD)


def written(case, shape):
    language, rule, spelling, carried = case
    words = [SPELLINGS[spelling](RULES[rule](w)) for w in vowelled(LANGUAGES[language])[:SIZE] if w]
    return [CARRIED[carried](line) for line in cut_like(plain(words), shape)]


def wordy_profiles(shape):
    for language in ("Latin", "Bavarian"):
        for rule, shorten in WORDY_RULES.items():
            lines = cut_like(plain([shorten(w) for w in vowelled(LANGUAGES[language])[:SIZE] if w]), shape)
            for signs, tables in SIGN_TABLES.items():
                unmoved = [[wordy(w, tables) for w in line] for line in lines]
                for shift, text in (("no shift", unmoved), ("last sign moves the next first sign", [turned(line, tables[0]) for line in unmoved])):
                    numbers = profile(text)
                    yield distance(numbers, shape_profile()), f"{language}: {rule}; {signs}; {shift}", numbers


@cache
def shape_profile():
    return profile([[joined(w) for w in line] for place, line in LINES.items() if LANGUAGE[place[0]] == "B" and len(line) > 1])


def fitted(case):
    shape = [line for place, line in LINES.items() if LANGUAGE[place[0]] == "B" and len(line) > 1]
    text = [w for line in written(case, shape) for w in line]
    words = Counter({w: n for w, n in WORDS.items() if set(w) <= set(SIGNS)})
    half = len(text) // 2
    own = Counter(text[half:])
    cost = costs(text[:half])
    pairs = [(p, n) for w, n in own.items() for p in zip("^" + w, w + "$")]
    return best_keys(cost, words, SIGNS, random.Random(SEED))[0], sum(cost[p] * n for p, n in pairs) / sum(n for _, n in pairs)


def meanings(case):
    """shortened form → the commonest words it stands for"""
    language, rule, spelling, _ = case
    found = defaultdict(Counter)
    for w in vowelled(LANGUAGES[language]):
        if w and (form := plain([SPELLINGS[spelling](RULES[rule](w))])):
            found[form[0]][w] += 1
    return found


def main():
    texts = {hand: [[joined(w) for w in line] for place, line in LINES.items() if LANGUAGE[place[0]] == hand and len(line) > 1] for hand in "AB"}
    target = {hand: profile(lines) for hand, lines in texts.items()}
    print("## 1 Written by a rule; distance = mean steps from Voynich B\n" + " " * 100 + "  ".join(NAMES))
    for hand, numbers in target.items():
        print(f"  {'Voynich ' + hand:96}      " + "  ".join(f"{x:.2f}" for x in numbers))
    cases = [(language, r, s, c) for language in ("Latin", "Bavarian") for r in RULES for s in SPELLINGS for c in CARRIED]
    results = sorted((distance(numbers := profile(written(case, texts["B"])), target["B"]), case, numbers) for case in cases)
    for far, case, numbers in results[:16] + results[-3:]:
        print(f"  {far:.2f} {case[0] + ': ' + ''.join(case[1:]):92}     " + "  ".join(f"{x:.2f}" for x in numbers))
    print("  by rule, closest case: " + "; ".join(f"{r} {min(far for far, case, _ in results if case[1] == r):.2f}" for r in RULES))
    print("\n  with wordy letters")
    for far, name, numbers in sorted(wordy_profiles(texts["B"])):
        print(f"  {far:.2f} {name:108}     " + "  ".join(f"{x:.2f}" for x in numbers))
    print("\n  end-start link by kind of shift (median of all rules): " + "; ".join(
        f"{language}{c or ', no shift'} {median(n[-1] for _, case, n in results if case[0] == language and case[3] == c):.2f}" for language in ("Latin", "Bavarian") for c in CARRIED))
    chosen = [next(case for _, case, _ in results if case[0] == language and case[1] == rule) for language in ("Latin", "Bavarian")
              for rule in list(dict.fromkeys(case[1] for _, case, _ in results if case[0] == language))[:CLOSEST]]
    with Pool() as pool:
        found = pool.map(fitted, chosen, chunksize=1)
    print("\n## 2 Best key back; bits a letter against the shortened text")
    for case, ((score, key), own) in zip(chosen, found):
        stands_for = meanings(case)
        same = [f"{s}={key[s]}" for off in (0, -1) for s in hits(key, RING, off)]
        print(f"\n### {case[0]}: {''.join(case[1:])}: Voynich {score:.2f}, the shortened language itself {own:.2f}; letters at their ring place or one back: {' '.join(same) or '-'}\n  " + " ".join(f"{s}={key[s]}" for s in SIGNS if s in key))
        table = str.maketrans(key)
        for p in SHOWN:
            read = [joined(w).translate(table) for w in LINES[p]]
            print(f"  {p[0]}.{p[1]:<3} {' '.join(read)}\n         = {' '.join('/'.join(w for w, _ in stands_for[r].most_common(MEANINGS)) or '?' for r in read)}")


if __name__ == "__main__":
    main()
