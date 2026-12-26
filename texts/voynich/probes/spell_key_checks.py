#!/usr/bin/env python3
"""Does the best spell key (spell_shift.py, S1) go with the ring places? (user 2026-12-26: "check if our prior aligns with our number
insights") A hit: the letter a sign gets stands at the same place in the Latin alphabet as the sign on the f57v ring (o = 1, l = 2 …)
or in the f49v column (o r y c v k s p = 1-8). Chance: the same letters dealt to the same signs at random.
usage: PYTHONPATH=. python3 spell_key_checks.py > spell_key_checks.out"""
import random
import re
from collections import Counter

from holy_names import MOSES, between, names, page
from label_names import NAMES, distance, labels
from spell_shift import JOINED, LATIN, RHYMES, SEED, best_keys, costs
from voynich_corpus import tokens

RING = {"o": 1, "l": 2, "d": 3, "r": 4, "k": 7, "m": 8, "f": 9, "p": 9, "t": 11, "s": 12, "y": 15, "c": 16, "q": 17}  # q ≈ @172 (17.md)
COLUMN = {s: i for i, s in enumerate("orycvksp", 1)}
DEALS = 100_000
S1 = dict(zip("oeyaCSktlrdsqNMpfmichn", "aieohprlyxcmvnstzgbfdq"))
RING_KEY = S1 | dict(zip("oldrkmfptsycq", "abcdghiilmpqr"))
MIN_LETTERS, CLOSE, LABEL_DEALS = 4, .34, 200
WHEELS = ("f67r1", "f67r2", "f67v1", "f67v2", "f68v3", "f69r", "f69v", "f70r1", "f70r2")
SHOWN_PAGES = ("f70v2", "f70v1", "f71r", "f71v", "f72r1", "f72r2", "f72r3", "f72v3", "f72v2", "f72v1", "f73r", "f73v", "f67r2", "f68r1", "f68r2", "f68r3", "f88r", "f99r", "f102r2")
WRITTEN_MONTHS = "mars aberil may iong iollet augst septembre octembre novembre decembre ianvier fevrier hornung merz abrelle meie brachot hevmonat ovgst herbst wintermonat"
WANTED = {"months": [w.replace("u", "v") for w in (NAMES["months"] + " " + WRITTEN_MONTHS).split()], "signs and planets": [w.replace("u", "v") for w in (NAMES["zodiac"] + " " + NAMES["planets"]).split()],
          "stars": [w.replace("u", "v") for w in (NAMES["stars"] + " " + NAMES["astrolabe"]).split()], "plants": [w.replace("u", "v") for w in NAMES["plants"].split()],
          "holy names": sorted({w.replace("u", "v") for w in names(between(page("raziel"), MOSES)) if len(w) > 3})}


def hits(key, places, offset=0):
    return sorted(s for s, place in places.items() if s in key and LATIN.index(key[s]) + 1 == place + offset)


def written(word, key):
    for group, sign in JOINED.items():
        word = word.replace(group, sign)
    return "".join(key.get(s, "?") for s in word)


def closest(readings, wanted):
    """(distance, label place, EVA, reading, name) for every label: letters wrong / longer length"""
    out = []
    for place, eva, read in readings:
        if len(read) >= MIN_LETTERS:
            score, name = min((distance(read, name), name) for name in wanted)
            out.append((score, place, eva, read, name))
    return sorted(out)


def labels_read():
    found = [(place, "".join(words)) for place, _, words in labels() if all(re.fullmatch("[acdefhiklmnopqrsty]+", w) for w in words)]
    wheels = {}
    for t in tokens():
        if t.folio in WHEELS and t.locus in "CR" and re.fullmatch("[acdefhiklmnopqrsty]+", t.word):
            wheels.setdefault(f"{t.folio}.{t.line}", []).append(t.word)
    vowels, others = [s for s in S1 if S1[s] in "aeio"], [s for s in S1 if S1[s] not in "aeio"]
    rng, dealt = random.Random(SEED), []
    for _ in range(LABEL_DEALS):
        dealt.append(dict(zip(vowels, rng.sample([S1[s] for s in vowels], len(vowels)))) | dict(zip(others, rng.sample([S1[s] for s in others], len(others)))))
    for title, key in (("S1", S1), ("ring place = place in the Latin alphabet, vowels and groups as in S1", RING_KEY)):
        print(f"\n## Labels, {title}: " + " ".join(f"{s}={x}" for s, x in key.items()))
        for page in SHOWN_PAGES:
            print(f"  {page:6} " + "  ".join(f"{w} {written(w, key)}" for place, w in found if place.split('.')[0] == page)[:900])
        for place, words in wheels.items():
            if len(words) in range(8, 40):
                print(f"  {place:8} {' '.join(written(w, key) for w in words)[:260]}")
        for group, wanted in WANTED.items():
            real = closest([(p, w, written(w, key)) for p, w in found], wanted)
            near = sum(r[0] <= CLOSE for r in real)
            chance = [sum(r[0] <= CLOSE for r in closest([(p, w, written(w, k)) for p, w in found], wanted)) for k in dealt]
            print(f"  near {group}: {near} labels, dealt keys {sum(chance) / len(chance):.1f} (as many or more in {sum(c >= near for c in chance) / len(chance):.0%}): "
                  + ", ".join(f"{p} {w} {r} ~ {n}" for _, p, w, r, n in real[:7]))


def main():
    everything = [t.word for t in tokens() if t.locus == "P" and re.fullmatch("[acdefhiklmnopqrsty]+", t.word)]
    holy = [w for w in names(between(page("raziel"), MOSES)) if len(w) > 1]
    for spelling, groups in (("one letter per sign", {}), ("ch, sh, iin, in as one sign", JOINED)):
        words = Counter(everything)
        for group, sign in groups.items():
            joined = Counter()
            for w, n in words.items():
                joined[w.replace(group, sign)] += n
            words = joined
        signs = [s for s, _ in Counter(s for w, n in words.items() for s in w * n).most_common(len(LATIN))]
        words = Counter({w: n for w, n in words.items() if set(w) <= set(signs)})
        for target, spells in (("rhyming spells", RHYMES), ("rhyming spells + Semiphoras", RHYMES + holy)):
            print(f"\n## {spelling}, {target}")
            for bits, key in best_keys(costs(spells), words, signs, random.Random(SEED)):
                rng, letters = random.Random(SEED), list(key.values())
                found = hits(key, RING)
                dealt = [len(hits(dict(zip(key, rng.sample(letters, len(letters)))), RING)) for _ in range(DEALS // 20)]
                print(f"  {bits:.2f} bits: ring {len(found)} hits {' '.join(f'{s}={key[s]}' for s in found):20} by chance {sum(d >= len(found) for d in dealt) / len(dealt):.1%}"
                      f" | f49v column {' '.join(f'{s}={key[s]}' for s in hits(key, COLUMN)) or '-':10} | one place off {len(hits(key, RING, 1))}, {len(hits(key, RING, -1))} | " + " ".join(f"{s}={key[s]}" for s in RING if s in key))


if __name__ == "__main__":
    main()
    labels_read()
