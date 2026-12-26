#!/usr/bin/env python3
"""The notes that make the Voynich text sound best by the rules of melody writing (user 2026-12-26: "the perfect key", for melody.html, for fun).
Mode: Dorian on D, the first church mode, with the soft B flat. y, the usual word ending, is the home note D. n, the other great ending, is open (A, G, E or C).
One word is one chord, because signs have fixed places in the word, which notes of a tune do not have. Rules scored over the whole text: small steps, no tritone or seventh, a step into the home note, no rubbing notes inside a word, plain chords,
words that span a third to an octave, a mix of notes as in chant of the first mode. e and i hold, h is silent, as in the player.
The text has 17 sounding signs and the player 17 notes, so every sign has a note of its own (user). The five signs found only in the ring take the
notes of the five text signs that are not in the ring. Signs are placed freely, not in the order of the ring. The result says nothing about the manuscript.
usage: PYTHONPATH=. python3 melody_perfect.py > melody_perfect.out"""
import math
import random
from collections import Counter

from melody_harmony import is_chord, is_smooth
from spell_key_without_x import LINES

SEED, STARTS, STEPS = 1, 16, 5000
NAMES = "G3 A3 B3 C4 D4 E4 F4 G4 A4 B♭4 B4 C5 D5 E5 F5 G5 A5".split()
SEMITONES = (0, 2, 4, 5, 7, 9, 10, 12, 14, 15, 16, 17, 19, 21, 22, 24, 26)
HOME = NAMES.index("D4")
SIGNS = "oaldrvxkmfptycqsn"
RING_ONLY = {"1": "p", "2": "s", "3": "a", "4": "n", "5": "q"}  # •s is s and @172 is q by shape, the others fill the gaps
FREE = [s for s in SIGNS if s != "y"]
ALLOWED = {"n": ("C4", "E4", "G4", "A4"), "q": ("D4", "F4", "G4", "A4")}
MOVE = {0: -.3, 1: .8, 2: 1, 3: .9, 4: .8, 5: .5, 7: .5, 8: -.3, 9: -.5, 12: 0}
BAD_MOVE = -2
DORIAN = {2: .25, 9: .2, 5: .17, 7: .13, 0: .12, 4: .09, 11: .02, 10: .02}  # pitch class: share, home and fifth first
WEIGHT = {"moves": .3, "over the space": .2, "close": .3, "smooth": 4, "chord": 3, "span": .5, "mix": -.8, "open": .3}  # a word is one chord, so harmony comes first (user)

sung = [["".join(s for s in w if s in SIGNS) for w in line] for line in LINES.values()]
words = Counter(w for line in sung for w in line if w)
inside = Counter(p for w, n in words.items() for p in zip(w, w[1:], strict=False) for _ in range(n))
across = Counter((a[-1], b[0]) for line in sung for a, b in zip(line, line[1:], strict=False) if a and b)
sets = Counter()
for w, n in words.items():
    if len(set(w)) > 1:
        sets[frozenset(w)] += n
signs = Counter(s for w, n in words.items() for s in w for _ in range(n))
COMMON_SETS = Counter(dict(sets.most_common(300)))


def average(counts, value):
    return sum(n * value(x) for x, n in counts.items()) / counts.total()


def parts(key):
    pitch = {s: SEMITONES[p] for s, p in key.items()}

    def move(pair):
        return MOVE.get(abs(pitch[pair[0]] - pitch[pair[1]]), BAD_MOVE)
    chords = {s: {(pitch[x] + 7) % 12 for x in s} for s in COMMON_SETS}
    heard = Counter()
    for s, n in signs.items():
        heard[(pitch[s] + 7) % 12] += n / signs.total()
    return {"moves": average(inside, move), "over the space": average(across, move),
            "close": average(Counter({p: n for p, n in inside.items() if p[1] == "y"}), lambda p: abs(pitch[p[0]] - pitch["y"]) in (1, 2)),
            "smooth": average(COMMON_SETS, lambda s: is_smooth(chords[s])), "chord": average(COMMON_SETS, lambda s: is_chord(chords[s])),
            "span": average(COMMON_SETS, lambda s: 3 <= max(pitch[x] for x in s) - min(pitch[x] for x in s) <= 12),
            "mix": sum(abs(heard[c] - DORIAN.get(c, 0)) for c in range(12)),
            "open": sum(NAMES[key[s]] in notes for s, notes in ALLOWED.items())}


def score(key):
    return sum(WEIGHT[name] * value for name, value in parts(key).items())


def search(rng):
    places = [p for p in range(len(NAMES)) if p != HOME]
    key = {"y": HOME} | dict(zip(FREE, rng.sample(places, len(FREE)), strict=True))
    now = best = score(key)
    kept = dict(key)
    for step in range(STEPS):
        heat = .15 * (1 - step / STEPS) ** 2 + 1e-6
        a, b = rng.sample(FREE, 2)
        new = key | {a: key[b], b: key[a]}
        value = score(new)
        if value > now or rng.random() < math.exp((value - now) / heat):
            key, now = new, value
            if now > best:
                best, kept = now, dict(key)
    return best, kept


def main():
    rng = random.Random(SEED)
    found = sorted((search(rng) for _ in range(STARTS)), key=lambda x: -x[0])
    for value, key in found[:2]:
        print(f"\n## score {value:.2f}  " + "  ".join(f"{n} {v:.2f}" for n, v in parts(key).items()))
        print("  " + " ".join(f"{s}={NAMES[key[s]]}" for s in SIGNS))
        for w in "qokeedy qokedy chedy shedy daiin aiin okaiin chol chor ol or ar al daldy ychey okedy otedy cheol dy qokain dam lchedy".split():
            print(f"  {w:8}" + " ".join(NAMES[key[s]] for s in w if s in key))
    best = found[0][1] | {ring: found[0][1][text] for ring, text in RING_ONLY.items()}
    print("\nplayer key: {" + ",".join(f"{s}:{p}" for s, p in best.items()) + "}")


if __name__ == "__main__":
    main()
