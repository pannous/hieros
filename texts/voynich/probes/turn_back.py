#!/usr/bin/env python3
"""Does turning a shift back leave fewer different words? (night shift 2026-12-26, after fact number two)
If something moves the signs of a word along the f57v ring, one word is written in many ways. Turned back by the right step, those ways fall
together: fewer different words, fewer bits a word. No language and no key of sounds is needed.
What says how far: the ending of the word before, the opening of the word after (written backwards), the word's own front mark or own ending
(then these are no part of the word), its place in the line. What is moved: the first ring sign, the middle ones, the last one, or all of them;
signs outside the ring (a e i h) stay. Each cause gets the step that leaves the fewest bits a word (0 = no shift). Beside it: the ring with its
signs dealt to other places, and Latin and Bavarian syllables really written with such a shift, plain and with filler.
Second set ("joint"): two signs together, or the sum of ring places of the word before / of the line so far, say how far. Each sign alone then
shows nothing, so the first set cannot see it.
usage: PYTHONPATH=. python3 turn_back.py > turn_back.out; PYTHONPATH=. python3 turn_back.py joint > turn_back_joint.out
Third set ("used"): the scribe steps over the ring signs that the text never writes (v x @169 @170 @171), so the ring closes up to 13 places;
once with a e i standing still, once in the place of o c n. PYTHONPATH=. python3 turn_back.py used > turn_back_used.out"""
import random
import re
import sys
from collections import Counter
from multiprocessing import Pool

import numpy as np

from free_spellings import eva, in_lines, one_sign, syllables
from letter_per_word import LANGUAGE
from own_or_next import FULL
from spell_key_checks import RING
from spell_key_without_x import LINES

SEED, DEALT_RINGS, ROUNDS, COMMON_CAUSES = 1, 25, 4, 9
VOYNICH_RING = RING | {"C": RING["c"], "S": RING["s"], "n": 14}
RING_SIZE = 17
HOMES = {"a": "o", "e": "c", "i": "n", "T": "t", "K": "k", "P": "p", "F": "f"}
LATIN_RING = {x: i for i, x in enumerate(FULL)}
FRONT_MARK, OWN_ENDING = re.compile("^(qo|o|y)(?=.)"), re.compile("(?<=.)(e*d?y|a?i*[nrlm]|o[lr]|[ylrnmso])$")
TEST_KEY = re.compile("(?<=.)[1-4]$")  # own ending of the Latin and Bavarian test words
KEY_STEPS = {"1": 1, "2": 2, "3": 5, "4": 9, "": 0}
FILLER_FRONT, FILLER_BACK, FILLER_STEPS = ["", "", "1"], ["", "", "4", "5"], {"4": 5, "5": 11}
CAUSES = {"ending of the word before": lambda line, i: (line[i - 1][-1] if i else "", line[i]),
          "opening of the word after": lambda line, i: (line[i + 1][0] if i + 1 < len(line) else "", line[i]),
          "own front mark": lambda line, i: ((m := FRONT_MARK.match(line[i])) and m[0] or "", FRONT_MARK.sub("", line[i])),
          "own ending": lambda line, i: ((m := OWN_ENDING.search(line[i])) and m[0] or "", OWN_ENDING.sub("", line[i])),
          "own key": lambda line, i: ((m := TEST_KEY.search(line[i])) and m[0] or "", TEST_KEY.sub("", line[i])),
          "place in the line": lambda line, i: (str(i) if i else "", line[i])}
def ring_sum(words, ring, size):
    return str(sum(ring.get(s, 0) for w in words for s in w) % size)


JOINT_COMMON_CAUSES, JOINT_DEALT_RINGS = 40, 8
JOINT_CAUSES = {"last two signs before": lambda line, i, ring, size: (line[i - 1][-2:] if i else "", line[i]),
                "ending before + opening after": lambda line, i, ring, size: (line[i - 1][-1] + line[i + 1][0] if 0 < i < len(line) - 1 else "", line[i]),
                "ending before + own front": lambda line, i, ring, size: (line[i - 1][-1] + "+" + CAUSES["own front mark"](line, i)[0] if i else "", FRONT_MARK.sub("", line[i])),
                "ending before + own ending": lambda line, i, ring, size: (line[i - 1][-1] + "+" + CAUSES["own ending"](line, i)[0] if i else "", OWN_ENDING.sub("", line[i])),
                "sum of the word before": lambda line, i, ring, size: (ring_sum(line[i - 1:i], ring, size) if i else "", line[i]),
                "sum of the line so far": lambda line, i, ring, size: (ring_sum(line[:i], ring, size) if i else "", line[i])}
JOINT_CONTROLS = ("last two signs before", "sum of the word before", "sum of the line so far")
MOVED = {"first": lambda n: {0}, "middle": lambda n: set(range(1, n - 1)), "last": lambda n: {n - 1}, "all": lambda n: set(range(n))}


class Shifted:
    """every word with its cause; words after every possible step as numbers"""
    def __init__(self, lines, cause, moved, ring, size):
        joint = cause in JOINT_CAUSES
        tokens = [JOINT_CAUSES[cause](line, i, ring, size) if joint else CAUSES[cause](line, i) for line in lines for i in range(len(line))]
        self.causes = [c for c, _ in Counter(c for c, _ in tokens if c).most_common(JOINT_COMMON_CAUSES if joint else COMMON_CAUSES)]
        kinds = {w: i for i, w in enumerate(dict.fromkeys(w for _, w in tokens))}
        self.cause = np.array([self.causes.index(c) + 1 if c in self.causes else 0 for c, _ in tokens])
        self.word, self.kinds, self.moved, self.size = np.array([kinds[w] for _, w in tokens]), list(kinds), MOVED[moved], size
        self.on(ring)

    def on(self, ring):
        """signs sharing a place stay apart through their layer"""
        layer = {s: sum(ring[x] == ring[s] and x < s for x in ring) for s in ring}
        number, self.forms = {}, np.zeros((self.size, len(self.kinds)), np.int64)
        for k, word in enumerate(self.kinds):
            spots = [i for i, s in enumerate(word) if s in ring]
            chosen = {spots[i] for i in self.moved(len(spots)) if 0 <= i < len(spots)} if spots else set()
            for step in range(self.size if chosen else 1):
                form = tuple(((ring[s] - (step if i in chosen else 0)) % self.size, layer[s]) if s in ring else s for i, s in enumerate(word))
                self.forms[step, k] = number.setdefault(form, len(number))
            if not chosen:
                self.forms[:, k] = self.forms[0, k]
        return self

    def left(self, steps):
        """bits a word and number of different words after turning back"""
        n = np.bincount(self.forms[np.asarray(steps)[self.cause], self.word])
        n = n[n > 0]
        return np.log2(n.sum()) - (n * np.log2(n)).sum() / n.sum(), len(n)

    def best(self):
        steps = [0] * (len(self.causes) + 1)
        for _ in range(ROUNDS):
            before = list(steps)
            for c in range(1, len(steps)):
                steps[c] = min(range(self.size), key=lambda s: (self.left(steps[:c] + [s] + steps[c + 1:])[0], s))
            if steps == before:
                break
        return steps


def closed_up(ring):
    """the ring without its empty places"""
    places = sorted(set(ring.values()))
    return {s: places.index(p) + 1 for s, p in ring.items()}


USED_RING = closed_up(VOYNICH_RING)
USED_RINGS = {"13 used signs": USED_RING, "13, all signs move": USED_RING | {s: USED_RING[home] for s, home in HOMES.items()}}


def dealt_ring(ring, rng):
    places = list(ring.values())
    rng.shuffle(places)
    return dict(zip(ring, places))


def on_by(word, step, moved):
    """a Latin word with its chosen letters moved on"""
    chosen = MOVED[moved](len(word))
    return "".join(FULL[(FULL.index(x) + step) % len(FULL)] if i in chosen else x for i, x in enumerate(word))


def written(lines, cause, moved, rng, filler):
    out = []
    for line in lines:
        row = []
        for i, w in enumerate(line):
            key = rng.choice(list(KEY_STEPS))
            step = {"ending of the word before": (LATIN_RING | FILLER_STEPS).get(row[-1][-1], 0) if row else 0, "place in the line": i}.get(cause, KEY_STEPS[key])
            if cause in JOINT_CONTROLS and row:
                said = JOINT_CAUSES[cause](row + [w], i, LATIN_RING, len(FULL))[0]
                step = int(said) if said.isdigit() else sum((LATIN_RING | FILLER_STEPS).get(x, 0) for x in said) % len(FULL)
            elif cause in JOINT_CONTROLS:
                step = 0
            new = on_by(w, step, moved)
            row.append(new + key if cause == "own ending" else (rng.choice(FILLER_FRONT) if filler else "") + new + (rng.choice(FILLER_BACK) if filler else ""))
        out.append(row)
    return out


def measure(job):
    name, lines, cause, moved, ring, size = job
    text, rng = Shifted(lines, cause, moved, ring, size), random.Random(SEED)
    steps = text.best()
    before, after = text.left([0] * len(steps)), text.left(steps)
    dealt = []
    for _ in range(JOINT_DEALT_RINGS if cause in JOINT_CAUSES else DEALT_RINGS):
        text.on(dealt_ring(ring, rng))
        dealt.append(before[0] - text.left(text.best())[0])
    return name, cause, moved, before, after, dict(zip(text.causes, steps[1:])), dealt


def main():
    rng, jobs, joint, used = random.Random(SEED), [], sys.argv[1:] == ["joint"], sys.argv[1:] == ["used"]
    voynich_causes = list(JOINT_CAUSES) if joint else [cause for cause in CAUSES if cause != "own key"]
    controls = [(cause, None) for cause in JOINT_CONTROLS] if joint else [("ending of the word before", None), ("own ending", "own key"), ("place in the line", None)]
    for hand in "AB":
        lines = [[one_sign(w) for w in line] for place, line in LINES.items() if LANGUAGE[place[0]] == hand and len(line) > 1]
        rings = [(f" {name}", ring, max(ring.values())) for name, ring in USED_RINGS.items()] if used else [("", VOYNICH_RING, RING_SIZE)]
        jobs += [(f"Voynich {hand}{name}", lines, cause, moved, ring, places) for name, ring, places in rings
                 for cause in (voynich_causes + list(JOINT_CAUSES) if used else voynich_causes) for moved in MOVED]
    size = sum(map(len, lines))
    for language in () if used else ("Latin", "Bavarian"):
        units = in_lines(syllables(language)[:size], lines)
        for cause, read_as in controls:
            for moved in MOVED:
                for filler in (False, True) if not read_as else (False,):
                    jobs.append((f"{language}{' with filler' if filler else ''}", written(units, cause, moved, rng, filler), read_as or cause, moved, LATIN_RING, len(FULL)))
    with Pool() as pool:
        results = pool.map(measure, jobs, chunksize=1)
    print("bits a word saved by turning back; dealt = the best of the rings with dealt places")
    for name, cause, moved, before, after, steps, dealt in results:
        shown = eva if name.startswith("Voynich") else str
        print(f"{name:20} {cause:30} {moved:6} {before[1]:5} → {after[1]:5} different, saved {before[0] - after[0]:.3f}, dealt {max(dealt):.3f}   " + " ".join(f"{shown(c)}:{s}" for c, s in steps.items()))


if __name__ == "__main__":
    main()
