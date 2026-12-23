#!/usr/bin/env python3
"""Are the Voynich endings (y m r l s iin dy …) tone marks rather than codas? (user 2026-12-23: test "endings = tone marks")
Three outcome measures, Voynich syllables against six old varieties reading the old texts (token weights):
(a) shares: the sorted share profile of the endings against the sorted profile of each variety's tones and of its codas
    (sorting both sides is the best assignment when the mapping is unknown); half L1 distance, 0 = identical
(b) onset dependence: how much of the ending the onset predicts (uncertainty coefficient I(onset; ending) / H(ending)),
    against the same for tone and for coda in each variety (thousands of tokens over few cells: no bias correction needed)
(c) vowel dependence, the discriminator: codas depend strongly on the vowel, tones weakly; which one do the endings follow?
usage: PYTHONPATH=. python3 tone_endings.py   (writes tone_endings.out)"""
import math
import re
from collections import Counter
from pathlib import Path

from chinese_varieties import tones
from freq_candidates import VARIETIES, VARIETY_NAMES, setup
from homonyms import glyphs
from read_aloud import is_foreign, syllable_split
from sound_similarity import theirs
from voynich_corpus import tokens

OLD_VARIETIES = "NWTCKn"  # Old Mandarin left out: it lost the stop endings and its table has no tones
ENDINGS = ["iin", "in", "dy", "y", "m", "r", "l", "s", "d"]  # last sign(s) of a Voynich syllable; a vowel-final syllable is "open"
ONSETS = ["ckh", "cth", "cph", "cfh", "ch", "sh", "k", "t", "p", "f", "d", "l", "r", "s", "y"]  # first sign; none = vowel onset
VOWEL_SIGNS = re.compile(r"[aeo]+|i+")
THEIR_ONSET_GROUPS = {"velar": "k kh g ŋ h x", "affricate": "ts tsh dz c ch ɟ tɕ tɕh dʑ ʈʂ", "sibilant": "s z ʂ ɕ ʃ ʒ",
                      "dental": "t th d ɖ", "nasal": "n m ɲ ȵ ɱ", "l": "l", "r": "r ʐ ɻ", "labial": "p ph b f v bh"}
THEIR_VOWELS = {"a": "aɑæɐʌ", "e": "əɨɤeɛ", "i": "iy", "o": "oɔuʊ"}
EXAMPLES = 3
OUT = Path(__file__).with_suffix(".out")


def entropy(counts):
    total = counts.total()
    return -sum(n / total * math.log2(n / total) for n in counts.values() if n)


def uncertainty(pairs):
    """I(X; Y) / H(Y) for weighted (x, y) pairs: the share of y that x predicts"""
    joint, xs, ys = Counter(), Counter(), Counter()
    for (x, y), w in pairs.items():
        joint[x, y] += w
        xs[x] += w
        ys[y] += w
    h_y = entropy(ys)
    return (entropy(xs) + h_y - entropy(joint)) / h_y if h_y else 0


def eva_parts(syllable):
    """(onset, vowel, ending) of one EVA syllable"""
    onset = next((o for o in ONSETS if syllable.startswith(o)), "none")
    rest = syllable[len(onset):] if onset != "none" else syllable
    ending = next((e for e in ENDINGS if rest.endswith(e)), "open")
    vowel = "".join(VOWEL_SIGNS.findall(rest.removesuffix(ending) if ending != "open" else rest)) or "none"
    return onset, vowel, ending


def voynich():
    """[(onset, vowel, ending)] over every syllable of the running text, prefixes left out"""
    found = Counter()
    for t in tokens():
        if not re.fullmatch("[a-z]+", t.word) or is_foreign(t.word):
            continue
        for eva, sound in syllable_split(t.word):
            if not sound.startswith("(") and eva not in ("o", "qo"):
                found[eva_parts(eva)] += 1
    return found


def their_parts(reading, stopped, tone):
    onset, _, nucleus, coda = theirs(reading)
    group = next((g for g, members in THEIR_ONSET_GROUPS.items() if onset in members.split()), "none")
    vowel = next((g for ch in nucleus for g, members in THEIR_VOWELS.items() if ch in members), "none")
    return group, vowel, "stop" if stopped else (coda or "open"), tone + ("入" if stopped else "")


def variety(v, sounds, old):
    toned = tones(VARIETIES[v])
    return Counter({their_parts(*sounds[c][v], toned[c]): n for c, n in old.items() if v in sounds.get(c, {}) and c in toned})


def shares(counts):
    total = counts.total()
    return sorted((n / total for n in counts.values()), reverse=True)


def distance(a, b):
    width = max(len(a), len(b))
    a, b = a + [0] * (width - len(a)), b + [0] * (width - len(b))
    return sum(abs(x - y) for x, y in zip(a, b)) / 2


def project(counts, x, y):
    out = Counter()
    for parts, n in counts.items():
        out[parts[x], parts[y]] += n
    return out


def main():
    _, sounds, _, _, _, old = setup()
    ours = voynich()
    endings = Counter()
    for (_, _, e), n in ours.items():
        endings[e] += n
    lines = [__doc__.split("\n")[0], "varieties: " + ", ".join(f"{v} {VARIETY_NAMES[v]}" for v in OLD_VARIETIES), "",
             "Voynich endings (share of syllables): " + "  ".join(f"{e} {n / endings.total():.1%}" for e, n in endings.most_common()), ""]
    example_words = Counter(t.word for t in tokens())
    for e, _ in endings.most_common(6):
        sample = [w for w, _ in example_words.most_common() if re.fullmatch("[a-z]+", w) and eva_parts(syllable_split(w)[-1][0])[2] == e][:EXAMPLES]
        lines.append(f"  -{e}: " + ", ".join(f"{w} {glyphs(w)}" for w in sample))
    our_profile = shares(endings)
    onset_ending = uncertainty(project(ours, 0, 2))
    vowel_ending = uncertainty(project(ours, 1, 2))
    lines += ["", f"{'':26}{'(a) distance to sorted shares':>32}   {'(b) onset predicts':>24}   {'(c) vowel predicts':>24}",
              f"{'':26}{'tones':>16}{'codas':>16}   {'tone':>12}{'coda':>12}   {'tone':>12}{'coda':>12}",
              f"{'Voynich endings':26}{'':>32}   {onset_ending:24.3f}   {vowel_ending:24.3f}"]
    for v in OLD_VARIETIES:
        theirs_counts = variety(v, sounds, old)
        tone_shares = Counter()
        coda_shares = Counter()
        for parts, n in theirs_counts.items():
            tone_shares[parts[3]] += n
            coda_shares[parts[2]] += n
        cells = [distance(our_profile, shares(tone_shares)), distance(our_profile, shares(coda_shares)),
                 uncertainty(project(theirs_counts, 0, 3)), uncertainty(project(theirs_counts, 0, 2)),
                 uncertainty(project(theirs_counts, 1, 3)), uncertainty(project(theirs_counts, 1, 2))]
        lines.append(f"{VARIETY_NAMES[v]:26}{cells[0]:16.3f}{cells[1]:16.3f}   {cells[2]:12.3f}{cells[3]:12.3f}   {cells[4]:12.3f}{cells[5]:12.3f}"
                     f"   ({len(tone_shares)} tones, {len(coda_shares)} codas)")
    OUT.write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
