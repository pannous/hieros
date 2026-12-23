#!/usr/bin/env python3
"""Does the Voynich word look like a Tibetan-spelled syllable? (user 2026-12-23: test "Tibetan spelling" next to Chinese)
Tibetan writes prefix letters (g d b m ') and superscripts (r l s) before the root, one final from g ng d n b m ' r l s after the
vowel (post-final s/d), one syllable per tsheg. Compared:
- classical Tibetan (probes/data/tibetan.txt, Blue Annals / Milarepa, in Wylie; one unit = one syllable)
- Dunhuang Tibetan-letter Chinese (周季文/謝后芳, 8th–10th c. northwest; 藏文唐宋西北方音.tsv), read over the old texts:
  Chinese written by ear in Tibetan spelling, weighted by real character frequency
- Voynich words (ZL 3b)
1 slot shares (prefix before the root, distinct finals, rank-matched final shares), 2 which Dunhuang final spells each Tang coda,
3 h1 / h2 per letter and unit length in letters, 4 the EVA endings matched by rank to the Dunhuang finals.
usage: PYTHONPATH=. python3 tibetan_spelling.py   (writes tibetan_spelling.out)"""
import re
from collections import Counter
from pathlib import Path

from bath_homophones import TEXTS
from chinese_varieties import CORE, HISTORICAL, readings
from entropy_languages import HAN, body, entropies, latin, tibetan
from homonyms import glyphs
from voynich_corpus import tokens

OLD_TEXTS = ["黃帝內經", "傷寒論", "本草", "西遊記"]  # as freq_candidates.OLD_TEXTS
VOWELS = "aeiouəɨ"
# consonant units, longest first: Wylie digraphs and the Dunhuang IPA letters
CONSONANTS = re.compile(r"tsh|tsʰ|tɕʰ|kh|kʰ|ch|th|tʰ|ph|pʰ|ts|tɕ|dz|dʑ|ng|ny|zh|sh|.", re.S)
PREFIXES = {"g", "d", "b", "m", "'", "ɦ", "r", "l", "s"}  # prefix letters and superscripts (ɦ = 'a-chung in the Dunhuang table)
SUBJOINED = {"y", "j", "r", "l", "w"}  # subscripts: a cluster of root + these has no prefix
PARTICLE_FINAL = re.compile(r"^['ɦ][aeiou]")  # pa'i, baɦi: the genitive / 'a-chung + vowel
EVA_PREFIX = re.compile(r"^(qo|q|o|y)(?=[ktpfcsdlr])")
# the last EVA sign as a written final, neutral to our key: n = iin/in, a vowel sign = open; y is either (a vowel or a nasal)
EVA_FINALS = {"n": "n", "y": "y", "l": "l", "r": "r", "s": "s", "m": "m", "d": "d", "o": "open", "a": "open", "e": "open"}
SHOWN_FINALS = 12
MIN_SHARE = .01
OUT = Path(__file__).with_suffix(".out")


def split(syllable):
    """(onset consonant units, vowel, after the vowel) at the first vowel, the Tibetan way"""
    m = re.search(f"[{VOWELS}]", syllable)
    if not m:
        return CONSONANTS.findall(syllable), "", ""
    return CONSONANTS.findall(syllable[:m.start()]), m.group(), syllable[m.end():]


def has_prefix(onset):
    return len(onset) > 1 and onset[0] in PREFIXES and any(c not in SUBJOINED for c in onset[1:])


def final(after):
    """the written final: open, a particle ('i), or the suffix letter (post-final s/d folded in)"""
    if not after:
        return "open"
    if PARTICLE_FINAL.match(after):
        return "'V"
    units = CONSONANTS.findall(after)
    return units[0] if units else "open"


def eva_ending(word, y_open=False):
    found = EVA_FINALS.get(word[-1], "other")
    return "open" if y_open and found == "y" else found


def shares(counter):
    total = counter.total()
    return sorted(((n / total, k) for k, n in counter.items()), reverse=True)


def rank_distance(a, b):
    """half L1 between two share lists matched by rank (the best one-to-one assignment for this measure)"""
    x, y = [s for s, _ in a], [s for s, _ in b]
    n = max(len(x), len(y))
    x, y = x + [0] * (n - len(x)), y + [0] * (n - len(y))
    return sum(abs(p - q) for p, q in zip(x, y)) / 2


def old_text():
    return "".join("".join(HAN.findall(body(TEXTS[n]))) for n in OLD_TEXTS)


def profile(units):
    """[(onset, vowel, after)] weighted → prefix share, finals"""
    prefixes, finals = Counter(), Counter()
    for unit in units:
        onset, _, after = split(unit)
        prefixes[has_prefix(onset)] += 1
        finals[final(after)] += 1
    return prefixes[True] / prefixes.total(), finals


def lengths(units):
    counts = Counter(len(u) for u in units)
    total = counts.total()
    return sum(k * n for k, n in counts.items()) / total, {k: n / total for k, n in sorted(counts.items()) if n / total >= MIN_SHARE}


def coda(reading):
    m = re.search("(ŋ|n|m|p|t|k)$", reading)
    return f"-{m.group()}" if m else "open"


def format_shares(found, n=SHOWN_FINALS):
    return "  ".join(f"{k} {s:.1%}" for s, k in found[:n])


def main():
    voynich_words = [t.word for t in tokens() if re.fullmatch("[a-z]+", t.word)]
    wylie = "".join(tibetan()).replace("_", " ").split()
    dunhuang = readings(HISTORICAL["Dunhuang, Tibetan letters"])
    text = old_text()
    spelled = [dunhuang[c] for c in text if c in dunhuang]
    lines = [__doc__.split("\n")[0], "",
             f"units: Voynich {len(voynich_words)} words; classical Tibetan {len(wylie)} syllables; Dunhuang {len(spelled)} syllables "
             f"(old-text characters with a Dunhuang reading: {len(spelled) / len(text):.0%} of {len(text)}; table has {len(dunhuang)} characters)", ""]

    eva_prefix = sum(bool(EVA_PREFIX.match(w)) for w in voynich_words) / len(voynich_words)
    eva_finals = shares(Counter(eva_ending(w) for w in voynich_words))
    eva_open = shares(Counter(eva_ending(w, y_open=True) for w in voynich_words))
    tib_prefix, tib_finals = profile(wylie)
    dun_prefix, dun_finals = profile(spelled)
    tib_finals, dun_finals = shares(tib_finals), shares(dun_finals)
    latin_finals = shares(Counter("open" if w[-1] in "aeiouy" else w[-1] for w in "".join(latin()).split()))
    lines += ["1. slots",
              f"  prefix before the root: Voynich (q/qo/o/y + consonant) {eva_prefix:.1%}; classical Tibetan {tib_prefix:.1%}; Dunhuang Chinese {dun_prefix:.1%}",
              f"  distinct finals ≥ {MIN_SHARE:.0%}: Voynich {sum(s >= MIN_SHARE for s, _ in eva_finals)}, Tibetan {sum(s >= MIN_SHARE for s, _ in tib_finals)}, "
              f"Dunhuang {sum(s >= MIN_SHARE for s, _ in dun_finals)}",
              f"  Voynich endings: {format_shares(eva_finals)}",
              f"  Voynich, y open: {format_shares(eva_open)}",
              f"  Tibetan finals:  {format_shares(tib_finals)}",
              f"  Dunhuang finals: {format_shares(dun_finals)}",
              f"  rank-matched distance (half L1): Voynich–Tibetan {rank_distance(eva_finals, tib_finals):.3f}, Voynich–Dunhuang "
              f"{rank_distance(eva_finals, dun_finals):.3f}, Tibetan–Dunhuang {rank_distance(tib_finals, dun_finals):.3f}; with y open: Voynich–Tibetan "
              f"{rank_distance(eva_open, tib_finals):.3f}, Voynich–Dunhuang {rank_distance(eva_open, dun_finals):.3f}",
              f"  control, Latin last letters (vowel = open): {format_shares(latin_finals, 8)}; Latin–Dunhuang {rank_distance(latin_finals, dun_finals):.3f}, "
              f"Latin–Tibetan {rank_distance(latin_finals, tib_finals):.3f}", ""]

    tang = readings(CORE["Tang"])
    cross = {}
    for c in text:
        if c in dunhuang and c in tang:
            cross.setdefault(coda(tang[c]), Counter())[final(split(dunhuang[c])[2])] += 1
    lines.append("2. Dunhuang final by Tang coda (old-text tokens)")
    for k in ("-ŋ", "-n", "-m", "-p", "-t", "-k", "open"):
        if k in cross:
            lines.append(f"  {k:5} {cross[k].total():7}  {format_shares(shares(cross[k]), 6)}")
    r_share = dict((k, s) for s, k in dun_finals)
    lines += [f"  Dunhuang r final {r_share.get('r', 0):.1%}, l {r_share.get('l', 0):.1%}; Voynich -r {dict((k, s) for s, k in eva_finals).get('r', 0):.1%}, "
              f"-l {dict((k, s) for s, k in eva_finals).get('l', 0):.1%}", ""]

    lines.append("3. letters: h1, h2 = h(next | previous) in bits, alphabet size; unit length in letters")
    for name, units, joined in (("Voynich (glyphs)", voynich_words, [g for w in voynich_words for g in list(glyphs(w)) + [" "]]),
                                ("Tibetan (Wylie)", wylie, list(" ".join(wylie))), ("Dunhuang (IPA letters)", spelled, list(" ".join(spelled)))):
        h1, h2, size = entropies(joined)
        mean, dist = lengths(units)
        lines.append(f"  {name:24} h1 {h1:.2f}  h2 {h2:.2f}  alphabet {size:3}  mean length {mean:.2f}  "
                     + " ".join(f"{k}:{v:.0%}" for k, v in dist.items()))
    lines.append("")

    lines.append("4. EVA final signs (y open) matched by rank to the Dunhuang and Tibetan finals (a reading idea, not a test)")
    for (es, e), (ds, d), (ts, tb) in zip(eva_open, dun_finals, tib_finals):
        shown = glyphs(e) if e in EVA_FINALS else ""
        lines.append(f"  {e:5} {shown:4} {es:6.1%}  ↔  Dunhuang {d:5} {ds:6.1%}   Tibetan {tb:5} {ts:6.1%}")
    OUT.write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
