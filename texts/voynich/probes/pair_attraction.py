"""Do neighbouring words follow their frequencies (observed/expected ≈ 1)?
Random frequent pairs in the Voynich (prefixes stripped) against the five Chinese texts, plus known compounds."""
import math
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from voynich_corpus import stem, tokens
from bath_homophones import TEXTS
from entropy_languages import body
from homonyms import dialects, heard

MIN_EXPECTED, SAMPLE, SEED = 5, 300, 1
COMPOUNDS = ["青龍", "白虎", "朱雀", "玄武", "北風", "東風", "南風", "西風"]
TOP_PAIRS, MIN_PAIR = 45, 6
BY_SOUND = ["西遊記", "紅樓夢", "黃帝內經"]
LISTENERS = ["Dunhuang", "Cantonese"]
STIRS, BOUND_LEAST, BOUND_Z, SHOWN_BOUND = 200, 5, 4, 25
OPENING = re.compile(r"qo|ch|sh|.")
ENDING = re.compile(r"(e*d?y|a?i*[nrlm]|o[lr]?|s|.)$")
SAME_LETTER = ((r"^q?o(?=[kt])", "o"), ("t", "k"), ("sh", "ch"), ("e+", "e"), ("i+", "i"))  # loosely: spellings that share their neighbours count as one
CONTROL_TEXTS, CONTROL_PAGE, CONTROL_LINE = ("黃帝內經", "傷寒論", "本草"), 180, 9  # characters on a page and in a line
CONTROL_SECTION = 20  # pages
SPELLINGS = (1, 2, 3, 4, 6, 8, 12)  # so many spellings of every unit, the n-th used 1/n as often as the first
FREEDOM_DEALS = 60
FREEDOM_OUT = Path(__file__).with_name("pair_attraction_freedom.out")  # written by --freedom
BEYOND_OUT = Path(__file__).with_name("pair_attraction_beyond_rules.out")  # written by --beyond-rules


def ratios(units, pairs, min_count):
    count, total = Counter(units), len(units)
    frequent = [u for u, n in count.items() if n >= min_count]
    rng, out = random.Random(SEED), []
    for _ in range(100 * SAMPLE):
        a, b = rng.sample(frequent, 2)
        expected = count[a] * count[b] / total
        if expected >= MIN_EXPECTED:
            out.append(pairs[a, b] / expected)
        if len(out) >= SAMPLE:
            break
    return sorted(out), count, total


def summary(label, r):
    n = len(r)
    print(f"{label:6} pairs {n:3}  median {r[n // 2]:.2f}  within ±10 % {sum(.9 <= x <= 1.1 for x in r) / n:4.0%}"
          f"  below half {sum(x < .5 for x in r) / n:4.0%}  above double {sum(x > 2 for x in r) / n:4.0%}")


def voynich():
    toks = list(tokens())
    for label, form in [("Voynich raw EVA", lambda w: w), ("Voynich prefixes stripped", stem)]:
        words = [form(t.word) for t in toks]
        pairs = Counter((words[i], words[i + 1]) for i in range(len(toks) - 1)
                        if (toks[i].folio, toks[i].line) == (toks[i + 1].folio, toks[i + 1].line))
        r, _, _ = ratios(words, pairs, 50)
        summary(label, r)


def chinese():
    for name, file in TEXTS.items():
        text = [c for c in body(file) if "\u4e00" <= c <= "\u9fff"]
        r, count, total = ratios(text, Counter(zip(text, text[1:])), len(text) // 2000)
        summary(name, r)
        pairs = Counter(zip(text, text[1:]))
        print("        " + "  ".join(f"{a}{b} {pairs[a, b]} vs {count[a] * count[b] / total:.2f}"
                                    for a, b in COMPOUNDS if count[a] and count[b]))


def written_by_sound():
    """The same texts with every character replaced by its sound as a European ear hears it: homophones merge."""
    sounds = dialects()
    for name in BY_SOUND:
        text = [c for c in body(TEXTS[name]) if "\u4e00" <= c <= "\u9fff"]
        for listener in LISTENERS:
            heard_text = [heard(sounds[listener][c]) for c in text if sounds[listener].get(c)]
            r, _, _ = ratios(heard_text, Counter(zip(heard_text, heard_text[1:])), len(heard_text) // 2000)
            summary(f"{name} by ear, {listener}", r)


def most_attracted():
    """the Voynich's own compounds: neighbour pairs far above their frequencies, and how often they are written as one word"""
    toks = list(tokens())
    words = [t.word for t in toks]
    count, total = Counter(words), len(words)
    same_line = [i for i in range(total - 1) if (toks[i].folio, toks[i].line) == (toks[i + 1].folio, toks[i + 1].line)]
    pairs = Counter((words[i], words[i + 1]) for i in same_line)
    sections = {}
    for i in same_line:
        sections.setdefault((words[i], words[i + 1]), Counter())[toks[i].I] += 1
    rows = sorted(((a, b, n, n * total / (count[a] * count[b])) for (a, b), n in pairs.items() if n >= MIN_PAIR and a != b),
                  key=lambda r: -r[3])
    print(f"\nmost attracted Voynich pairs (at least {MIN_PAIR}×), with the same letters written as one word")
    for a, b, n, ratio in rows[:TOP_PAIRS]:
        print(f"  {a:9} {b:9} {n:3} ×{ratio:5.1f}   one word {a + b}: {count[a + b]:3}   {dict(sections[a, b].most_common(3))}")


def loose(word):
    for pattern, sign in SAME_LETTER:
        word = re.sub(pattern, sign, word)
    return word


def joints_beyond(joints, rng, deals_wanted=STIRS):
    """joints (first word, second word, group): the first words are dealt again inside a group. Pairs far above that, and how many such pairs chance gives"""
    groups = defaultdict(list)
    for a, b, group in joints:
        groups[group].append((a, b))
    found = Counter((a, b) for a, b, _ in joints)
    sums, squares, deals = Counter(), Counter(), []
    for _ in range(deals_wanted):
        dealt = Counter()
        for rows in groups.values():
            firsts = [a for a, _ in rows]
            rng.shuffle(firsts)
            dealt.update(zip(firsts, (b for _, b in rows)))
        deals.append(dealt)
        for pair, n in dealt.items():
            sums[pair] += n
            squares[pair] += n * n

    def z(pair, n):
        mean = sums[pair] / deals_wanted
        return (n - mean) / max(squares[pair] / deals_wanted - mean * mean, 1 / deals_wanted) ** .5

    def bound(counts):
        return [(z(pair, n), pair, n, sums[pair] / deals_wanted) for pair, n in counts.items() if n >= BOUND_LEAST and pair[0] != pair[1] and z(pair, n) >= BOUND_Z]
    return sorted(bound(found), reverse=True), sum(len(bound(d)) for d in deals[:50]) / 50


def group_of(first, second, strictness):
    """what a redealt joint keeps: nothing, last sign and next opening, or the ending of the second word as well"""
    return (first[-1], OPENING.match(second)[0], ENDING.search(second)[0])[:strictness]


def freedom():
    """how many spellings must every word or syllable have before its fixed pairs vanish, and what do the word counts look like then?"""
    from ring_dot_vowels import german_words
    from ring_syllables import LATIN_WORDS
    from scribal_ties import GERMAN_SYLLABLE, INITIAL_V_AS_U, SYLLABLE, syllabified
    rng = random.Random(SEED)
    toks = [t for t in tokens() if t.locus == "P" and t.word.isalpha()]
    beside = [(a, b) for a, b in zip(toks, toks[1:]) if (a.folio, a.line) == (b.folio, b.line) and not b.after_gap]
    out = [f"{'text':38}{'spellings':>10}{'joints':>8}{'bound':>7}{'chance':>7}{'share':>8}{'kinds':>8}{'bits':>7}{'once':>7}"]

    def row(name, spellings, units, joints):
        rows, chance = joints_beyond(joints, rng, FREEDOM_DEALS)
        counts = Counter(units)
        bits = -sum(c / len(units) * math.log2(c / len(units)) for c in counts.values())
        out.append(f"{name:38}{spellings:>10}{len(joints):8}{len(rows):7}{chance:7.1f}{sum(r[2] - r[3] for r in rows) / len(joints):8.1%}{len(counts):8}{bits:7.2f}{sum(c == 1 for c in counts.values()) / len(counts):7.0%}")
        print(out[-1], flush=True)
    row("Voynich", "-", [t.word for t in toks], [(a.word, b.word, (a.I + a.L, *group_of(a.word, b.word, 2))) for a, b in beside])
    for language in "AB":
        part = [(a, b) for a, b in beside if a.L == language]
        row(f"Voynich {language}", "-", [t.word for t in toks if t.L == language], [(a.word, b.word, (a.I, *group_of(a.word, b.word, 2))) for a, b in part])
    latin, german = [w.lower() for w in LATIN_WORDS], [re.sub(INITIAL_V_AS_U, "u", w.lower()) for w in german_words()]
    texts = {f"{book} by ear": by_ear(book) for book in CONTROL_TEXTS} | {"Latin words": latin, "Latin syllables": syllabified(latin, SYLLABLE), "Bavarian words": german, "Bavarian syllables": syllabified(german, GERMAN_SYLLABLE)}
    for name, units in texts.items():
        units = [u for u in units if u][:len(toks)]
        for amount in SPELLINGS:
            weights = [1 / (k + 1) for k in range(amount)]
            written = [f"{u}{k}" for u, k in zip(units, rng.choices(range(amount), weights, k=len(units)))]
            joints = [(written[i], written[i + 1], (i // (CONTROL_PAGE * CONTROL_SECTION), units[i][-1], units[i + 1][0])) for i in range(len(units) - 1) if (i + 1) % CONTROL_LINE]
            row(name, amount, written, joints)
    FREEDOM_OUT.write_text("\n".join(out) + "\n", encoding="utf8")


def by_ear(text, limit=None, dialect="Cantonese"):
    """syllables of a Chinese book as a European ear hears them"""
    sounds = dialects()[dialect]
    return [heard(sounds[c]) if sounds.get(c) else c for c in body(TEXTS[text]) if "\u4e00" <= c <= "\u9fff"][:limit]


def beyond_rules():
    """pairs of neighbours beyond the joining rules, redealt inside one section with more and more of the joint held fixed; Chinese by ear judged the same way"""
    rng, out = random.Random(SEED), []
    toks = [t for t in tokens() if t.locus == "P" and t.word.isalpha()]
    beside = [(a, b) for a, b in zip(toks, toks[1:]) if (a.folio, a.line) == (b.folio, b.line) and not b.after_gap]
    sources = {"Voynich, as written": [(a.word, b.word, a.I + a.L) for a, b in beside],
               "Voynich, loosely spelled (qo- o-, k t, ch sh, e ee, i ii alike)": [(loose(a.word), loose(b.word), a.I + a.L) for a, b in beside]}
    for book in CONTROL_TEXTS:
        units = by_ear(book, len(toks))
        sources[f"{book} by ear, Cantonese"] = [(a, b, i // (CONTROL_PAGE * CONTROL_SECTION)) for i, (a, b) in enumerate(zip(units, units[1:])) if (i + 1) % CONTROL_LINE]
    for name, plain in sources.items():
        for strictness, kept in ((0, "section"), (2, "section, last sign, next opening"), (3, "section, last sign, next opening and ending")):
            joints = [(a, b, (section, *group_of(a, b, strictness))) for a, b, section in plain]
            rows, chance = joints_beyond(joints, rng)
            beyond = 100 * sum(r[2] - r[3] for r in rows) / len(joints)
            out += ["", f"{name}; kept: {kept}: {len(joints)} joints, {len(rows)} bound pairs (chance {chance:.1f}), {beyond:.1f} % of all joints beyond expectation"]
            turned, places = Counter((a, b) for a, b, _ in joints), defaultdict(Counter)
            for a, b, section in plain:
                places[a, b][section] += 1
            for z, (a, b), n, expected in rows[:SHOWN_BOUND]:
                out.append(f"  {a:10}{b:10}{n:4} / {expected:5.1f}  z {z:4.1f}  turned round {turned[b, a]:3}  {dict(places[a, b].most_common(3))}")
    BEYOND_OUT.write_text("\n".join(out) + "\n", encoding="utf8")
    print("\n".join(out))


if __name__ == "__main__":
    if "--freedom" in sys.argv:
        sys.exit(freedom())
    if "--beyond-rules" in sys.argv:
        sys.exit(beyond_rules())
    voynich()
    chinese()
    written_by_sound()
    most_attracted()
