#!/usr/bin/env python3
"""Bath compounds (沐浴, 洗浴, 浴湯, 清水 …) in the Voynich text by tolerant edit distance (user 2026-12-22: "see everything through a Levenshtein lens", g = k).
Every word and every pair of neighbouring words is reduced to coarse sounds; a compound 'occurs' where the distance is at most NEAR_ENOUGH.
Asked: does it occur more often on bath pages than on other B pages? Control: RANDOM common two-character words of the Chinese texts.
Second control: 浴 joined to other common characters, since ol alone is already a bath word. Compounds with fewer than MIN_HITS hits are left out.
Key 'open': -l is l; key 'stop': -l is a lost -k, so ol = ok.
usage: PYTHONPATH=. python3 bath_fuzzy.py"""
import random
import re
from collections import Counter, defaultdict

import numpy as np

from bath_homophones import TEXTS
from chinese_varieties import CORE, readings
from dunhuang_labels import cost, dunhuang, label_classes
from entropy_languages import HAN, body
from voynich_corpus import tokens

BATHS = "沐浴 洗浴 浴湯 湯浴 浴池 浴水 出浴 淨浴 浴室 藥浴 藥湯 溫泉 溫湯 熱水 熱湯 湯水 清水 井水 洗淨 清淨 洗足 女子 婦人".split()
RANDOM, NEAR_ENOUGH, GAP, MAX_LENGTH, SEED, MIN_HITS, PARTNERS = 300, 0.25, 0.8, 10, 1, 10, 150
CLASSES = " KGHCSNMPTLaionmgrlkp"
SOUNDS = [("tʰ", "T"), ("ts", "C"), ("tɕ", "C"), ("tʃ", "C"), ("tʂ", "C"), ("dz", "C"), ("dʑ", "C"), ("dʐ", "C"), ("zh", "C"), ("ch", "C"), ("sh", "S"), ("z", "C"), ("c", "C"),
          ("ʈ", "T"), ("ɖ", "T"), ("ɕ", "S"), ("ʃ", "S"), ("ʂ", "S"), ("ʑ", "S"), ("s", "S"), ("ŋ", "G"), ("ng", "G"), ("ɲ", "N"), ("ɳ", "N"), ("n", "N"), ("m", "M"), ("ph", "P"), ("p", "P"),
          ("b", "P"), ("f", "P"), ("v", ""), ("th", "T"), ("t", "T"), ("d", "T"), ("kh", "K"), ("k", "K"), ("g", "K"), ("q", "K"), ("x", "H"), ("h", "H"), ("ɦ", ""), ("l", "L"), ("r", "L")]
VOWELS = [("a", "aɑɐ"), ("o", "oɔuʌɤɯʊɒ"), ("i", "eɛæəiɨɪyʉøœ")]
ENDS = [("ng", "g"), ("ŋ", "g"), ("n", "n"), ("m", "m"), ("k", "k"), ("g", "k"), ("h", "k"), ("ʔ", "k"), ("t", "r"), ("d", "r"), ("p", "p"), ("b", "p"), ("r", "r")]


def classes(sound):
    onset, vowels, end = re.match(r"([^aɑɐoɔuʌɤɯʊɒeɛæəiɨɪyʉøœjw]*)[jwʲˠʰ]*([aɑɐoɔuʌɤɯʊɒeɛæəiɨɪyʉøœw]*)(.*)", sound).groups()
    main = next((v for v, letters in VOWELS if any(x in letters for x in vowels) and (v != "i" or not re.search("[aɑɐoɔuʌɤɯʊɒ]", vowels))), "")
    return next((c for s, c in SOUNDS if onset.startswith(s)), "") + main + next((c for s, c in ENDS if end.startswith(s)), "")


def distances(name, matrix, lengths, costs):
    """edit distance of one name to every row of the padded matrix at once"""
    rows = np.tile(np.arange(matrix.shape[1] + 1) * GAP, (len(matrix), 1))
    for i, x in enumerate(name, 1):
        new = np.empty_like(rows)
        new[:, 0] = i * GAP
        change = rows[:, :-1] + costs[CLASSES.index(x)][matrix]
        for j in range(1, rows.shape[1]):
            new[:, j] = np.minimum(np.minimum(rows[:, j], new[:, j - 1]) + GAP, change[:, j - 1])
        rows = new
    return rows[np.arange(len(matrix)), lengths] / np.maximum(lengths, len(name))


def windows(key):
    lines, count = defaultdict(list), {}
    for t in tokens():
        if t.L == "B" and t.locus == "P" and re.fullmatch("[a-z]+", t.word):
            lines[t.folio, t.line, t.I == "B"].append(t.word)
    sound = {}
    for (*_, bath), line in lines.items():
        for span in line + [f"{a} {b}" for a, b in zip(line, line[1:])]:
            count.setdefault(span, [0, 0])[bath] += 1
    for word in {w for span in count for w in span.split()}:
        read = label_classes(word, "ours")[0]
        sound[word] = re.sub(r"[lL](?![aio])", "k", read) if key == "stop" else read
    spans = [(s, n, "".join(sound[w] for w in s.split())) for s, n in count.items()]
    return [(s, n, c) for s, n, c in spans if 3 <= len(c) <= MAX_LENGTH]


def main():
    costs = np.array([[1 if " " in (a, b) else cost(a, b) for b in CLASSES] for a in CLASSES])
    text = ["".join(HAN.findall(body(f))) for f in TEXTS.values()]
    pairs = Counter(t[i:i + 2] for t in text for i in range(len(t)))
    common = [w for w, _ in pairs.most_common(1500) if w not in BATHS]
    controls = random.Random(SEED).sample(common, RANDOM)
    partners = [c for c, _ in Counter("".join(text)).most_common(PARTNERS)]
    varieties = {name: {c: classes(s) for c, s in readings(columns).items()} for name, columns in CORE.items()}
    varieties["Dunhuang"] = {c: classes(a.lstrip("ɦ") + b) for c, (a, b) in dunhuang()[0].items()} | {"浴": "ok"}
    varieties["Tang"]["湯"] = "Tag"  # the table gives the rare reading 商 for 湯  # 浴 as its homophone 欲
    print({v: "".join(r.get("沐", "?")) + "-" + r.get("浴", "?") for v, r in varieties.items()})
    for key in ("open", "stop"):
        spans = windows(key)
        matrix = np.array([[CLASSES.index(x) for x in c.ljust(MAX_LENGTH)] for *_, c in spans])
        lengths = np.array([len(c) for *_, c in spans])
        counts = np.array([n for _, n, _ in spans])
        base = counts.sum(axis=0)
        cache = {}

        def score(sound):
            if sound not in cache:
                near = distances(sound, matrix, lengths, costs)
                hits = counts[near <= NEAR_ENOUGH].sum(axis=0)
                cache[sound] = (np.log((hits[1] + 1) / (hits[0] + 1) * base[0] / base[1]), hits, near)
            return cache[sound]

        print(f"\nkey {key}: bath / other B pages, how many times more frequent (hits in the baths); p = share of common Chinese words at least as bath-like")
        for name, sounds in varieties.items():
            say = lambda w, s=sounds: s[w[0]] + s[w[1]] if w[0] in s and w[1] in s else None
            enough = lambda s: score(s)[1].sum() >= MIN_HITS
            null = np.array([score(s)[0] for w in controls if (s := say(w)) and enough(s)])
            beside = {first: np.array([score(s)[0] for c in partners if c not in "浴沐湯水池" and (s := say("浴" + c if first else c + "浴")) and enough(s)]) for first in (True, False)}
            rows = []
            for w in BATHS:
                if (s := say(w)) and enough(s):
                    ratio, hits, near = score(s)
                    best = sorted((i for i in np.flatnonzero(near <= NEAR_ENOUGH)), key=lambda i: -counts[i][1])[:3]
                    same = f"{np.mean(beside[w[0] == '浴'] >= ratio):.2f}" if "浴" in w else ""
                    rows.append((np.mean(null >= ratio), w, s, np.exp(ratio), hits[1], [spans[i][0] for i in best], same))
            p = np.array([r[0] for r in rows])
            print(f"   {name:22} median p {np.median(p):.2f}, p<0.05: {(p < .05).sum()} of {len(p)}")
            for r in sorted(rows)[:6]:
                print(f"      {r[1]} {r[2]:7} p {r[0]:.3f} ×{r[3]:.1f} ({r[4]}) {'among 浴 + any: ' + r[6] if r[6] else ''}  " + ", ".join(r[5]))


if __name__ == "__main__":
    main()
