#!/usr/bin/env python3
"""Apothecary quantities in the recipe pages? Medieval recipes end items with weights in Roman numerals: ii, iii with a
long final stroke (iij) and ss for semis. Voynich i-runs + n/r (ain, aiin, aiiin, air, aiir) look like that. Test on
paragraph text of the recipe section ($I=S, f103-f116) against the herbal pages ($I=H): where do i-run words stand
(paragraph end, line end, line start, inside), how long are the runs (a numeral-like 2:3 mix?), and which words stand
before them (candidate quantity phrases)? Control: word order shuffled inside each paragraph."""
import random
import re
import sys
from collections import Counter

from eyeball_lists import glyphs
from voynich_corpus import CORPUS, LINE, PAGE_HEADER, PAGE_VARIABLE, WORD_SPLIT, clean

SECTIONS = {"S": "recipes (stars)", "H": "herbal"}
I_RUN_WORD = re.compile(r"(i+)[nr]$")
SEMIS_LIKE = re.compile(r"^s+$|ss")
PARAGRAPH_START, PARAGRAPH_END = "<%>", "<$>"
SHUFFLES, SEED, SHOWN = 500, 3, 15
UNIT_MIN_COUNT, UNIT_SHUFFLES, UNIT_SHOWN, LONE_SIGNS = 15, 1000, 25, ("s", "r", "l", "d", "y", "o", "m", "k", "t")


def paragraphs():
    """yields (section, folio, [lines of words]) for every paragraph"""
    section, folio, current = None, None, []
    for raw in CORPUS.read_text().splitlines():
        if m := PAGE_HEADER.match(raw):
            section, folio = dict(PAGE_VARIABLE.findall(m.group(2))).get("I"), m.group(1)
            continue
        if not (m := LINE.match(raw)) or m.group(4) != "P" or section not in SECTIONS:
            continue
        if PARAGRAPH_START in raw and current:
            yield section, folio, current
            current = []
        words = [w for w in WORD_SPLIT.split(clean(m.group(6))) if w and w.isalpha()]
        if words:
            current.append(words)
        if PARAGRAPH_END in raw and current:
            yield section, folio, current
            current = []


def positions(lines):
    """position label per word: paragraph end, line end, line start, inside"""
    out = []
    for n, words in enumerate(lines):
        for i, w in enumerate(words):
            last_line = n == len(lines) - 1
            label = ("paragraph end" if last_line and i == len(words) - 1 else "line end" if i == len(words) - 1
                     else "line start" if i == 0 else "inside")
            out.append((label, w))
    return out


def rates(paras, section):
    hits, totals = Counter(), Counter()
    for sec, _, lines in paras:
        if sec != section:
            continue
        for label, w in positions(lines):
            totals[label] += 1
            hits[label] += bool(I_RUN_WORD.search(w))
    return {label: (hits[label], totals[label]) for label in totals}


def shuffled(paras, rng):
    out = []
    for sec, folio, lines in paras:
        flat = [w for line in lines for w in line]
        rng.shuffle(flat)
        it = iter(flat)
        out.append((sec, folio, [[next(it) for _ in line] for line in lines]))
    return out


def followed(paras, section):
    """per word: (times followed by an i-run word on the same line, times followed by any word on the same line)"""
    hits, totals = Counter(), Counter()
    for sec, _, lines in paras:
        if sec == section:
            for words in lines:
                for a, b in zip(words, words[1:]):
                    totals[a] += 1
                    hits[a] += bool(I_RUN_WORD.search(b))
    return hits, totals


def units():
    """the lone signs s and r before an i-run word ('unit + number', recipe_weights lead) against shuffled paragraphs"""
    paras = list(paragraphs())
    rng = random.Random(SEED)
    for section, title in SECTIONS.items():
        hits, totals = followed(paras, section)
        base = sum(hits.values()) / sum(totals.values())
        controls = [followed(shuffled(paras, rng), section)[0] for _ in range(UNIT_SHUFFLES)]
        words = [w for w in totals if totals[w] >= UNIT_MIN_COUNT or w in LONE_SIGNS and totals[w]]
        rows = []
        for w in words:
            above = sum(c[w] >= hits[w] for c in controls) / UNIT_SHUFFLES
            rows.append((above, w))
        print(f"\n# {title}: next word on the line is an i-run word, {100 * base:.1f} % on average; "
              f"p = share of {UNIT_SHUFFLES} paragraph shuffles with as many")
        for w in LONE_SIGNS:
            if totals[w]:
                above = dict((x, a) for a, x in rows)[w]
                print(f"  lone {w:3} {glyphs(w)}  {hits[w]:3}/{totals[w]:<3} = {100 * hits[w] / totals[w]:4.0f} %  p = {above:.3f}")
        print("  strongest words before an i-run word:")
        for above, w in sorted(rows)[:UNIT_SHOWN]:
            print(f"    {w:10} {glyphs(w):12} {hits[w]:3}/{totals[w]:<4} = {100 * hits[w] / totals[w]:4.0f} %  p = {above:.3f}")
        pairs = Counter((a, b) for sec, _, lines in paras if sec == section for words in lines
                        for a, b in zip(words, words[1:]) if a in ("s", "r") and I_RUN_WORD.search(b))
        print("  s / r + i-run word, commonest pairs:", ", ".join(f"{a} {b} {n}" for (a, b), n in pairs.most_common(12)))


def main():
    paras = list(paragraphs())
    rng = random.Random(SEED)
    controls = [shuffled(paras, rng) for _ in range(SHUFFLES)]
    for section, title in SECTIONS.items():
        print(f"\n# {title}: {sum(1 for p in paras if p[0] == section)} paragraphs")
        real = rates(paras, section)
        control_rates = [rates(c, section) for c in controls]
        for label, (hit, total) in sorted(real.items()):
            share = hit / total
            above = sum(c[label][0] / c[label][1] >= share for c in control_rates) / SHUFFLES
            mean = sum(c[label][0] / c[label][1] for c in control_rates) / SHUFFLES
            print(f"  i-run words at {label:13} {hit:4}/{total:<5} = {100 * share:4.1f} %   shuffled mean {100 * mean:4.1f} %,"
                  f" as high or higher {above:.3f}")
        words = [w for sec, _, lines in paras if sec == section for line in lines for w in line]
        runs = Counter(len(m.group(1)) for w in words if (m := I_RUN_WORD.search(w)))
        finals = Counter(w[-1] for w in words if I_RUN_WORD.search(w))
        total_runs = sum(runs.values())
        print("  run lengths: " + ", ".join(f"{'i' * k}: {runs[k]} ({100 * runs[k] / total_runs:.0f} %)" for k in sorted(runs))
              + f"; final n {finals['n']}, r {finals['r']}")
        print(f"  semis-like words (s alone, ss): {sum(1 for w in words if SEMIS_LIKE.search(w))} of {len(words)}")
        before = Counter(a for sec, _, lines in paras if sec == section for line in lines
                         for a, b in zip(line, line[1:]) if I_RUN_WORD.search(b))
        all_words = Counter(words)
        lifted = sorted(((n / all_words[w], n, w) for w, n in before.items() if n >= 4), reverse=True)[:SHOWN]
        print("  words before an i-run word (count, share of that word's uses):")
        for share, n, w in lifted:
            print(f"    {w:10} {glyphs(w):10} {n:3}  {100 * share:3.0f} %")
        print("  paragraph ends (last 2 words), first paragraphs:")
        for sec, folio, lines in [p for p in paras if p[0] == section][:SHOWN]:
            tail = " ".join(lines[-1][-2:])
            print(f"    {folio:7} {tail:20} {' '.join(glyphs(w) for w in lines[-1][-2:])}")


if __name__ == "__main__":
    units() if "--units" in sys.argv else main()
