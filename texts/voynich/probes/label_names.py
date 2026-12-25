#!/usr/bin/env python3
"""Labels as half the picture (2026-12-25): every label (ZL locus L*: zodiac, herbal/pharma, cosmological, star pages)
read through the 17.md key (shifted ring, unshifted ring, the best filled mirror key), forwards and mirrored (mirror_page
reading: final y and front mark dropped, word reversed; a multi-word label is joined, word order reversed for the
mirror). Each reading is matched fuzzily (edit distance / longer length) against names a label could carry: Latin
zodiac signs, months, planets, weekdays, star names, common herbal plant names, the Arabic astrolabe stars.
Control: the same labels with their signs shuffled inside each word. Closest pairs printed for the eye; single hits
are candidates only (one Voynich word is usually not one Latin word)."""
import random
import re
from collections import defaultdict
from functools import lru_cache
from statistics import mean

from calendar_names import ASTROLABE_STARS
from eyeball_lists import SCHEMA_SHIFTED, SCHEMA_UNSHIFTED, glyphs, schema_spell
from mirror_page import KEYS, as_v, read
from voynich_corpus import CORPUS, LINE, clean

NAMES = {
    "zodiac": "aries taurus gemini cancer leo virgo libra scorpio scorpius sagittarius capricornus aquarius pisces",
    "months": "ianuarius februarius martius aprilis maius iunius iulius augustus september october nouember december",
    "planets": "sol luna mars mercurius iupiter uenus saturnus",
    "weekdays": "dominica feria sabbatum lunae martis mercurii iouis ueneris saturni",
    "stars": "aldebaran algol arcturus sirius canicula spica uega altair rigel regulus antares capella pleiades "
             "hyades orion polus deneb fomalhaut procyon castor pollux arista",
    "astrolabe": " ".join(s.replace("_", "") for s in ASTROLABE_STARS),
    "plants": "absinthium salvia ruta rosa lilium uiola mentha malua plantago urtica artemisia betonica uerbena "
              "papauer mandragora feniculum anetum petroselinum apium cicuta sinapis allium cepa porrum lactuca "
              "nasturtium hedera aloe crocus croceus mirra thus piper cinnamomum zinziber galanga gariofilum "
              "rosmarinus lauendula hyssopus satureia origanum serpillum basilicum camomilla millefolium "
              "consolida centaurea gentiana elleborus aristolochia buglossa borago saxifraga polipodium "
              "filix iuniperus sambucus ebulus agrimonia tormentilla pimpinella pulegium calamentum",
}
NAME_LIST = sorted({(group, n) for group, names in NAMES.items() for n in names.split()}, key=lambda x: x[1])
SILENT = {"e": "", "h": ""}
READING_KEYS = {"shifted": SCHEMA_SHIFTED | SILENT, "unshifted": SCHEMA_UNSHIFTED | SILENT,
                "filled": KEYS["filled, s/sh = R, e-run = one E, d = D"]}
MIN_LETTERS, CONTROL_RUNS, SEED, SHOWN, CLOSE = 3, 3, 7, 40, 0.25
SIGN = re.compile(r"c[ktpf]h|[cs]h|@\d+;|.")


def labels():
    for raw in CORPUS.read_text().splitlines():
        if (m := LINE.match(raw)) and m.group(4) == "L":
            words = [w for w in re.split(r"[.,\s]+", clean(m.group(6))) if w.isalpha()]
            if words:
                yield f"{m.group(1)}.{m.group(2)}", m.group(5), words


def forwards(word, table):
    return schema_spell(word, {k: v for k, v in table.items() if isinstance(v, str)}).lower()


def readings(words):
    out = {}
    for key_name, table in READING_KEYS.items():
        out[f"{key_name} forwards"] = "".join(forwards(w, table) for w in words)
        out[f"{key_name} mirrored"] = "".join(read(w, table) for w in reversed(words))
    return {k: re.sub(r"[^a-z]", "", v.replace("j", "i").replace("v", "u")) for k, v in out.items()}


@lru_cache(maxsize=None)
def distance(a, b):
    previous = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        current = [i]
        for j, cb in enumerate(b, 1):
            current.append(min(previous[j] + 1, current[j - 1] + 1, previous[j - 1] + (ca != cb)))
        previous = current
    return previous[-1] / max(len(a), len(b))


@lru_cache(maxsize=None)
def best_name(reading):
    if len(reading) < MIN_LETTERS:
        return 1.0, None
    return min(((distance(reading, name), (group, name)) for group, name in NAME_LIST
                if abs(len(name) - len(reading)) <= max(len(name), len(reading)) * CLOSE + 1), default=(1.0, None))


def best(words):
    return min((best_name(r) + (k, r) for k, r in readings(words).items()), key=lambda x: x[0])


def shuffled(words, rng):
    out = []
    for w in words:
        signs = SIGN.findall(w)
        rng.shuffle(signs)
        out.append("".join(signs))
    return out


def summary(results):
    scores = [r[0] for r in results]
    return mean(scores), sum(s <= CLOSE for s in scores), sum(s == 0 for s in scores)


def main():
    all_labels = list(labels())
    results = [best(words) for _, _, words in all_labels]
    real = summary(results)
    print(f"{len(all_labels)} labels, {len(NAME_LIST)} names, {len(READING_KEYS) * 2} readings per label")
    print(f"real: mean best distance {real[0]:.3f}, within {CLOSE}: {real[1]}, exact: {real[2]}")
    rng = random.Random(SEED)
    for run in range(CONTROL_RUNS):
        c = summary([best(shuffled(words, rng)) for _, _, words in all_labels])
        print(f"control {run + 1} (signs shuffled in each word): mean {c[0]:.3f}, within {CLOSE}: {c[1]}, exact: {c[2]}")
    by_group = defaultdict(int)
    for r in results:
        if r[0] <= CLOSE:
            by_group[r[1][0]] += 1
    print("close pairs by name group:", dict(sorted(by_group.items(), key=lambda x: -x[1])))
    print(f"\n# the {SHOWN} closest label -> name pairs (distance, reading key, reading)")
    ranked = sorted(zip(all_labels, results), key=lambda x: (x[1][0], -len(x[1][3])))
    for (locus, kind, words), (score, (group, name), key, reading) in ranked[:SHOWN]:
        eva = " ".join(words)
        print(f"{score:.2f} {locus:10} L{kind:2} {eva:22} {' '.join(glyphs(w) for w in words):12} {key:18} "
              f"{as_v(reading):14} ~ {as_v(name)} ({group})")


if __name__ == "__main__":
    main()
