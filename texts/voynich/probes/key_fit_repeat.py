#!/usr/bin/env python3
"""Is a language's lead in key_fit.py real or luck of the search? Voynich only, letter keys, many seeds (2026-12-22).
Each seed misspells the model text anew and starts the search anew. Controls: the signs of every word in random order
(only which signs meet in a word is left), and the fit learnt on the even pages and judged on the odd ones.
usage: PYTHONPATH=. python3 key_fit_repeat.py [WORKERS]
       PYTHONPATH=. python3 key_fit_repeat.py [WORKERS] sweep   every dialect table instead, SWEEP_RATE, both halves
       PYTHONPATH=. python3 key_fit_repeat.py [WORKERS] control the best tables and every CONTROL_STEP-th other one against
           disguised Latin, Arabic and Cantonese: do the same tables win there too?"""
import random
import sys
from collections import defaultdict
from multiprocessing import Pool

import numpy as np

import key_fit as k
from chinese_varieties import CORE, HISTORICAL, readings, tables
from dialect_statistics import MEDICAL, MIN_COVERAGE, MIN_FIRST, MIN_LAST, MIN_SYLLABLES
from entropy_languages import han

SEEDS = range(1, 7)
RATES = [0, 0.05, 0.15]
RESTARTS = 12
SWEEP_RATE, SWEEP_UNITS, SWEEP_RESTARTS = 0.05, 22, 8
SHOWN = 40
CONTROL_STEP, CONTROL_UNITS = 12, 60_000
k.VARIETIES |= {name: HISTORICAL[name] for name in ("Late Tang", "Dunhuang, Tibetan letters", "Old Mandarin 1324")}
k.CORE |= HISTORICAL  # read by the dialect loader


def scrambled(stream, rng):
    out, word = [], []
    for unit in stream:
        if unit == k.BOUNDARY:
            rng.shuffle(word)
            out += [*word, unit]
            word = []
        else:
            word.append(unit)
    return out


def fits(task):
    name, model_text, equal, rate, seed, voynich = task
    rng = random.Random(f"{seed} {name} {rate}")
    model = k.Model(k.sloppy_stream(model_text, rate, rng) if rate else model_text, equal)
    odd, even = voynich
    mixed = [scrambled(half, random.Random(seed)) for half in voynich]
    texts = {"odd→even": (odd, even), "even→odd": (even, odd), "scrambled": mixed}
    return name, rate, {label: k.solve(model, *pair, rng, RESTARTS)[0] for label, pair in texts.items()}


def sweep_fit(task):
    """median-free quick look: one fit in each direction; None for a table that is too small or misread"""
    name, stream, voynich = task
    if stream is None:
        known = readings(name)
        text = han(MEDICAL)[:12_000]
        kinds = {known[c] for c in text if c in known}
        if (sum(c in known for c in text) < MIN_COVERAGE * len(text) or len(kinds) < MIN_SYLLABLES
                or len({s[0] for s in kinds}) < MIN_FIRST or len({s[-1] for s in kinds}) < MIN_LAST):
            return name, None, 0
        k.CORE[name] = name
        stream = k.chinese_stream([MEDICAL], name, "letters")[:k.MODEL_UNITS]
    rng = random.Random(name)
    model = k.Model(k.sloppy_stream(stream, SWEEP_RATE, rng), SWEEP_UNITS)
    odd, even = voynich
    return name, np.mean([k.solve(model, *pair, rng, SWEEP_RESTARTS)[0] for pair in ((odd, even), (even, odd))]), len(set(stream))


def sweep(workers):
    voynich = k.voynich_halves("letters")
    k.VARIETIES.clear()
    k.VARIETIES.update({"Tang, other reconstruction (Unihan)": "kTang"})
    tasks = [(name, text, voynich) for name, (text, _) in k.language_streams("letters", "technical").items()]
    tasks += [(table, None, voynich) for table in [*tables(), *(t for t in CORE.values() if t.startswith("db:"))]]
    with Pool(workers) as pool:
        ranked = sorted((r for r in pool.imap_unordered(sweep_fit, tasks, chunksize=6) if r[1]), key=lambda r: r[1])
    bits = np.array([b for _, b, _ in ranked])
    print(f"{len(ranked)} models; bits per unit: lowest {bits[0]:.3f}, 1 % {np.quantile(bits, .01):.3f}, "
          f"median {np.median(bits):.3f}, highest {bits[-1]:.3f}")
    named = {v: n for n, v in k.CORE.items()}
    others = {name for name, text, _ in tasks if text is not None}
    for rank, (name, b, letters) in enumerate(ranked, 1):
        if rank <= SHOWN or name in named or name in others:
            print(f"{rank:5} {b:.3f} {letters:3} letters  {name.removesuffix('.tsv')}  {named.get(name, '')}")


def control_fits(task):
    table, texts = task
    return table, [sweep_fit((table, None, halves))[1] for halves in texts.values()]


def control(workers):
    streams = k.language_streams("letters", "technical")
    texts = {"Voynich": k.voynich_halves("letters")}
    for name in ("Latin", "Arabic", "Cantonese"):
        hidden = k.disguised(k.sloppy_stream(streams[name][1], SWEEP_RATE, random.Random(1)), random.Random(1))[:2 * CONTROL_UNITS]
        texts[name] = (hidden[:len(hidden) // 2], hidden[len(hidden) // 2:])
    ranked = [line.split(" letters  ")[1].split("  ")[0].strip() for line in open("key_fit_sweep.out") if " letters  " in line]
    top = [f"{name}.tsv" for name in ranked[:SHOWN]]
    rest = [name for name in tables()[::CONTROL_STEP] if name not in top]
    with Pool(workers) as pool:
        found = {name: bits for name, bits in pool.imap_unordered(control_fits, [(n, texts) for n in top + rest]) if None not in bits}
    bits = np.array(list(found.values()))
    print(f"{len(found)} tables; correlation of their bits on Voynich with those on " +
          ", ".join(f"{name} {np.corrcoef(bits[:, 0], bits[:, i])[0, 1]:.2f}" for i, name in enumerate(texts) if i))
    in_top = np.array([name in top for name in found])
    for i, name in enumerate(texts):
        print(f"{name:10} mean bits: the {in_top.sum()} best on Voynich {bits[in_top, i].mean():.3f}, "
              f"others {bits[~in_top, i].mean():.3f} (spread {bits[~in_top, i].std():.3f})")


def main():
    workers = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    if "sweep" in sys.argv:
        return sweep(workers)
    if "control" in sys.argv:
        return control(workers)
    streams = {name: text for name, (text, _) in k.language_streams("letters", "technical").items()}
    equal = min(len(set(k.pooled(text)[0])) for text in streams.values())
    voynich = k.voynich_halves("letters")
    tasks = [(name, text, equal, rate, seed, voynich) for name, text in streams.items() for rate in RATES for seed in SEEDS]
    found = defaultdict(list)
    with Pool(workers) as pool:
        for name, rate, bits in pool.imap_unordered(fits, tasks):
            for label, value in bits.items():
                found[(name, rate, label)].append(value)
    labels = ["odd→even", "even→odd", "scrambled"]
    print(f"{equal} units; median (lowest … highest) bits per unit over {len(SEEDS)} seeds\n{'':28}" +
          "".join(f"{label} {rate:.0%}".rjust(22) for label in labels for rate in RATES))
    for name in sorted(streams, key=lambda n: np.mean([np.median(found[(n, r, l)]) for r in RATES for l in labels[:2]])):
        cells = [found[(name, rate, label)] for label in labels for rate in RATES]
        print(f"{name[:27]:28}" + "".join(f"{np.median(c):.3f} ({min(c):.2f}…{max(c):.2f})".rjust(22) for c in cells))


if __name__ == "__main__":
    main()
