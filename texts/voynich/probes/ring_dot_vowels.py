#!/usr/bin/env python3
"""Partner's questions (notes/theories/ping_pong.md): e-strokes counted as vowels (dot cipher). Consonant from the ring (line before), vowel from the number of
e-strokes in one of several orders, a/o as further vowels, ending dropped or read. Words are matched FUZZY against the Latin
vocabulary of Latin or of Megenberg's Buch der Natur (Bavarian, 14th c.) (edit distance <= 1 for 4+ letters, exact below).
North Italian syllabic shorthand reads a bare consonant with e: option "bare = E".
Side note: the same with the ring consonants stirred among the openings (baseline)."""
import itertools
import random
import re
import sys
from collections import Counter, defaultdict

from pathlib import Path

from ring_syllables import LATIN_WORDS
from voynich_corpus import tokens

OPEN = {"k": "F", "t": "M", "p": "P", "f": "PH", "ch": "S", "sh": "SC", "cth": "ST", "ckh": "SC", "cph": "SP", "cfh": "SPH",
        "d": "B", "s": "N", "l": "L", "r": "R", "": ""}
ORDERS = {"Boniface I A E": "IAE", "alphabetic A E I": "AEI", "E I A": "EIA", "A I E": "AIE"}
OA = {"o and a as O, U": ("O", "U"), "o and a as O, A": ("O", "A"), "o and a as U, A": ("U", "A")}
ENDINGS = {"ending dropped": {}, "Latin endings": {"y": "US", "dy": "T", "aiin": "UM", "ain": "AM", "l": "L", "r": "R", "n": "N",
           "iin": "M", "in": "N", "s": "S", "m": "M", "d": "D", "o": "O", "ey": "ES", "eey": "IS"}}
SYLLABLE = re.compile(r"(?:qo|o|y)?(c[ktpf]h|[ktpf](?:[cs]h)?|[cs]h|[dslr])?(e{1,3})?([ao])?(i*n|i*r|dy|y|l|r|m|s|d)?$")
GERMAN_ENDINGS = {"y": "E", "dy": "T", "aiin": "EN", "ain": "AN", "l": "L", "r": "R", "n": "N", "iin": "N", "in": "N", "s": "S",
                  "m": "M", "d": "D", "o": "O", "ey": "ER", "eey": "IR"}
GERMAN = Path(__file__).parent / "data/german/megenberg.txt"
GERMAN_LINES = (2500, -3000)  # editor's introduction and notes cut off
UMLAUT = str.maketrans({"Ä": "AE", "Ö": "OE", "Ü": "UE", "ä": "AE", "ö": "OE", "ü": "UE", "ß": "SS", "ſ": "S"})
BARE = {"bare consonant silent": "", "bare = E": "E"}
STIRRED, SEED = 5, 1
SAMPLES, SHOWN = ["f1r", "f78r", "f103r"], 16


def read(word, vowels, oa, endings, bare="", openings=OPEN):
    m = SYLLABLE.match(word)
    if not m:
        return None
    opening, strokes, extra, ending = m.groups()
    consonant = opening
    opening = openings.get(opening or "", "")
    if len(opening) > 1 and opening[1] in "HSC" and opening not in ("SC", "ST", "SP"):
        opening = opening[0]
    vowel = (vowels[len(strokes) - 1] if strokes else "") + ({"o": oa[0], "a": oa[1]}[extra] if extra else "")
    if consonant and not vowel:
        vowel = bare
    return opening + vowel + endings.get(ending or "", "")


def near(word, vocab, by_length):
    if word in vocab:
        return True
    if len(word) < 4:
        return False
    for other in by_length[len(word)] | by_length[len(word) - 1] | by_length[len(word) + 1]:
        if distance1(word, other):
            return True
    return False


def distance1(a, b):
    if len(a) == len(b):
        return sum(x != y for x, y in zip(a, b)) <= 1
    if len(a) > len(b):
        a, b = b, a
    return any(a == b[:i] + b[i + 1:] for i in range(len(b)))


def german_words():
    lines = GERMAN.read_text(errors="replace").splitlines()[slice(*GERMAN_LINES)]
    return re.findall(r"[A-Z]+", " ".join(lines).translate(UMLAUT).upper())


def vocabulary(words):
    vocab = {w for w, n in Counter(words).items() if n >= 2}
    by_length = defaultdict(set)
    for w in vocab:
        by_length[len(w)].add(w)
    return vocab, by_length


def share(common, total, target, settings, openings=OPEN):
    hits = Counter()
    for w, n in common:
        r = read(w, *settings, openings)
        if r and near(r, *target):
            hits[w, r] = n
    return sum(hits.values()) / total, hits


def main():
    rng = random.Random(SEED)
    targets = {"Latin": (vocabulary(LATIN_WORDS), ENDINGS), "Bavarian": (vocabulary(german_words()), {
        "ending dropped": {}, "German endings": GERMAN_ENDINGS})}
    lines = defaultdict(list)
    for t in tokens():
        if t.locus == "P":
            lines[t.folio].append(t.word)
    words = [w for page in lines.values() for w in page]
    common = Counter(words).most_common(400)
    total = sum(n for _, n in common)
    for language, (target, endings_options) in targets.items():
        results = []
        for (on, order), (an, oa), (en, endings), (bn, bare) in itertools.product(ORDERS.items(), OA.items(),
                                                                                  endings_options.items(), BARE.items()):
            settings = (order, oa, endings, bare)
            value, hits = share(common, total, target, settings)
            stirred = []
            for _ in range(STIRRED):
                values = list(OPEN.values())[:-1]
                rng.shuffle(values)
                stirred.append(share(common, total, target, settings, dict(zip(list(OPEN)[:-1], values)) | {"": ""})[0])
            results.append((value, sum(stirred) / STIRRED, f"{on}, {an}, {en}, {bn}", settings, hits))
        results.sort(key=lambda r: -(r[0] - r[1]))
        print(f"\n## {language} (sorted by gain over stirred consonants)")
        for value, base, name, _, hits in results[:12]:
            print(f"{value:6.1%} stirred {base:6.1%}  {name:62} " + " ".join(f"{w}={r}" for (w, r), _ in hits.most_common(10)))
        value, base, name, settings, _ = results[0]
        print(f"best: {name}")
        for folio in SAMPLES:
            print(f"  {folio:6} " + " ".join(lines[folio][:SHOWN]))
            print(f"  {'':6} " + " ".join(read(w, *settings) or "?" for w in lines[folio][:SHOWN]))


if __name__ == "__main__":
    sys.exit(main())
