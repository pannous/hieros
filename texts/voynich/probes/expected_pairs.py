"""Which Chinese two-character compounds should show up in the Voynich text, and do they?
Compounds = strongly attracted character pairs in the medical texts (黃帝內經, 傷寒論, 本草).
Each character is spelled with our key from its CORE + Dunhuang sounds (year_spellings.spellings);
a compound is searched as two neighbouring words (A B) and as one written cluster (AB).
Control: random pairs of characters with no attraction, spelled and searched the same way.
--herbs: the rare words instead (user 2026-12-23: frequent words are littered with homonyms): the two-character herb names
and aliases of 本草, searched on the herbal pages and in their first lines (where a page would name its plant);
control: the same first characters with second characters shuffled among the names.
usage: PYTHONPATH=. python3 expected_pairs.py [--herbs] > expected_pairs.out (or herb_names.out)"""
import random
import re
import sys
from collections import Counter
from pathlib import Path

from bath_homophones import TEXTS
from entropy_languages import body
from homonyms import dialects, glyphs
from voynich_corpus import tokens
from year_spellings import spellings

MEDICAL = ["黃帝內經", "傷寒論", "本草"]
MIN_COMPOUND, MIN_ATTRACTION, COMPOUNDS = 15, 8, 80
CONTROLS, SEED = 400, 1
MAX_SPELLINGS = 40  # characters with more spellings than this match almost anything
SHOWN = 30
HERBAL = "H"
BENCAO = Path(__file__).parent / "data" / "bencao.txt"
HERB_NAME = re.compile(r"'''([^']+)'''|一名([^，。、；]+)")
HERB_SHUFFLES = 10


def han(text):
    return [c for c in text if "\u4e00" <= c <= "\u9fff"]


def compounds(text):
    count, pairs, total = Counter(text), Counter(zip(text, text[1:])), len(text)
    scored = [(a + b, n, n / (count[a] * count[b] / total)) for (a, b), n in pairs.items()
              if n >= MIN_COMPOUND and a != b and n / (count[a] * count[b] / total) >= MIN_ATTRACTION]
    return sorted(scored, key=lambda s: -s[1])[:COMPOUNDS], count


def character_spellings(sounds):
    def spell(c):
        out = set()
        for table in sounds.values():
            if table.get(c):
                out |= spellings(table[c], {})
        return out if 0 < len(out) <= MAX_SPELLINGS else set()
    return spell


def herb_names():
    """two-character names and aliases of 本草 (人參, 甘草, 一名 地髓 …)"""
    names = {a or b for a, b in HERB_NAME.findall(BENCAO.read_text())}
    return sorted(n for n in names if len(n) == 2 and len(han(n)) == 2)


class Text:
    def __init__(self, keep=lambda token, first_line: True):
        first = {}
        for t in tokens():
            first.setdefault(t.folio, t.line)
        toks = [t for t in tokens() if keep(t, first[t.folio] == t.line)]
        self.words = [t.word for t in toks]
        self.count = Counter(self.words)
        self.total = len(self.words)
        self.pairs = Counter((self.words[i], self.words[i + 1]) for i in range(len(toks) - 1)
                             if (toks[i].folio, toks[i].line) == (toks[i + 1].folio, toks[i + 1].line))

    def search(self, first, second):
        """(neighbours found, expected, best neighbour pairs, clusters found)"""
        found = {(a, b): n for (a, b), n in self.pairs.items() if a in first and b in second}
        expected = sum(self.count[w] for w in first) * sum(self.count[w] for w in second) / self.total
        bare_second = {w[len(p):] for w in second for p in ("qo", "o") if w.startswith(p)} | second
        clusters = {w: n for w, n in self.count.items()
                    if any(w.startswith(a) and w[len(a):] in bare_second for a in first if len(a) < len(w))}
        return sum(found.values()), expected, sorted(found.items(), key=lambda x: -x[1])[:3], clusters


def shown(word):
    try:
        return f"{word} {glyphs(word)}"
    except StopIteration:
        return word


def run(label, pairs, spell, text):
    rows = []
    for compound in pairs:
        first, second = spell(compound[0]), spell(compound[1])
        if first and second:
            rows.append((compound, *text.search(first, second)))
    observed = sum(r[1] for r in rows)
    expected = sum(r[2] for r in rows)
    with_cluster = sum(bool(r[4]) for r in rows)
    print(f"{label}: {len(rows)} spellable pairs; neighbours {observed} against {expected:.1f} expected "
          f"(×{observed / expected:.2f}); pairs with a written cluster {with_cluster / len(rows):.0%}")
    return rows


def herbs():
    spell = character_spellings(dialects())
    names = herb_names()
    print(f"本草 two-character herb names and aliases: {len(names)}")
    rng = random.Random(SEED)
    texts = {"herbal pages": Text(lambda t, first: t.I == HERBAL), "first lines of herbal pages": Text(lambda t, first: t.I == HERBAL and first)}
    for label, text in texts.items():
        print(f"\n{label}: {text.total} words")
        rows = run("herb names", names, spell, text)
        for k in range(HERB_SHUFFLES if label == "herbal pages" else 3):
            seconds = [n[1] for n in names]
            rng.shuffle(seconds)
            run(f"  shuffled {k + 1}", [n[0] + b for n, b in zip(names, seconds)], spell, text)
        print("  best names:")
        for name, n, expected, best, clusters in sorted(rows, key=lambda r: -(r[1] / max(r[2], .1)))[:SHOWN // 2]:
            if n >= 2 or clusters:
                top_clusters = sorted(clusters.items(), key=lambda x: -x[1])[:3]
                print(f"    {name}  {n} against {expected:.1f}  " + ", ".join(f"{shown(a)} + {shown(b)} {k}" for (a, b), k in best)
                      + ("  | clusters " + ", ".join(f"{shown(w)} {k}" for w, k in top_clusters) if top_clusters else ""))


def main():
    if "--herbs" in sys.argv[1:]:
        return herbs()
    text = Text()
    spell = character_spellings(dialects())
    medical = han("".join(body(TEXTS[name]) for name in MEDICAL))
    found, count = compounds(medical)
    print("Chinese medical compounds (count, attraction):",
          " ".join(f"{c} {n} ×{a:.0f}" for c, n, a in found[:40]), "\n")
    rows = run("compounds", [c for c, _, _ in found], spell, text)
    frequent = [c for c, _ in count.most_common(400)]
    rng = random.Random(SEED)
    controls = {rng.choice(frequent) + rng.choice(frequent) for _ in range(CONTROLS)}
    run("random pairs", sorted(controls), spell, text)
    print("\nbest compounds by neighbour attraction (at least 3 found):")
    for compound, n, expected, best, clusters in sorted(rows, key=lambda r: -(r[1] / max(r[2], .1))):
        if n >= 3:
            top_clusters = sorted(clusters.items(), key=lambda x: -x[1])[:3]
            print(f"  {compound}  {n} against {expected:.1f} (×{n / expected:.1f})  "
                  + ", ".join(f"{shown(a)} + {shown(b)} {k}" for (a, b), k in best)
                  + ("  | clusters " + ", ".join(f"{shown(w)} {k}" for w, k in top_clusters) if top_clusters else ""))


if __name__ == "__main__":
    main()
