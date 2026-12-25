#!/usr/bin/env python3
"""Each word = one Latin syllable, built only from the choices tonight's facts leave free (notes/cipher_facts.md):
consonant = first ring sign of the body after taking off qo-/o-/y- and the line-start mark (ring placing, default
'line before'); vowel = the ending family / e-count (a -> A, o -> O, e -> E, ee -> I, eee -> U, none -> no vowel).
Syllables are joined per line and scored by Latin letter-pair likelihood (ring_vowel_homophones.latin_model),
for all 34 ring placings; the best and the 'line before' placing are shown for eyeballing."""
import re
import sys
from collections import defaultdict

from ring_mapping import LATIN
from ring_vowel_gallows import placing
from ring_vowel_homophones import latin_model
from voynich_corpus import split_prefix, tokens

LINE_MARK = re.compile(r"^[ydst](?=c?[cs]h|[ao])")
CORE = re.compile(r"^(?:c([ktpf])h|([cs])h|(@\d+;)|(.))")
SLOT = re.compile(r"^(?:c[ktpf]h|[cs]h|@\d+;|.)(e*)([ao]?)")
VOWEL = {"a": "A", "o": "O", "e": "E", "ee": "I", "eee": "U"}
SHOWN_LINES = 12


def syllable(word, table):
    m = CORE.match(word)
    if not m:
        return ""
    sign = next(g for g in m.groups() if g)
    consonant = table.get({"s": "c"}.get(sign, sign), "")
    slot = SLOT.match(word)
    es, ao = slot.group(1), slot.group(2)
    return consonant + VOWEL.get(ao or es, "")


def lines():
    out = defaultdict(list)
    for t in tokens():
        if t.locus != "P":
            continue
        w = t.word
        if t.line_pos == "first" and not t.para_start:
            w = LINE_MARK.sub("", w)
        out[t.folio, t.line].append(split_prefix(w)[1])
    return out


def score(texts, model):
    total = count = 0
    for text in texts:
        s = "#" + text + "#"
        total += sum(model[a, b] for a, b in zip(s, s[1:]))
        count += len(s) - 1
    return total / max(count, 1)


def main():
    model = latin_model()
    corpus = lines()
    results = []
    for direction in (1, -1):
        for turn in range(len(LATIN)):
            table = {s: letters[0] for s, letters in placing(turn, direction).items()}
            table["f"] = table["p"] = table.pop("fp")
            texts = ["".join(syllable(w, table) for w in words) for words in corpus.values()]
            results.append((score(texts, model), turn, direction, table, texts))
    results.sort(key=lambda r: -r[0])
    for rank, (value, turn, direction, *_ ) in enumerate(results, 1):
        if rank <= 5 or (turn, direction) == (1, 1):
            print(f"{rank:2}. turn {turn:2} dir {direction:2}: {value:.3f} per letter pair")
    keys = list(corpus)
    for value, turn, direction, table, texts in [results[0]] + [r for r in results if (r[1], r[2]) == (1, 1)]:
        print(f"\nturn {turn} dir {direction}:")
        for k, text in list(zip(keys, texts))[:SHOWN_LINES]:
            print(f"  {k[0]}.{k[1]:<3} {' '.join(corpus[k])[:60]:60} {text}")


if __name__ == "__main__":
    sys.exit(main())
