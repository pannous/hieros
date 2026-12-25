#!/usr/bin/env python3
"""Cut at ending + space + next prefix (the prefix follows the ending before it): is the JOINT or the BODY one letter?
Uses the one-letter search of ring_one_letter.py (free key, several pieces per letter) on the joint stream and the body stream,
each with its Latin check (Latin written with the same number of pieces)."""
import random
import re
import sys
from collections import Counter
from multiprocessing import Pool

from ring_one_letter import LENGTH, SEED, SHOWN, STARTS, latin_check, score, solve
from voynich_corpus import tokens

FRONT = re.compile(r"^(qo|o|y)?(.*)$")
END = re.compile(r"(.*?)(aiin|ain|aiir|air|eey|ey|dy|y|l|r|n|s|m|o|d)?$")
GALLOWS = {"ksh": "kch", "tsh": "tch", "psh": "pch"}
TOP_BODIES = 40


def streams():
    lines = {}
    for t in tokens():
        if t.locus == "P":
            lines.setdefault((t.folio, t.line), []).append(t.word)
    joints, bodies = [], []
    for words in lines.values():
        for word, after in zip(words, words[1:] + [None]):
            body, ending = END.match(FRONT.match(word)[2]).groups()
            front = FRONT.match(after)[1] if after else "|"
            joints.append(f"{ending or '-'}.{front or '-'}")
            bodies.append(body or "-")
    top = {b for b, _ in Counter(bodies).most_common(TOP_BODIES)}
    return {"joint (ending + next prefix)": joints, f"body ({TOP_BODIES} commonest, rest dropped)": [b for b in bodies if b in top]}


def main():
    rng = random.Random(SEED)
    texts, truth = {}, {}
    for name, pieces in streams().items():
        start = len(pieces) // 3
        texts[name] = pieces[start:start + LENGTH]
        check, plain = latin_check(len(set(texts[name])), rng)
        texts[f"Latin check for: {name}"], truth[f"Latin check for: {name}"] = check, plain
    with Pool(4) as pool:
        found = pool.map(solve, [(n, SEED + s, p) for n, p in texts.items() for s in range(STARTS)], chunksize=1)
    for name, pieces in texts.items():
        _, value, key = max((f for f in found if f[0] == name), key=lambda f: f[1])
        reading = "".join(key[p] for p in pieces)
        right = f", letters right {sum(a == b for a, b in zip(reading, truth[name])) / len(reading):.0%}" if name in truth else ""
        print(f"### {name}: {len(set(pieces))} pieces, {value:.2f}{right}\n  {reading[:SHOWN]}")
        if name not in truth:
            print("  " + " ".join(f"{k}={v}" for k, v in sorted(key.items(), key=lambda kv: -pieces.count(kv[0]))[:30]))
        print()


if __name__ == "__main__":
    sys.exit(main())
