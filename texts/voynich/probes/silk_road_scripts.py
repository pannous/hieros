#!/usr/bin/env python3
"""Chinese as foreigners really wrote it: attested spellings in Old Uyghur and Tibetan letters against the Voynich text
(user 2026-12-22: Dunhuang and Uyghur are the best leads).
The two tables keep the original letters, so this compares the writing itself, not a reconstructed sound.
  codas       how every old Chinese final (Tang table) was written
  statistics  one medical text, only the characters all spellings know, in each spelling, against Voynich syllables
  keys        letter key from Voynich signs to each spelling, as in key_fit_repeat.py (held-out bits, lower = better)
"sutras": the keys again with the running sutras in Uyghur letters (uyghur_sutras.txt, the scribe's word breaks) as one more
model text, and every model text cut to its length (user's choice 2026-12-29, open point of theories/uyghur.md).
usage: PYTHONPATH=. python3 silk_road_scripts.py [WORKERS] [sutras]"""
import random
import re
import sys
import unicodedata
from pathlib import Path
from collections import Counter, defaultdict
from multiprocessing import Pool

import numpy as np

import key_fit as k
from chinese_varieties import CORE, FOLDER, HAN, european_ear, readings
from dialect_statistics import CUTS, MEASURES, MEDICAL, fingerprint, voynich_words
from entropy_languages import han

UYGHUR, TIBETAN, RUNNING = "Uyghur letters", "Tibetan letters", "Uyghur sutras, running"
SUTRAS = Path(__file__).with_name("uyghur_sutras.txt")  # typed off the Kyoto edition
FILES = {UYGHUR: "突厥-回鶻文唐宋西北方音.tsv", TIBETAN: "藏文唐宋西北方音.tsv"}
LETTERS = {UYGHUR: r"[\U00010F70-\U00010FAF]+", TIBETAN: r"[\u0F40-\u0FBC]+"}
NO_DOTS = "Uyghur, dots left out"
OLD_FINALS = "ptkmnŋ"
SEEDS, RESTARTS = range(1, 7), 12
MODEL_CHARACTERS = 60_000


def attested(script):
    """character → its attested spellings, each a string of original letters"""
    found = defaultdict(set)
    for line in (FOLDER / FILES[script]).read_text().splitlines():
        cells = line.split("\t")
        if len(cells) > 3 and line[0] not in "/@":
            for character, note in re.findall(rf"([{HAN}])\{{([^}}]*)\}}", cells[3]):
                if letters := re.match(LETTERS[script], note):
                    found[character].add(letters[0])
    return {c: sorted(s) for c, s in found.items()}


def without_dots(spelling):
    return "".join(c for c in spelling if not unicodedata.combining(c))


def spellings():
    """name → character → list of spellings"""
    uyghur = attested(UYGHUR)
    sounds = {name: {c: [european_ear(s)] for c, s in readings(table).items() if european_ear(s)} for name, table in CORE.items()}
    return {UYGHUR: uyghur, NO_DOTS: {c: sorted({without_dots(s) for s in v}) for c, v in uyghur.items()},
            TIBETAN: attested(TIBETAN)} | sounds


def codas(script):
    tang, table = readings(CORE["Tang"]), attested(script)
    for final in OLD_FINALS:
        forms = [s for c, v in table.items() if tang.get(c, "").endswith(final) for s in v]
        last = Counter(re.findall(r".[\U00010F82-\U00010F85]*$", s)[0] for s in forms)
        names = [f"{sign} {unicodedata.name(sign[0]).split('LETTER ')[-1].lower()} {n / len(forms):.0%}" for sign, n in last.most_common(5)]
        print(f"  old -{final} {len(forms):4} forms: {', '.join(names)}")


def sutra_tokens():
    """spelling, characters, spelling, characters … of the typed sutras"""
    return [t for line in SUTRAS.read_text().splitlines() if not line.startswith("#") for t in line.split()]


def written(text, table, rng):
    return [list(rng.choice(table[c])) for c in text]


def stream(syllables):
    return [u for s in syllables for u in (*s, k.BOUNDARY)]


def fit(task):
    name, model_text, units, seed, voynich = task
    rng = random.Random(f"{seed} {name}")
    model = k.Model(model_text, units)
    odd, even = voynich
    return name, [k.solve(model, *pair, rng, RESTARTS)[0] for pair in ((odd, even), (even, odd))]


def main():
    workers = next((int(a) for a in sys.argv[1:] if a.isdigit()), 6)
    tables = spellings()
    for script in FILES:
        table = attested(script)
        used = {c for v in table.values() for s in v for c in s}
        print(f"{script}: {len(table)} characters, {sum(map(len, table.values()))} spellings, "
              f"{sum(not unicodedata.combining(c) for c in used)} letters + {sum(bool(unicodedata.combining(c)) for c in used)} marks")
        codas(script)
    full = han(MEDICAL)
    text = [c for c in full if all(c in table for table in tables.values())][:MODEL_CHARACTERS]
    print(f"\n{len(text)} syllables of the medical text known to all ({len(text) / len(full):.0%}, {len(set(text))} characters)")
    print(" " * 34 + " ".join(m[:8].rjust(8) for m in MEASURES))
    line = lambda label, words: print(f"{label[:33]:34}" + " ".join(f"{x:8.3f}" for x in fingerprint(words, random.Random(1))))
    for cut, split in CUTS.items():
        for language in "AB":
            line(f"Voynich {language}: {cut}", [s for w in voynich_words(language) for s in split(w)])
    streams = {}
    for name, table in tables.items():
        syllables = written(text, table, random.Random(1))
        line(name, syllables)
        streams[name] = stream(syllables)
    for language in ("Latin", "Arabic"):
        streams[language] = k.alphabetic_stream(language, "letters")[:len(streams[UYGHUR])]
    if "sutras" in sys.argv:
        streams[RUNNING] = stream(sutra_tokens()[::2])
        streams = {name: s[:len(streams[RUNNING])] for name, s in streams.items()}
        print(f"\nevery model text cut to the {len(streams[RUNNING])} units of the running sutras")
    units = min(len(set(k.pooled(s)[0])) for s in streams.values())
    voynich = k.voynich_halves("letters")
    found = defaultdict(list)
    with Pool(workers) as pool:
        for name, bits in pool.imap_unordered(fit, [(n, s, units, seed, voynich) for n, s in streams.items() for seed in SEEDS]):
            found[name].append(bits)
    print(f"\nletter keys, {units} units each, {len(SEEDS)} seeds: median bits per unit odd→even, even→odd (lowest … highest)")
    for name, bits in sorted(found.items(), key=lambda item: np.median(item[1])):
        bits = np.array(bits)
        print(f"{name:26} {np.median(bits[:, 0]):.3f} {np.median(bits[:, 1]):.3f}  ({bits.min():.3f} … {bits.max():.3f})")


if __name__ == "__main__":
    main()
