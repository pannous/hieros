#!/usr/bin/env python3
"""Voynich nonsense → magic nonsense: the substitution that makes the text look most like the spells (user 2026-12-26: "find the
cipher that matches best, and then we'll see"). One sign = one letter, no letter twice. Best = lowest bits per letter under the letter
pairs of the spells, word start and word end included. The entropy rules this out as the final answer; it is read by eye only.
Spells: healing words found around f116v (notes/prison_charm_f116v.md); then the same with the names of the Semiphoras added.
usage: PYTHONPATH=. python3 spell_shift.py > spell_shift.out"""
import math
import random
import re
from collections import Counter

from holy_names import MOSES, between, names, page
from recipe_repetition import RECIPES, recipe_book
from ring_syllables import LATIN_WORDS
from voynich_corpus import tokens

RHYMES = """six marix morix vix ahia maria / rex pax nax / pax nax vax / hax pax max deus adimax / nox pax mox / pax nax rex / fres prares res pax vax nax
 / pax vax vax hero boro iuva tartar gegimata / sumax pax / max piax riax / ira bira lira pira / dex pex nova vahx prax zvax zisx pyx ivonxax anix
 / pax pix abyra syth samasic / arac amon / barata daries / galhes galdis / gibel cor / pax max fax""".replace("/", " ").split()
LATIN = "abcdefghiklmnopqrstvxyz"
JOINED = {"ch": "C", "sh": "S", "iin": "N", "in": "M"}  # groups that may be one sign
PSEUDO, STEPS, STARTS, SEED = 3, 25000, 8, 1
SAMPLE_WORDS = "chedy shedy qokeedy qokedy okedy otedy qokaiin daiin aiin chol chor okar otal dal ar ol chey sheey cheody".split()
SAMPLE_LINES = [("f1r", 1), ("f1r", 2), ("f3r", 1), ("f75r", 38), ("f78r", 4), ("f84v", 14), ("f103r", 2), ("f108v", 34)]


def letter_pairs(words):
    pairs = Counter()
    for w, n in words.items():
        for p in zip("^" + w, w + "$"):
            pairs[p] += n
    return pairs


def costs(spells):
    """bits for letter b after letter a, as in the spells; ^ and $ are word start and end"""
    pairs = letter_pairs(Counter(w.replace("u", "v").replace("j", "i").replace("w", "v") for w in spells))
    first, single = Counter(), Counter()
    for (a, b), n in pairs.items():
        first[a] += n
        single[b] += n
    plain = {b: (single[b] + .3) / (single.total() + .3 * 24) for b in LATIN + "$"}
    return {(a, b): -math.log2((pairs[a, b] + PSEUDO * plain[b]) / (first[a] + PSEUDO)) for a in "^" + LATIN for b in plain}


def best_keys(cost, words, signs, rng, fixed=None):
    """(bits, key) of every start, best first: swap letters, keep what helps, and less and less often what does not;
    fixed = signs whose letter is given"""
    pairs, found, fixed = letter_pairs(words), [], fixed or {}
    held = {signs.index(s) for s in fixed}
    for _ in range(STARTS):
        letters = rng.sample(LATIN, len(LATIN))
        for sign, letter in fixed.items():
            i, j = signs.index(sign), letters.index(letter)
            letters[i], letters[j] = letters[j], letters[i]

        def bits():
            key = dict(zip(signs, letters)) | {"^": "^", "$": "$"}
            return sum(n * cost[key[a], key[b]] for (a, b), n in pairs.items()) / pairs.total()
        now = bits()
        for step in range(STEPS):
            i, j = rng.randrange(len(signs)), rng.randrange(len(LATIN))
            if i in held or j in held:
                continue
            letters[i], letters[j] = letters[j], letters[i]
            new = bits()
            if new <= now or rng.random() < math.exp((now - new) / (.03 * (1 - step / STEPS) + 1e-6)):
                now = new
            else:
                letters[i], letters[j] = letters[j], letters[i]
        found.append((now, dict(zip(signs, letters))))
    return sorted(found, key=lambda f: f[0])


def spell_runs(lines, write, spells):
    """places where two or more different spell words of three letters or more stand side by side, as often as when lines are stirred?"""
    wanted = {w.replace("u", "v") for w in spells if len(w) > 2}

    def runs(text):
        found = []
        for place, line in text.items():
            read = [write(w) for w in line]
            found += [(place, a, b, line[i], line[i + 1]) for i, (a, b) in enumerate(zip(read, read[1:])) if a != b and {a, b} <= wanted]
        return found
    rng, real = random.Random(SEED), runs(lines)
    chance = [len(runs({k: rng.sample(v, len(v)) for k, v in lines.items()})) for _ in range(20)]
    print(f"  spell words side by side: {len(real)}, lines stirred {sum(chance) / 20:.0f}: " + ", ".join(f"{p[0]}.{p[1]} {a} {b} ({x} {y})" for p, a, b, x, y in real[:12]))
    richest = sorted(((sum(write(w) in wanted for w in line) / len(line), len(line), place) for place, line in lines.items() if len(line) >= 5), reverse=True)[:8]
    for _, _, place in richest:
        print(f"  richest line {place[0]}.{place[1]}: {' '.join(write(w) for w in lines[place])}   <  {' '.join(lines[place])}")
    print("  spell words in the text: " + ", ".join(f"{w} {n}" for w, n in Counter(r for line in lines.values() for r in map(write, line) if r in wanted).most_common(15)))


def other_texts(cost):
    """how close Latin and German come to the spells with their own best key"""
    german = [w for path in sorted(RECIPES.glob("b*.xml")) for w in recipe_book(path)[1]]
    for name, text in (("Latin", LATIN_WORDS), ("German recipes", german)):
        words = Counter(w for w in (w.lower().replace("u", "v").replace("j", "i").replace("w", "v") for w in text[:35000]) if w and set(w) <= set(LATIN))
        print(f"  {name}, best key: {best_keys(cost, words, LATIN, random.Random(SEED))[0][0]:.2f} bits a letter")


def main():
    lines = {}
    for t in tokens():
        if t.locus == "P" and re.fullmatch("[acdefhiklmnopqrsty]+", t.word):
            lines.setdefault((t.folio, t.line), []).append(t.word)
    holy = [w for w in names(between(page("raziel"), MOSES)) if len(w) > 1]
    for spelling, groups in (("one letter per sign", {}), ("ch, sh, iin and in as one sign each", JOINED)):
        def signs_of(word, groups=groups):
            for group, sign in groups.items():
                word = word.replace(group, sign)
            return word
        words = Counter(signs_of(w) for line in lines.values() for w in line)
        signs = [s for s, _ in Counter(s for w, n in words.items() for s in w * n).most_common(len(LATIN))]
        words = Counter({w: n for w, n in words.items() if set(w) <= set(signs)})
        for target, spells in (("rhyming spells", RHYMES), ("rhyming spells and names of the Semiphoras", RHYMES + holy)):
            found = best_keys(costs(spells), words, signs, random.Random(SEED))
            bits, key = found[0]
            table = str.maketrans(key)
            print(f"\n## {spelling}, {target} ({len(spells)} words): {bits:.2f} bits a letter; starts from {bits:.2f} to {found[-1][0]:.2f}")
            spells_own = letter_pairs(Counter(w.replace("u", "v").replace("j", "i").replace("w", "v") for w in spells))
            cost = costs(spells)
            print(f"  the spells themselves: {sum(n * cost[p] for p, n in spells_own.items()) / spells_own.total():.2f}")
            if not groups:
                other_texts(cost)
            spell_runs(lines, lambda w: signs_of(w).translate(table), spells)
            back = {v: k for k, v in groups.items()}
            print("  key (starts out of 8 that agree): " + "  ".join(f"{back.get(s, s)}={key[s]} ({sum(k[s] == key[s] for _, k in found)})" for s in signs))
            print("  " + "  ".join(f"{w} {signs_of(w).translate(table)}" for w in SAMPLE_WORDS))
            for place in SAMPLE_LINES:
                print(f"  {place[0]}.{place[1]:<3} {' '.join(signs_of(w).translate(table) for w in lines[place])}")


if __name__ == "__main__":
    main()
