"""d 󿐉 = m instead of n? (user 2026-12-23)
For each one-syllable d-word, the Chinese characters with that rhyme (by each dialect, our key) and an m- or n- first sound
(by Middle Chinese, so every dialect is sorted alike). Which onset gives frequencies that follow the Voynich counts?
nj = the Middle Chinese 日 initial (人 二 日 而), n in Wu and Hakka speech, ŋ in Hakka, j or z elsewhere.\nControl: the same with other first sounds (t, p, k, s, l), to see how well any onset does.
usage: PYTHONPATH=. python3 d_as_m.py > d_as_m.out"""
import re
import sqlite3
from collections import Counter

import numpy as np

from bath_homophones import TEXTS
from chinese_varieties import DATABASE
from entropy_languages import body
from homonyms import dialects, glyphs
from voynich_corpus import tokens

# rhyme of each d-word by our key, as a pattern on the dialect syllable without its first consonant
RHYMES = {"daiin": r"i[ɛea]?n", "dain": r"u?[aɑ]n|on", "dair": r"i?[aɑ]i?", "dar": r"[aɑɐ]", "dal": r"[aɑɐ][ʔktp]?",
          "dy": r"[iɪ]|ei", "do": r"[ouɔ]", "dol": r"[ouɔ]+[ʔkt]?", "dor": r"[ouɔ]+u?", "dam": r"[aɑ]m",
          "dedy": r"[əeɤɛ]n?ŋ", "dody": r"[oəu]ŋ", "deedy": r"u?[aɑ]ŋ", "dchy": r"i?[aɑ]ŋ", "deey": r"[ie]", "dey": r"[əe]i?"}
ONSETS = {"m": r"m", "n": r"nr?(?!j)", "nj": r"nj", "t": r"t|th|d", "p": r"p|ph|b", "k": r"k|kh|g", "s": r"s|sr|sj|zj", "l": r"l"}
FIRST = re.compile(r"^(?:[ʔɦh]?[^aeiouɑɐɛɔəɤɪʊøyɿʅɯɨœæʌɒ]*)")


def middle_chinese_initials():
    out = {}
    for code, reading in sqlite3.connect(DATABASE).execute("select unicode, mc from mcpdict where mc != ''"):
        syllable = reading.split(",")[0].strip()
        out[chr(int(code, 16))] = next((o for o, p in ONSETS.items() if re.match(f"(?:{p})(?=[aeiouwyjr])", syllable)), None)
    return out


def main():
    words = Counter(t.word for t in tokens())
    frequency = Counter()
    for file in TEXTS.values():
        text = body(file)
        frequency.update({c: k / len(text) for c, k in Counter(text).items()})
    initial = middle_chinese_initials()
    found = [w for w in RHYMES if words[w] >= 5]
    voynich = np.log([words[w] for w in found])
    print("d-words:", " ".join(f"{w} {glyphs(w)} {words[w]}" for w in found))
    print("\nSpearman correlation of Voynich counts with the Chinese frequency of onset + rhyme (higher = follows better)")
    print(f"{'dialect':24}" + "".join(f"{o:>7}" for o in ONSETS))
    results = {o: [] for o in ONSETS}
    examples = {}
    for name, sounds in dialects().items():
        row = []
        for onset in ONSETS:
            totals = []
            for w in found:
                pattern = re.compile(f"(?:{RHYMES[w]})$")
                chars = [c for c, s in sounds.items() if initial.get(c) == onset and pattern.match(FIRST.sub("", s.lstrip("ʔ")))]
                totals.append(sum(frequency[c] for c in chars) + 1e-6)
                if onset in ("m", "n", "nj"):
                    examples.setdefault((w, onset), Counter()).update({c: frequency[c] for c in chars})
            rank = lambda x: np.argsort(np.argsort(x))
            rho = np.corrcoef(rank(voynich), rank(np.array(totals)))[0, 1]
            results[onset].append(rho)
            row.append(rho)
        print(f"{name:24}" + "".join(f"{r:+7.2f}" for r in row))
    print(f"{'mean':24}" + "".join(f"{np.mean(results[o]):+7.2f}" for o in ONSETS))
    print("\ncommonest characters for each d-word (all six dialects pooled)")
    for w in found:
        print(f"  {w:6} {glyphs(w)} {words[w]:4}   m: " + "".join(c for c, _ in examples[w, 'm'].most_common(8)) + "   n: " + "".join(c for c, _ in examples[w, 'n'].most_common(8)) + "   nj: " + "".join(c for c, _ in examples[w, 'nj'].most_common(6)))
    share = Counter(initial[c] for file in TEXTS.values() for c in body(file) if c in initial)
    total = sum(share.values())
    d_share = sum(n for w, n in words.items() if re.match(r"(q?o)?d", w)) / sum(words.values())
    print(f"\nshares: words starting with d (after o-, qo-) {d_share:.1%}; Chinese m- {share['m'] / total:.1%}, n- {share['n'] / total:.1%}, nj- (日 人 二) {share['nj'] / total:.1%}")


if __name__ == "__main__":
    main()
