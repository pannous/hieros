#!/usr/bin/env python3
"""Two-consonant words and compounds expected in a section (list fixed before looking, 2026-12-22).

Each item: Chinese word, expected section, Voynich spelling under the current key as a regex for one word, or two
regexes for two adjacent words in a line (a compound). The prefix o-/qo-/q- is optional everywhere. Every item is
tested under all 24 assignments of the four gallows k 󿐢 t 󿐣 p 󿐡 f 󿐠 to the stop classes (the spellings are
written for the current map; a permutation renames the gallows letters in them). -m words get two spellings:
with m, and with the -n endings (the -m sign is uncertain).
Reported: tokens, share in the expected section vs its base share, one-sided binomial p.

usage: PYTHONPATH=. python3 expected_words.py"""
import itertools
import math
import re
from collections import defaultdict

from voynich_corpus import tokens

SECTIONS = {"sky": "AZC", "herbal": "HP", "recipe": "PS", "bio": "B"}
PREFIX = "(?:o|qo|q)?"
N_ENDING = "(?:ain|aiin|iin|in)"
OPEN = "[lr]?"  # an open syllable may carry the tone/length mark -l/-r (beliefs.md)
ITEMS = [  # (group, Chinese, section, spelling: one regex or a pair for adjacent words)
    ("-m", "甘 kam sweet", "herbal", "k[ae]m"), ("-m", "甘 kam (as -n)", "herbal", "ka" + N_ENDING),
    ("-m", "南 nam south", "sky", "da?m"), ("-m", "南 nam (as -n)", "sky", "da" + N_ENDING),
    ("-m", "鹹 ɣɛm salty", "herbal", "che?m"), ("-m", "甜 dem sweet", "herbal", "te?m"),
    ("-m", "心 sim heart", "bio", "s[eh]?i?m"), ("-m", "陰 ʔim yin, moon", "sky", "y?i?m"),
    ("herbal", "寒 hán cold", "herbal", "chain"), ("herbal", "平 píng neutral", "herbal", "pe?dy"),
    ("herbal", "性寒 nature cold", "herbal", ("s?he?dy", "chain")), ("herbal", "味苦 tastes bitter", "herbal", ("d?y", "ko" + OPEN)),
    ("herbal", "主治 mainly treats", "herbal", ("ko" + OPEN, "ke?y")), ("herbal", "根 gēn root", "herbal", "kiin"),
    ("herbal", "莖 jīng stem", "herbal", "ke?dy"), ("recipe", "錢 qián weight", "recipe", "chaiin"),
    ("recipe", "兩 liǎng weight", "recipe", "le?dy"), ("recipe", "分 fēn weight", "recipe", "fa?i?in"),
    ("recipe", "煎 jiān decoct", "recipe", "kaiin"), ("recipe", "湯 tāng decoction", "recipe", "te?dy"),
    ("recipe", "散 sǎn powder", "recipe", "sain"),
    ("sky", "宮 gōng house", "sky", "ke?e?ody"), ("sky", "冬至 winter solstice", "sky", ("te?ody", "ke?y")),
    ("sky", "北斗 Dipper", "sky", ("pe?y", "te?o" + OPEN)), ("sky", "黃道 ecliptic", "sky", ("chee?dy", "te?o" + OPEN)),
    ("sky", "太陽 sun", "sky", ("te?y", "ye?dy")), ("sky", "太陰 moon", "sky", ("te?y", "y?iin")),
    ("sky", "星 xīng (five planets)", "sky", "s?he?dy"),
    ("bio", "子宮 womb", "bio", ("ky", "ke?ody")), ("bio", "月經 menses", "bio", ("ye?" + OPEN, "ke?dy")),
    ("bio", "溫泉 hot spring", "bio", ("o?iin", "chain")), ("bio", "湯 tāng hot water", "bio", "te?dy"),
]
GALLOWS = "ktpf"
PERMUTATIONS = ["".join(p) for p in itertools.permutations(GALLOWS)]  # PERMUTATIONS[0] == GALLOWS: the current map


def compiled(spelling, gallows):
    """the item's regexes with each gallows letter renamed: current k → gallows[0], t → gallows[1] …"""
    table = str.maketrans(GALLOWS, gallows)
    parts = spelling if isinstance(spelling, tuple) else (spelling,)
    return [re.compile(PREFIX + part.translate(table)) for part in parts]


def binomial_tail(k, n, p):
    """P(X ≥ k) for X ~ Binomial(n, p)"""
    log_terms = [math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1) + i * math.log(p)
                 + (n - i) * math.log1p(-p) for i in range(k, n + 1)]
    return sum(math.exp(term) for term in log_terms)


def main():
    lines = defaultdict(list)
    for t in tokens():
        lines[(t.folio, t.line)].append(t)
    all_tokens = [t for line in lines.values() for t in line]
    base = {s: sum(t.I in kinds for t in all_tokens) / len(all_tokens) for s, kinds in SECTIONS.items()}
    print("base shares: " + " ".join(f"{s} {v:.1%}" for s, v in base.items()))
    hits_by_map = defaultdict(int)
    print(f"per item: current map (k t p f), then the best of the {len(PERMUTATIONS)} gallows maps")
    for group, chinese, section, spelling in ITEMS:
        results = {}
        for gallows in PERMUTATIONS:
            patterns = compiled(spelling, gallows)
            found = []
            for line in lines.values():
                for i in range(len(line) - len(patterns) + 1):
                    if all(p.fullmatch(line[i + j].word) for j, p in enumerate(patterns)):
                        found.append(line[i])
            n, k = len(found), sum(t.I in SECTIONS[section] for t in found)
            p = binomial_tail(k, n, base[section]) if n else 1.0
            hits_by_map[gallows] += p < 0.05 and n > 0
            results[gallows] = (p, k, n)
        shown = lambda g: f"{results[g][1]}/{results[g][2]} {results[g][1] / results[g][2]:4.0%} p {results[g][0]:.3f}" \
            if results[g][2] else "–"
        best = min(PERMUTATIONS, key=lambda g: (results[g][0], -results[g][2]))
        most = max(results.values(), key=lambda r: r[2])[2]
        print(f"  {group:6} {chinese:22} {section:6} current: {shown(GALLOWS):20} best {best}: {shown(best):20} "
              f"most tokens under any map: {most}")
    print(f"\nitems with p < 0.05 in the expected section, of {len(ITEMS)} (chance ≈ {0.05 * len(ITEMS):.1f}):")
    for gallows in sorted(PERMUTATIONS, key=lambda g: -hits_by_map[g]):
        print(f"  k t p f → {' '.join(gallows)}: {hits_by_map[gallows]}" + ("  ← current" if gallows == GALLOWS else ""))


if __name__ == "__main__":
    main()
