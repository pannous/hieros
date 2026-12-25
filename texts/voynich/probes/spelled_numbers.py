#!/usr/bin/env python3
"""User's idea (2026-12-25): low-entropy words as spelled-out numbers (21, 22, 23, 24 …: one stem, changing endings;
German puts the unit first, ein-und-zwanzig). Spelled-out numbers in Latin, Italian, German and English, drawn as
running text (sequential counting, and random numbers with small ones commoner, 1/n), are measured the same way as the
Voynich text and Caesar's Latin: h1, h2 (entropy_languages.entropies), word length, share of distinct words, and how
much the first two letters of a word tell about its last two (start-end dependence; Voynich is nearly independent)."""
import math
import re
import random
from collections import Counter

from entropy_languages import entropies, latin, voynich

SEED, WORDS, TOP_NUMBER, TOP_BIG = 7, 30_000, 100, 9_999
UNITS = {"Latin": "unus duo tres quattuor quinque sex septem octo novem".split(),
         "Italian": "uno due tre quattro cinque sei sette otto nove".split(),
         "German": "eins zwei drei vier fuenf sechs sieben acht neun".split(),
         "English": "one two three four five six seven eight nine".split()}
TEENS = {"Latin": "decem undecim duodecim tredecim quattuordecim quindecim sedecim septendecim duodeviginti "
                  "undeviginti".split(),
         "Italian": "dieci undici dodici tredici quattordici quindici sedici diciassette diciotto diciannove".split(),
         "German": "zehn elf zwoelf dreizehn vierzehn fuenfzehn sechzehn siebzehn achtzehn neunzehn".split(),
         "English": "ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()}
TENS = {"Latin": "viginti triginta quadraginta quinquaginta sexaginta septuaginta octoginta nonaginta".split(),
        "Italian": "venti trenta quaranta cinquanta sessanta settanta ottanta novanta".split(),
        "German": "zwanzig dreissig vierzig fuenfzig sechzig siebzig achtzig neunzig".split(),
        "English": "twenty thirty forty fifty sixty seventy eighty ninety".split()}
HUNDRED = {"Latin": "centum", "Italian": "cento", "German": "hundert", "English": "hundred"}
THOUSAND = {"Italian": ("mille", "mila"), "German": ("tausend", "tausend"), "English": ("thousand", "thousand")}
ONE_PREFIX = {"Italian": "", "German": "ein", "English": "one"}

NUCLEUS = re.compile(r"ae|au|oe|[aeiouy]", re.I)  # diphthongs ae au oe are one syllable, other vowel pairs two
GLIDE_U = re.compile(r"(?<=[qg])u(?=[aeiou])", re.I)  # qu, gu before a vowel: u is not a syllable


def syllables(line):
    out = []
    for word in GLIDE_U.sub("w", line).split():
        nuclei = [m.span() for m in NUCLEUS.finditer(word)]
        cuts = [0]
        for (_, end), (start, _) in zip(nuclei, nuclei[1:]):
            gap = start - end  # consonants between two vowels: one goes to the next syllable, of two the second
            cuts.append(end + max(gap - 1, 0) if gap < 2 else end + gap - 1)
        out += [word[a:b].replace("w", "u") for a, b in zip(cuts, cuts[1:] + [len(word)])]
    return out


SEMITIC = {  # written forms, masculine; Hebrew without niqqud, Arabic without vowel marks
    "Hebrew": {"units": "אחד שניים שלושה ארבעה חמישה שישה שבעה שמונה תשעה".split(),
               "teens": ["עשרה"] + [f"{u} עשר" for u in "אחד שנים שלושה ארבעה חמישה שישה שבעה שמונה תשעה".split()],
               "tens": "עשרים שלושים ארבעים חמישים שישים שבעים שמונים תשעים".split(),
               "hundreds": ["מאה", "מאתיים"] + [f"{u} מאות" for u in "שלוש ארבע חמש שש שבע שמונה תשע".split()],
               "thousands": ["אלף", "אלפיים"] + [f"{u} אלפים" for u in
                                                  "שלושת ארבעת חמשת ששת שבעת שמונת תשעת".split()],
               "unit first": False},
    "Arabic": {"units": "واحد اثنان ثلاثة أربعة خمسة ستة سبعة ثمانية تسعة".split(),
               "teens": ["عشرة", "أحد عشر", "اثنا عشر"] + [f"{u} عشر" for u in
                                                       "ثلاثة أربعة خمسة ستة سبعة ثمانية تسعة".split()],
               "tens": "عشرون ثلاثون أربعون خمسون ستون سبعون ثمانون تسعون".split(),
               "hundreds": "مائة مائتان ثلاثمائة أربعمائة خمسمائة ستمائة سبعمائة ثمانمائة تسعمائة".split(),
               "thousands": ["ألف", "ألفان"] + [f"{u} آلاف" for u in "ثلاثة أربعة خمسة ستة سبعة ثمانية تسعة".split()],
               "unit first": True},
}
LIGATURE_LENGTHS = (6.5, 5.0)
VOWEL_LETTERS = str.maketrans("", "", "יוהא")  # matres lectionis: Hebrew spelled as its consonant skeleton
AND = "ו"
AND_ARABIC = "و"


def spell_semitic(language, n):
    """Hebrew: 21 = עשרים ואחד (tens, and-unit); Arabic: 21 = واحد وعشرون (unit, and-tens, as German); the
    conjunction is written joined to the next word, before the last element (Hebrew) or every later element (Arabic)"""
    table = SEMITIC[language]
    thousands, rest = divmod(n, 1000)
    hundreds, rest = divmod(rest, 100)
    pieces = [table["thousands"][thousands - 1]] if thousands else []
    pieces += [table["hundreds"][hundreds - 1]] if hundreds else []
    if rest:
        tens, unit = divmod(rest, 10)
        if rest < 10:
            pieces.append(table["units"][unit - 1])
        elif rest < 20:
            pieces.append(table["teens"][unit])
        elif not unit:
            pieces.append(table["tens"][tens - 2])
        else:
            pair = [table["units"][unit - 1], table["tens"][tens - 2]]
            pieces += pair if table["unit first"] else pair[::-1]
    if language == "Hebrew":
        return " ".join(pieces[:-1] + [AND + pieces[-1]] if len(pieces) > 1 else pieces)
    return " ".join(pieces[:1] + [AND_ARABIC + p for p in pieces[1:]])


VOYNICH_WORD_LENGTH = 5.0


def respaced(chars, rng):
    """user: the attachment of syllables to words is somewhat random; the number boundaries are dropped and a space
    falls after any sign with the chance that gives the Voynich word length"""
    stream = [c for c in chars if c != " "]
    chance = 1 / VOYNICH_WORD_LENGTH
    return [x for c in stream for x in ((c, " ") if rng.random() < chance else (c,))]


ONSET = re.compile(r"^([^aeiouy]*)(.*)$", re.I)


def syllable_signs(text, halves=False, signs={}):
    """one sign per syllable (user: whole number words written short), or with halves=True one sign for the onset and
    one for the rest of the syllable; the same piece always gets the same sign"""
    def pieces(word):
        for syllable in syllables(word.lower()):
            yield from (p for p in ONSET.match(syllable).groups() if p) if halves else (syllable,)
    return list(" ".join("".join(signs.setdefault((halves, p), chr(0x4E00 + len(signs))) for p in pieces(word))
                         for word in text.split()))


def ligatures(words, target_length, bound=False):
    """Merge the commonest adjacent sign pair into one new sign until words average target_length signs
    (night shift: a compact writing of long number words, like scribal ligatures); bound=True merges instead the
    pair most bound together (count against the counts of its two signs), among pairs seen at least 1 % of words."""
    words = [list(w) for w in words]
    while sum(map(len, words)) / len(words) > target_length:
        pairs = Counter((a, b) for w in words for a, b in zip(w, w[1:]))
        signs = Counter(x for w in words for x in w)
        frequent = [p for p, c in pairs.items() if c >= len(words) / 100] or list(pairs)
        a, b = (max(frequent, key=lambda p: pairs[p] / (signs[p[0]] * signs[p[1]])) if bound
                else pairs.most_common(1)[0][0])
        merged = a + b
        for w in words:
            i = 0
            while i < len(w) - 1:
                if w[i] == a and w[i + 1] == b:
                    w[i:i + 2] = [merged]
                i += 1
    return words


def signs_as_text(words, signs={}):
    return list(" ".join("".join(signs.setdefault(g, chr(0x4E00 + len(signs))) for g in w) for w in words))


def spell(language, n):
    """the number as it is written: Latin as two words (viginti unus), the others as one word"""
    if n == TOP_NUMBER:
        return HUNDRED[language]
    if n < 10:
        return UNITS[language][n - 1]
    if n < 20:
        return TEENS[language][n - 10]
    tens, unit = TENS[language][n // 10 - 2], n % 10
    if not unit:
        return tens
    if language == "Latin":
        return f"duode{TENS['Latin'][n // 10 - 1]}" if unit == 8 and n < 90 else \
            f"unde{TENS['Latin'][n // 10 - 1]}" if unit == 9 and n < 90 else f"{tens} {UNITS['Latin'][unit - 1]}"
    if language == "German":
        return f"{'ein' if unit == 1 else UNITS['German'][unit - 1]}und{tens}"
    if language == "Italian":
        return (tens[:-1] if unit in (1, 8) else tens) + UNITS["Italian"][unit - 1]
    return tens + UNITS["English"][unit - 1]


def spell_big(language, n, split=None):
    """numbers up to 9,999 written as one word (Italian, German, English run together); split="big" puts a space
    after the thousands and hundreds, split="all" also between tens and units (user: cut where numbers are added)"""
    thousands, rest = divmod(n, 1000)
    hundreds, rest = divmod(rest, 100)
    pieces = []
    if thousands:
        one, many = THOUSAND[language]
        pieces.append(one if thousands == 1 and language == "Italian" else
                      (ONE_PREFIX[language] if thousands == 1 else spell(language, thousands)) + many)
    if hundreds:
        pieces.append((ONE_PREFIX[language] if hundreds == 1 else spell(language, hundreds)) + HUNDRED[language])
    if rest:
        pieces += units_and_tens(language, rest) if split == "all" else [spell(language, rest)]
    return (" " if split else "").join(pieces)


def units_and_tens(language, rest):
    tens, unit = divmod(rest, 10)
    if rest < 20 or not unit:
        return [spell(language, rest)]
    if language == "German":
        return ["ein" if unit == 1 else UNITS["German"][unit - 1], "und" + TENS["German"][tens - 2]]
    return [spell(language, rest)[:-len(UNITS[language][unit - 1])], UNITS[language][unit - 1]]


def dependence(words):
    """mutual information between the first two and the last two letters of words of 4+ letters, over H(end)"""
    pairs = Counter((w[:2], w[-2:]) for w in words if len(w) >= 4)
    n = sum(pairs.values())
    first, last = Counter(), Counter()
    for (a, b), c in pairs.items():
        first[a] += c
        last[b] += c
    mi = sum(c / n * math.log2(c * n / (first[a] * last[b])) for (a, b), c in pairs.items())
    h_last = -sum(c / n * math.log2(c / n) for c in last.values())
    return mi / h_last


def row(title, chars):
    words = "".join(chars).split()
    h1, h2, _ = entropies(chars)
    print(f"{title:38} signs {len(set(chars)) - 1:4}  h1 {h1:.2f}  h2 {h2:.2f}  word length {sum(map(len, words)) / len(words):4.1f}  "
          f"distinct words {len(set(words)) / len(words):5.1%}  start-end dependence {dependence(words):.2f}")


def main():
    rng = random.Random(SEED)
    numbers = range(1, TOP_NUMBER + 1)
    weights = [1 / n for n in numbers]
    row("Voynich EVA", voynich())
    row("Latin, Caesar", latin())
    for language in UNITS:
        counting = " ".join(spell(language, numbers[i % TOP_NUMBER]) for i in range(WORDS // 2))
        drawn = " ".join(spell(language, n) for n in rng.choices(numbers, weights, k=WORDS // 2))
        row(f"{language} numbers, counting 1-100", list(counting))
        row(f"{language} numbers, random (1/n)", list(drawn))
    big = range(1, TOP_BIG + 1)
    for language in THOUSAND:
        drawn = " ".join(spell_big(language, n) for n in rng.choices(big, [1 / n for n in big], k=WORDS))
        uniform = " ".join(spell_big(language, n) for n in rng.choices(big, k=WORDS // 3))
        row(f"{language} 1-9999 as one word, 1/n", list(drawn))
        row(f"{language} 1-9999 as one word, even", list(uniform))
        for split in ("big", "all"):
            cut = " ".join(spell_big(language, n, split) for n in rng.choices(big, [1 / n for n in big], k=WORDS))
            row(f"{language} 1-9999 cut ({split}), 1/n", list(cut))
        row(f"{language} 1-9999 one sign per syllable, 1/n", syllable_signs(drawn))
        row(f"{language} 1-9999 onset + rest signs, 1/n", syllable_signs(drawn, halves=True))
        row(f"{language} 1-9999 per syllable, random spaces", respaced(syllable_signs(drawn), rng))
        row(f"{language} 1-9999 onset + rest, random spaces", respaced(syllable_signs(drawn, halves=True), rng))
    for language in SEMITIC:
        spelled = [spell_semitic(language, n) for n in rng.choices(big, [1 / n for n in big], k=WORDS // 2)]
        drawn = " ".join(spelled)
        row(f"{language} 1-9999 in its script, 1/n", list(drawn))
        whole = [w.replace(" ", "") for w in spelled]
        row(f"{language} 1-9999, one word per number", list(" ".join(whole)))
        if language == "Hebrew":
            skeleton = [w.translate(VOWEL_LETTERS) for w in whole]
            row("Hebrew 1-9999, one word, no vowel letters", list(" ".join(skeleton)))
            for length in LIGATURE_LENGTHS:
                row(f"Hebrew skeleton, ligatures to {length} signs", signs_as_text(ligatures(skeleton, length)))
        row(f"{language} 1-9999, random spaces", respaced(list(drawn), rng))
    row("Latin prose, one sign per syllable", syllable_signs("".join(latin())))
    row("Latin prose, onset + rest signs", syllable_signs("".join(latin()), halves=True))
    row("Latin prose, per syllable, random spaces", respaced(syllable_signs("".join(latin())), rng))
    row("Latin prose letters, random spaces", respaced(latin(), rng))


if __name__ == "__main__":
    main()
