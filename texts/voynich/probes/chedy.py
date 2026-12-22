#!/usr/bin/env python3
"""chedy / shedy = tsʰeŋ, seŋ (清 正 / 生 星 …)? (user 2026-12-22: "chedy ≈ seŋ / qing, a very nice real hypothesis")
1  loss    which vowels lose a following -ŋ at Dunhuang, among the Uyghurs and in Voynich A (against B)
2  share   how frequent such syllables are in Chinese texts, against chedy + shedy
3  bridge  which A words and endings stand among the same neighbours as B chedy / -edy? Controls: shared words, shuffled partners
4  baths   words most enriched on the bath pages against other B pages of the same hand
5  profile which Chinese syllable behaves like chedy (share, spread over pages, own repetition, variety of neighbours)
usage: PYTHONPATH=. python3 chedy.py"""
import math
import re
from collections import Counter, defaultdict

import numpy as np

from chinese_varieties import CORE, readings
from dialect_statistics import MEDICAL
from dunhuang_labels import dunhuang
from entropy_languages import CHINESE, han
from silk_road_scripts import FILES, TIBETAN, UYGHUR, FOLDER, HAN
from voynich_corpus import tokens

TEXTS = {"黃帝內經": MEDICAL, "傷寒論": "shanghan.txt", "本草": "bencao.txt", "西遊記": CHINESE["西遊記"], "紅樓夢": CHINESE["紅樓夢"]}
TEXT_SIZE = 200_000
RIME_VOWEL = [("a", "aɑɐ"), ("e", "eɛæəiɨ"), ("o/u", "oɔuʌɤɯʊ")]
ENDINGS = {"e": ("(?:e|ee)dy", "e+y"), "o": ("e?ody", "e?oy"), "a": ("ady", "ay")}
CONTEXT_WORDS, MIN_COUNT = 150, 25
BATH, SAME_HAND = ("B", "2"), {("H", "2"), ("T", "2"), ("C", "2")}
PAGE = 200  # syllables per 'page' of the Chinese texts
WORD = re.compile("[a-z]+")


def spelled_finals(script):
    """character, final as written, for every attested spelling"""
    for line in (FOLDER / FILES[script]).read_text().splitlines():
        cells = line.split("\t")
        if len(cells) > 3 and line[0] not in "/@":
            for c in re.findall(rf"([{HAN}])\{{", cells[3]):
                yield c, cells[1]


def loss():
    tang = readings(CORE["Tang"])
    vowel = lambda s: next((n for n, letters in RIME_VOWEL if (v := re.findall(r"[aɑɐeɛæəiɨoɔuʌɤɯʊ]", s)) and v[-1] in letters), None)
    print("1  -ŋ kept after the main vowel of the Tang reading")
    for script in (TIBETAN, UYGHUR):
        found = defaultdict(Counter)
        for c, final in spelled_finals(script):
            if tang.get(c, "").endswith("ŋ"):
                found[vowel(tang[c])][bool(re.search("[ŋ]|n[kgq]", final))] += 1
        print(f"   {script:16}", {v: f"{n[True] / sum(n.values()):.0%} of {sum(n.values())}" for v, n in found.items()})
    words = {l: [t.word for t in tokens() if t.L == l and WORD.fullmatch(t.word)] for l in "AB"}
    for language, w in words.items():
        print(f"   Voynich {language}, -V+dy / (-V+dy or -V+y):", end=" ")
        for v, (closed, open_) in ENDINGS.items():
            a, b = (sum(bool(re.fullmatch(f".*(?<!e){p}", x)) for x in w) for p in (closed, open_))
            print(f"{v} {a / max(a + b, 1):.0%} of {a + b}", end="  ")
        print()
    return words


def share(words, known):
    print("2  share of syllables: affricate + eŋ (清 正), fricative + eŋ (生 星), k + eŋ (經 輕, 'qing' today); commonest characters")
    for name, file in TEXTS.items():
        text = [c for c in han(file)[:TEXT_SIZE] if c in known]
        kinds = Counter(k for c in text if (k := eng(known[c])))
        common = Counter(c for c in text if eng(known[c])).most_common(12)
        print(f"   {name:6}", {k: f"{n / len(text):.1%}" for k, n in kinds.items()}, "".join(c for c, _ in common))
    for language, w in words.items():
        print(f"   Voynich {language}: -chedy {sum(x.endswith('chedy') for x in w) / len(w):.1%}  -shedy {sum(x.endswith('shedy') for x in w) / len(w):.1%} of words")


def eng(parts):
    initial, final = parts[0].lstrip("ɦ"), parts[1]
    if not re.fullmatch(r"[jw]?[ei]̥?ŋ", final) or not initial:
        return None
    return ("affricate" if initial[:2] in ("ts", "dz", "tɕ", "dʑ") else "fricative" if initial[0] in "szɕʑ"
            else "k" if initial[0] in "kg" else None)


def neighbours(language, frame):
    """word → vector of its left and right neighbours among the frame words"""
    lines = defaultdict(list)
    for t in tokens():
        if t.L == language and t.locus == "P":
            lines[t.folio, t.line].append(t.word)
    index = {w: i for i, w in enumerate(frame)}
    vectors, count = defaultdict(lambda: np.zeros(2 * len(frame))), Counter()
    for line in lines.values():
        count.update(line)
        for a, b in zip(line, line[1:]):
            if b in index:
                vectors[a][index[b]] += 1
            if a in index:
                vectors[b][len(frame) + index[a]] += 1
    total = sum(vectors.values())
    total = (total + 1) / (total + 1).sum()
    return {w: np.sqrt(v / v.sum()) - np.sqrt(total) for w, v in vectors.items() if count[w] >= MIN_COUNT and v.sum() > 0}


def bridge(words):
    a, b = (Counter(words[l]) for l in "AB")
    frame = [w for w, _ in sorted(((w, min(a[w] / sum(a.values()), b[w] / sum(b.values()))) for w in a if w in b), key=lambda x: -x[1])[:CONTEXT_WORDS]]
    in_a, in_b = neighbours("A", frame), neighbours("B", frame)
    cosine = lambda x, y: x @ y / np.linalg.norm(x) / np.linalg.norm(y)
    ranked = lambda w: sorted(in_a, key=lambda x: -cosine(in_a[x], in_b[w]))
    shared = [w for w in in_b if w in in_a]
    ranks = [ranked(w).index(w) + 1 for w in shared]
    print(f"3  A words ranked by neighbours shared with a B word ({len(in_a)} candidates); control: the same word is found at "
          f"median rank {np.median(ranks):.0f}, first {np.mean(np.array(ranks) == 1):.0%}")
    for w in ("chedy", "shedy", "qokeedy", "qokedy", "otedy"):
        if w in in_b:
            order = ranked(w)
            print(f"   B {w:8} ~ A {' '.join(f'{x} {cosine(in_a[x], in_b[w]):.2f}' for x in order[:8])}   | chey {order.index('chey') + 1}, chy {order.index('chy') + 1}, "
                  f"shey {order.index('shey') + 1}, chol {order.index('chol') + 1}")


    family(in_a, in_b, cosine)


ENDS = ("y", "ey", "eey", "ol", "eol", "al", "or", "eor", "ody", "eody", "aiin", "ain", "edy", "eedy")


def family(in_a, in_b, cosine):
    """same stem, other ending: which ending in one language has the neighbours of a given ending in the other?"""
    rng = np.random.default_rng(1)
    for source, target, name, endings in ((in_b, in_a, "B → A", ("edy", "eedy", "eol", "ol", "ey", "y")), (in_a, in_b, "A → B", ("eol", "ol", "y", "ey"))):
        print(f"   {name}: same stem, other ending; mean percentile among all words (shuffled partners, p), number of pairs")
        for ending in endings:
            stems = {w: w[:-len(ending)] for w in source if re.fullmatch(f".*[^eo]{ending}", w)}
            cells = []
            for end in ENDS:
                pairs = [(w, stem + end) for w, stem in stems.items() if stem + end in target]
                if len(pairs) < 5:
                    continue
                scores = np.array([[cosine(v, source[w]) for v in target.values()] for w, _ in pairs])
                rank = (scores[:, :, None] > scores[:, None, :]).mean(axis=2)
                partners = np.array([list(target).index(x) for _, x in pairs])
                rows = np.arange(len(pairs))
                real = rank[rows, partners].mean()
                mixed = np.array([rank[rows, rng.permutation(partners)].mean() for _ in range(5000)])
                cells.append((real - mixed.mean(), f"-{end} {real:.0%} ({mixed.mean():.0%}, p {(mixed >= real).mean():.3f}) n{len(pairs)}"))
            print(f"     -{ending:5}", " | ".join(c for _, c in sorted(cells, reverse=True)[:5]))
    for stem in ("ch", "sh", "qok", "ok", "qot", "ot"):
        for l in "AB":
            w = [t.word for t in tokens() if t.L == l and re.fullmatch(stem + "(?:" + "|".join(ENDS) + ")", t.word)]
            c = Counter(x[len(stem):] for x in w)
            print(f"   {l} {stem:4}", "  ".join(f"-{e} {c[e] / len(w):.0%}" for e in ENDS if c[e] / len(w) >= .02))


def varieties(known):
    """how the characters with sibilant + eŋ at Dunhuang are read in each dialect"""
    text = [c for c in han(MEDICAL)[:TEXT_SIZE] if c in known and eng(known[c]) in ("affricate", "fricative")]
    print("2b the same characters (sibilant + eŋ at Dunhuang) in the 黃帝內經, read by dialect")
    for name, columns in CORE.items():
        sounds = readings(columns)
        c = Counter(sounds[x] for x in text if x in sounds)
        print(f"   {name:22} {len(c):2} syllables:", "  ".join(f"{s} {n / c.total():.0%}" for s, n in c.most_common(8)))


def baths():
    bath, rest = Counter(), Counter()
    for t in tokens():
        if t.L == "B" and WORD.fullmatch(t.word):
            if (t.I, t.H) == BATH:
                bath[t.word] += 1
            elif (t.I, t.H) in SAME_HAND:
                rest[t.word] += 1
    n, m = sum(bath.values()), sum(rest.values())
    ratio = {w: (bath[w] + .5) / n / ((rest[w] + .5) / m) for w in bath if bath[w] >= 40}
    order = sorted(ratio, key=lambda w: -ratio[w])
    print(f"4  bath pages against other pages of hand 2 ({n}, {m} words), {len(order)} common words:")
    print("   " + "  ".join(f"{w} ×{ratio[w]:.1f} ({bath[w]})" for w in order[:16]))
    print("   " + "  ".join(f"{w} rank {order.index(w) + 1} ×{ratio[w]:.1f}" for w in ("shedy", "chedy", "shey", "chey") if w in ratio))
    before, after = Counter(), Counter()
    lines = defaultdict(list)
    for t in tokens():
        if (t.I, t.H) == BATH and t.locus == "P":
            lines[t.folio, t.line].append(t.word)
    for line in lines.values():
        for a, b in zip(line, line[1:]):
            before[a] += b == "shedy"
            after[b] += a == "shedy"
    print("   before shedy:", before.most_common(9), " after:", after.most_common(9))


def profile(units, pages):
    """per common unit: share, share of pages with it relative to chance, own repetition, variety of right and left neighbours"""
    count, n = Counter(units), len(units)
    on_pages = Counter(u for page in pages for u in set(page))
    repeat = Counter(a for a, b in zip(units, units[1:]) if a == b)
    right, left = defaultdict(Counter), defaultdict(Counter)
    for a, b in zip(units, units[1:]):
        right[a][b] += 1
        left[b][a] += 1
    entropy = lambda c: -sum(x / c.total() * math.log2(x / c.total()) for x in c.values())
    out = {}
    for u, c in count.items():
        if c >= 60:
            expected = sum(1 - (1 - c / n) ** len(page) for page in pages)
            out[u] = [math.log(c / n), on_pages[u] / expected, math.log((repeat[u] + .5) / (c * c / n + .5)),
                      entropy(right[u]) / math.log2(c), entropy(left[u]) / math.log2(c)]
    return out


def profiles(known):
    lines, pages = [], defaultdict(list)
    for t in tokens():
        if t.L == "B" and t.locus == "P" and WORD.fullmatch(t.word):
            lines.append(t.word)
            pages[t.folio].append(t.word)
    voynich = profile(lines, list(pages.values()))
    for name in ("黃帝內經", "本草", "西遊記"):
        text = [known[c][0].lstrip("ɦ").rstrip("ʰ") + known[c][1].replace("̥", "") for c in han(TEXTS[name]) if c in known][:len(lines)]
        chinese = profile(text, [text[i:i + PAGE] for i in range(0, len(text), PAGE)])
        spread = np.std(list(chinese.values()), axis=0)
        for w in ("chedy", "shedy"):
            order = sorted(chinese, key=lambda s: np.linalg.norm((np.array(chinese[s]) - voynich[w]) / spread))
            places = {s: order.index(s) + 1 for s in order if re.fullmatch(r"(s|z|ts|dz|tɕ|dʑ|ɕ|ʑ|k)[jw]?[ei]ŋ", s)}
            print(f"5  {name} {w}: nearest of {len(order)}: {' '.join(order[:8])}; -eŋ syllables at {places}")


def main():
    known, _ = dunhuang()
    words = loss()
    share(words, known)
    varieties(known)
    bridge(words)
    baths()
    profiles(known)


if __name__ == "__main__":
    main()
