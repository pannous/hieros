#!/usr/bin/env python3
"""Are there fragments of real speech between the filler? (user 2026-12-26)
Real speech is harder to guess than the Voynich text. So every line gets its bits per sign, guessed from all other pages of the same hand
(three signs before, falling back to fewer). Lines that stand far out are printed for reading by eye.
Beside it: the same words dealt inside their page (is the spread of the lines more than chance?), and planted lines of Bavarian and Latin,
each letter written with the Voynich sign of the same rank: at which rank would real speech be found?
usage: PYTHONPATH=. python3 odd_lines.py > odd_lines.out"""
import random
from collections import Counter, defaultdict

import numpy as np

from free_spellings import eva, one_sign
from letter_per_word import LANGUAGE
from own_or_next import LANGUAGES
from spell_key_without_x import LINES

SEED, DEPTH, BACKOFF, LEAST_SIGNS, SHOWN, PLANTED, PLANTED_WORDS = 1, 3, 4.0, 15, 25, 20, 7


def written(line):
    return " " + " ".join(line) + " "


def counted(text):
    return Counter((text[max(0, i - d):i], text[i]) for i in range(1, len(text)) for d in range(DEPTH + 1) if i >= d)


class Guesser:
    """counts of a whole hand; a page is taken out while its own lines are guessed"""
    def __init__(self, texts):
        self.page = defaultdict(Counter)
        for page, line in texts:
            self.page[page] += counted(written(line))
        self.all = sum(self.page.values(), Counter())
        self.before = {p: self.totals(c) for p, c in self.page.items()}
        self.before_all, self.signs = self.totals(self.all), len({s for _, s in self.all})

    @staticmethod
    def totals(counts):
        out = Counter()
        for (context, _), n in counts.items():
            out[context] += n
        return out

    def bits(self, page, line):
        text, own, own_before, total = written(line), self.page.get(page, {}), self.before.get(page, {}), 0
        for i in range(1, len(text)):
            chance = 1 / self.signs
            for d in range(min(DEPTH, i) + 1):
                context = text[i - d:i]
                n, seen = self.all[context, text[i]] - own.get((context, text[i]), 0), self.before_all[context] - own_before.get(context, 0)
                chance = (n + BACKOFF * chance) / (seen + BACKOFF)
            total -= np.log2(chance)
        return total / (len(text) - 1)


def dealt(texts, rng):
    words = defaultdict(list)
    for page, line in texts:
        words[page] += line
    for w in words.values():
        rng.shuffle(w)
    return [(page, [words[page].pop() for _ in line]) for page, line in texts]


def planted(language, texts, rng):
    """lines of a real text, letters exchanged for Voynich signs of the same rank"""
    words = [w.upper() for w in LANGUAGES[language] if w.isalpha()]
    signs = [s for s, _ in Counter(s for _, line in texts for w in line for s in w).most_common()]
    letters = [x for x, _ in Counter("".join(words)).most_common()]
    key = {x: signs[min(i, len(signs) - 1)] for i, x in enumerate(letters)}
    starts = [rng.randrange(len(words) - PLANTED_WORDS) for _ in range(PLANTED)]
    return [["".join(key[x] for x in w) for w in words[s:s + PLANTED_WORDS]] for s in starts]


def main():
    for hand in "AB":
        places = [place for place, line in LINES.items() if LANGUAGE[place[0]] == hand and len("".join(line)) >= LEAST_SIGNS]
        texts, rng = [(p[0], [one_sign(w) for w in LINES[p]]) for p in places], random.Random(SEED)
        guesser = Guesser(texts)
        bits = np.array([guesser.bits(*t) for t in texts])
        mixed = np.array([guesser.bits(*t) for t in dealt(texts, rng)])
        first = {p for p in places if (p[0], p[1] - 1) not in LINES}
        print(f"\n## Currier {hand}: {len(bits)} lines, bits a sign {bits.mean():.2f} ± {bits.std():.2f}, highest {bits.max():.2f}; words dealt inside the page {mixed.mean():.2f} ± {mixed.std():.2f}, highest {mixed.max():.2f}")
        for language in ("Bavarian", "Latin"):
            real = np.array([guesser.bits(None, line) for line in planted(language, texts, rng)])
            print(f"   planted {language}: {real.mean():.2f} ± {real.std():.2f}, lowest {real.min():.2f}; Voynich lines at or above the lowest: {(bits >= real.min()).sum()}, above its mean: {(bits >= real.mean()).sum()}")
        for i in np.argsort(-bits)[:SHOWN]:
            print(f"   {bits[i]:.2f}  {places[i][0]}.{places[i][1]}{' (first)' if places[i] in first else ''}  {' '.join(LINES[places[i]])}")


if __name__ == "__main__":
    main()
