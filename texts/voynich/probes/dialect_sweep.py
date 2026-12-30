#!/usr/bin/env python3
"""Sweep over every dialect table (user 2026-12-23: "one more attempt to find a dialect that matches, or create our own theory
of a now lost dialect"). Every table in data/mcpdict that chinese_varieties.readings() loads, read through the generic IPA path
(freq_candidates.plain), is scored two ways:
1 inventory: graded match (best character per Voynich syllable, averaged over tokens, as freq_candidates.variety_gaps) and the
  overlap / rank correlation of syllable shares against readings shuffled over the table's characters
2 sequence (sequence_fit machinery) for the 30 best by graded match plus the northwest, Hui and Dungan tables: a bigram model of
  the old texts written with our key in that dialect scores the Voynich stream (gain vs shuffled readings, z). The same model
  also scores the old texts written as Hakka with 30 % noise: how far a related but different dialect still carries the signal.
Positive control: the Hakka table scoring its own stream. Many tables are tested, so the expected maximum z under the null is shown.
--lean: do the northwest tables really lean above the southern ones? The tables of the sequence test again, trained on each half
of the texts in turn, with more shuffles, and beside the Voynich with its words stirred inside each line (writes dialect_sweep_lean.out).
usage: PYTHONPATH=. python3 dialect_sweep.py [--lean]   (writes dialect_sweep.out; uses all cores)"""
import multiprocessing
import random
import re
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

from bath_homophones import TEXTS
from chinese_varieties import CORE, FOLDER, readings, simplified
from entropy_languages import HAN, body
from freq_candidates import MEDICAL_TEXTS, agreement, character_classes, class_distribution, plain, voynich_classes
from sequence_fit import DEFAULT_GENRE, MIN_CLASS_COUNT, SHUFFLES, Model, bigrams, encoded, noisy, shuffled, text_runs, voynich_streams
from sound_similarity import MIN_SIMILARITY, similarity

GENERIC = "G"  # variety code for the plain IPA path: no southern onset extras
HAKKA = "K"
MIN_CHARACTERS = 1500
MIN_COVERAGE = .70  # share of the old texts' character tokens the table reads
INVENTORY_SHUFFLES = 5
SEQUENCE_TOP = 30
POSITIVE_NOISE = .3
NORTHWEST = re.compile("敦煌|沙洲|酒泉|张掖|張掖|蘭州|兰州|甘肅|甘肃|青海|西宁|西寧|寧夏|宁夏|银川|銀川|新疆|烏魯木齊|乌鲁木齐|回族|回民|东干|東干|伊犁|天水|武威|平凉|臨夏|临夏|河州|循化|撒拉|烏蘇")
NOT_NORTHWEST = ("江永回龙圩", "柳城中回")  # 回 in a place name, not Hui
NULL_SIMULATIONS = 20000
SEED = 7
UNPARSED = 100  # readings() found fewer characters: try the homophone-row layout (reading, then its characters)
NOTE = re.compile(r"\{[^{}]*\}|（[^（）]*）")
IPA_FIELD = re.compile(r"[a-zɐ-ʯβθçŋ]")
TONE = re.compile(r"[0-9¹²³⁴⁵⁶⁷⁸⁹⁰]+")
SHOWN = 40
OUT = Path(__file__).with_suffix(".out")
LEAN_OUT = OUT.with_name("dialect_sweep_lean.out")
LEAN_SHUFFLES = 60
STIRRED = 10
SEQUENCE_TABLE_ROW = re.compile(r"^([^|]+\.tsv) \| [\d.–]+ \| \S+ \| \S+ \| \S+ \| \S+$", re.M)

# shared with the worker processes (fork)
old_counts = Counter(c for name in MEDICAL_TEXTS for run in HAN.findall(body(TEXTS[name])) for c in run)
voynich = voynich_classes()
vocabulary = {s for s, n in voynich.items() if n >= MIN_CLASS_COUNT}
ordered = sorted(vocabulary, key=lambda s: -voynich[s])
vocabulary_counts = Counter({s: voynich[s] for s in vocabulary})


def homophone_rows(table):
    """character → reading for tables in the homophone-row layout readings() does not parse (莘县张鲁回族话: "tsɿ¹³资兹";
    东干陕西话: Cyrillic, IPA, tone, characters): the reading is the last IPA field before the characters, tones dropped"""
    out = {}
    for line in (FOLDER / table).read_text(errors="replace").splitlines():
        *heads, last = NOTE.sub("", line).split("\t")
        first = HAN.search(last)
        if not first:
            continue
        fields = [TONE.sub("", f).strip() for f in [*heads, last[:first.start()]]]
        ipa = [f for f in fields if f and IPA_FIELD.search(f) and not HAN.search(f)]
        if ipa:
            for c in "".join(HAN.findall(last[first.start():])):
                out.setdefault(c, ipa[-1])
    return out | {old: out[new] for old, new in simplified().items() if new in out and old not in out}


def table_readings(table):
    """readings() of the table; the homophone-row reader when readings() finds almost nothing (named in the output)"""
    found = readings(table)
    return (found, False) if len(found) >= UNPARSED else (homophone_rows(table), True)


def table_sounds(table, variety=GENERIC):
    """character → (plain reading, stopped?) for the characters the table reads"""
    out = {}
    for c, r in table_readings(table)[0].items():
        try:
            sound = plain(r, variety)
        except (IndexError, KeyError, ValueError):
            continue
        if sound[0]:
            out[c] = sound
    return out


def inventory(table):
    """(table, characters, coverage, graded match, overlap, overlap shuffled, ρ, ρ shuffled) or (table, reason)"""
    try:
        sounds = table_sounds(table)
    except Exception as error:  # a table the reader cannot parse is reported, not hidden
        return table, f"unreadable: {type(error).__name__}"
    readable = {c: r for c, r in sounds.items() if c in old_counts}
    coverage = sum(old_counts[c] for c in readable) / old_counts.total()
    if len(sounds) < MIN_CHARACTERS or coverage < MIN_COVERAGE:
        return table, f"skipped: {len(sounds)} characters, {coverage:.0%} coverage"
    by_reading = defaultdict(list)
    for c, r in readable.items():
        by_reading[r].append(c)
    scores = {r: {s: similarity(s, GENERIC, *r) for s in vocabulary} for r in by_reading}
    best = {s: max(row[s] for row in scores.values()) for s in vocabulary}
    graded = sum(n * best[s] for s, n in vocabulary_counts.items()) / vocabulary_counts.total()
    reading_fits = {r: {s: w for s, w in row.items() if w >= MIN_SIMILARITY} for r, row in scores.items()}
    fits = {c: reading_fits[r] for c, r in readable.items()}
    counts = {c: old_counts[c] for c in readable}
    ov, rho, _ = agreement(class_distribution(fits, counts), vocabulary_counts)
    rng = random.Random(SEED)
    controls = []
    for _ in range(INVENTORY_SHUFFLES):
        moved = list(fits.values())
        rng.shuffle(moved)
        controls.append(agreement(class_distribution(dict(zip(fits, moved)), counts), vocabulary_counts))
    return (table, len(sounds), coverage, graded, ov, statistics.mean(c[0] for c in controls), rho, statistics.mean(c[1] for c in controls))


def z_score(real, controls):
    mean = statistics.mean(controls)
    return (real - mean) / (statistics.pstdev(controls) or 1e-9)


def sequence(job):
    """(table, z inside words, z along lines, z on the Hakka stream, gain along lines)"""
    table, streams = job
    sounds = {c: {GENERIC: r} for c, r in table_sounds(table).items()}
    mapping = character_classes(GENERIC, sounds, set(old_counts), ordered)
    half_a, _ = text_runs(DEFAULT_GENRE)
    rng = random.Random(SEED)
    model = Model(encoded(half_a, mapping), vocabulary)
    controls = [Model(encoded(half_a, shuffled(mapping, rng)), vocabulary) for _ in range(SHUFFLES)]
    return (table, *(z_score(model.gain(pairs), [m.gain(pairs) for m in controls]) for pairs in streams), model.gain(streams[1]))


def is_northwest(table):
    return bool(NORTHWEST.search(table)) and not any(x in table for x in NOT_NORTHWEST)


def lean_job(job):
    """(table, half, z of the Voynich, z of each stirred Voynich), all along lines"""
    table, half, streams = job
    sounds = {c: {GENERIC: r} for c, r in table_sounds(table).items()}
    mapping = character_classes(GENERIC, sounds, set(old_counts), ordered)
    runs = text_runs(DEFAULT_GENRE)[half]
    rng = random.Random(SEED)
    model = Model(encoded(runs, mapping), vocabulary)
    controls = [Model(encoded(runs, shuffled(mapping, rng)), vocabulary) for _ in range(LEAN_SHUFFLES)]
    real, *stirred = (z_score(model.gain(pairs), [m.gain(pairs) for m in controls]) for pairs in streams)
    return table, half, real, stirred


def lean():
    tables = SEQUENCE_TABLE_ROW.findall(OUT.read_text())
    streams = [voynich_streams(vocabulary)[1]] + [voynich_streams(vocabulary, random.Random(k))[1] for k in range(STIRRED)]
    with multiprocessing.get_context("fork").Pool() as pool:
        rows = pool.map(lean_job, [(t, half, streams) for t in tables for half in (0, 1)], chunksize=1)
    by_table = defaultdict(dict)
    for table, half, real, stirred in rows:
        by_table[table][half] = real, stirred
    out = [f"z along lines against {LEAN_SHUFFLES} shuffled readings, trained on half A or half B of the medical texts; stirred = mean of "
           f"{STIRRED} Voynich texts with the words of each line shuffled", "",
           "group | tables | A | A stirred | B | B stirred", "---|---|---|---|---|---"]
    for name, wanted in (("northwest", True), ("other", False)):
        group = [by_table[t] for t in tables if is_northwest(t) == wanted]
        cells = [f"{statistics.mean(value(t[half]) for t in group):+.1f}" for half in (0, 1) for value in (lambda r: r[0], lambda r: statistics.mean(r[1]))]
        out.append(f"{name} | {len(group)} | " + " | ".join(cells))
    out += ["", "table | northwest | A | A stirred | B | B stirred", "---|---|---|---|---|---"]
    for t in sorted(tables, key=lambda t: -by_table[t][0][0] - by_table[t][1][0]):
        cells = [f"{x:+.1f}" for half in (0, 1) for x in (by_table[t][half][0], statistics.mean(by_table[t][half][1]))]
        out.append(f"{t} | {'yes' if is_northwest(t) else ''} | " + " | ".join(cells))
    LEAN_OUT.write_text("\n".join(out) + "\n")
    print("\n".join(out))


def expected_max_z(n, rng):
    return statistics.mean(max(rng.gauss(0, 1) for _ in range(n)) for _ in range(NULL_SIMULATIONS // max(n, 1) + 200))


def main():
    tables = sorted(p.name for p in FOLDER.glob("*.tsv"))
    context = multiprocessing.get_context("fork")
    with context.Pool() as pool:
        results = pool.map(inventory, tables, chunksize=4)
    scored = sorted((r for r in results if len(r) > 2), key=lambda r: -r[3])
    reasons = Counter(r[1].split(":")[0] for r in results if len(r) == 2)
    rescued = [r[0] for r in scored if table_readings(r[0])[1]]
    unreadable = [r for r in results if len(r) == 2 and r[1].startswith("unreadable")]

    inside, running = voynich_streams(vocabulary)
    hakka_sounds = {c: {HAKKA: r} for c, r in table_sounds(CORE["Hakka (Meixian, 1900s)"], HAKKA).items()}
    _, half_b = text_runs(DEFAULT_GENRE)
    rng = random.Random(SEED)
    hakka_runs = encoded(half_b, character_classes(HAKKA, hakka_sounds, set(old_counts), ordered))
    pool_syllables, weights = list(vocabulary), [voynich[s] for s in vocabulary]
    hakka_stream = bigrams(noisy(hakka_runs, POSITIVE_NOISE, pool_syllables, weights, rng, len(running)))
    northwest = [r[0] for r in scored if is_northwest(r[0])]
    chosen = list(dict.fromkeys([r[0] for r in scored[:SEQUENCE_TOP]] + northwest + [CORE["Hakka (Meixian, 1900s)"]]))
    streams = (inside, running, hakka_stream)
    with context.Pool() as pool:
        sequenced = pool.map(sequence, [(t, streams) for t in chosen], chunksize=1)
    by_table = {r[0]: r for r in scored}
    null_rng = random.Random(SEED)
    null = expected_max_z(len(chosen), null_rng)

    lines = [__doc__.split("\n")[0], "",
             f"tables: {len(tables)}; scored {len(scored)}; " + ", ".join(f"{k} {n}" for k, n in reasons.items())
             + f"; read by the homophone-row reader because readings() cannot parse them: {', '.join(rescued) or 'none'}"
             + (f"; unreadable examples: {', '.join(t for t, _ in unreadable[:5])}" if unreadable else ""), "",
             f"## Inventory: the {SHOWN} best by graded match (all tables), Δov / Δρ = against shuffled readings",
             "table | characters | coverage | graded | overlap | Δov | ρ | Δρ", "---|---|---|---|---|---|---|---"]
    lines += [f"{t} | {n} | {cov:.0%} | {g:.3f} | {ov:.3f} | {ov - ovs:+.3f} | {rho:+.2f} | {rho - rhos:+.3f}" for t, n, cov, g, ov, ovs, rho, rhos in scored[:SHOWN]]
    deltas = sorted(r[6] - r[7] for r in scored)
    lines += ["", f"Δρ over all {len(scored)} tables: median {deltas[len(deltas) // 2]:+.3f}, max {deltas[-1]:+.3f}, min {deltas[0]:+.3f}",
              "best Δρ: " + ", ".join(f"{r[0]} {r[6] - r[7]:+.3f}" for r in sorted(scored, key=lambda r: r[7] - r[6])[:8]), "",
              f"## Sequence test ({len(chosen)} tables: top {SEQUENCE_TOP} by graded match, the northwest / Hui / Dungan tables, Hakka)",
              f"z = gain of the table's model against its shuffled readings ({SHUFFLES} shuffles); expected largest z of {len(chosen)} tables "
              f"under the null: {null:+.1f} per column",
              "table | graded | z inside words | z along lines | z on Hakka text (30 % noise) | gain along lines", "---|---|---|---|---|---"]
    for t, z_in, z_run, z_hakka, gain in sorted(sequenced, key=lambda r: -r[2]):
        g = by_table.get(t)
        lines.append(f"{t} | {g[3]:.3f} | {z_in:+.1f} | {z_run:+.1f} | {z_hakka:+.1f} | {gain:+.3f}" if g else f"{t} | – | {z_in:+.1f} | {z_run:+.1f} | {z_hakka:+.1f} | {gain:+.3f}")
    OUT.write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    lean() if "--lean" in sys.argv else main()
