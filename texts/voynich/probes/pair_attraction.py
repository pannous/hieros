"""Do neighbouring words follow their frequencies (observed/expected ≈ 1)?
Random frequent pairs in the Voynich (prefixes stripped) against the five Chinese texts, plus known compounds."""
import math
import random
import re
import sys
from collections import Counter, defaultdict
from functools import partial
from itertools import combinations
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
SPELLS_OUT = Path(__file__).with_name("pair_attraction_spells.out")  # written by --spells
POEMS_OUT, POEM_BOOKS = Path(__file__).with_name("pair_attraction_poems.out"), ("Tang poems", "verse", "star song", "紅樓夢", "黃帝內經")  # written by --poems
CANON_KINDS = {"canon spells": "", "canon spells, 不空 alone": "不空"}  # and the author
CANON_OUT = Path(__file__).with_name("pair_attraction_canon.out")  # written by --canon
LISTS_OUT = Path(__file__).with_name("pair_attraction_lists.out")  # written by --lists
CUTS_OUT = Path(__file__).with_name("pair_attraction_cuts.out")  # written by --cuts
CUT_BOOKS = {"黃帝內經": 33000, "傷寒論": 15000}  # words, as many joints as the whole Voynich; the second book is shorter
CUTS = {"1": (1,), "2": (2,), "2, every second": (1, 2), "2, every third": (1, 1, 2), "2, every fourth": (1, 1, 1, 2), "1 to 3": (1, 2, 3)}
CUT_SPELLINGS = (1, 2, 3, 4)
CUT_HEAD = f"{'text':22}{'syllables a word':>18}{'spellings':>10}{'joints':>8}{'bound':>7}{'link':>6}{'kinds':>8}{'bits':>7}{'once':>6}"
LOOSE_OUT = Path(__file__).with_name("pair_attraction_loose.out")  # written by --loose
LOOSE_CUTS = {"2, every third": (1, 1, 2), "2, every fourth": (1, 1, 1, 2), "2, every sixth": (1, 1, 1, 1, 1, 2)}
CHANGED_SHARES = (0.3, 0.5)
CLOSE_SOUNDS = str.maketrans("PTKCβʒɛøœɔy", "ptkZpZeooou")  # with and without breath, and close vowels, heard as one
BEST_OUT = Path(__file__).with_name("pair_attraction_best_loose.out")  # written by --best-loose
BEST_LOOSE = (1, 1, 1, 1, 1, 2), 0.35, 4  # syllables a word, share of changed first sounds, spellings a syllable
WHOLE_LINE = 1000  # syllables: the sounds are linked without a pause
WHOLE_OUT = Path(__file__).with_name("pair_attraction_whole_words.out")  # written by --whole-words
WHOLE_ROUNDS, WHOLE_SPELLINGS = 3, (1, 2, 3, 4, 6)  # joining again gives words of up to 2, 4, 8 syllables
COPIES_OUT = Path(__file__).with_name("pair_attraction_changed_copies.out")  # written by --changed-copies
COPY_REACH, COPY_LEAST_SIGNS, COPY_LEAST_PLACES, COPY_SHOWN = 4, 3, 12, 28  # words apart, signs in the longer word, places an exchange needs, exchanges listed
MERGED_OUT = Path(__file__).with_name("pair_attraction_merged.out")  # written by --merged
MERGES = {"as written": [], "q off": [("^q", "")], "o- off (control)": [("^o(?=.)", "")], "y- off (control)": [("^y(?=.)", "")], "d- off (control)": [("^d(?=.)", "")], "ch- off (control)": [("^ch(?=.)", "")],
          "t = k": [("t", "k")], "sh = ch": [("sh", "ch")], "q off, t = k": [("^q", ""), ("t", "k")], "q and o off": [("^qo?(?=.)|^o(?=.)", "")]}
SINGLES_OUT, COMMON_WORDS, COMMON_LEAST = Path(__file__).with_name("pair_attraction_singles.out"), 500, 10  # written by --singles
INSIDE_OUT = Path(__file__).with_name("pair_attraction_inside.out")  # written by --inside
COMMON_OUT, TOP_COMMON = Path(__file__).with_name("pair_attraction_common.out"), 100  # written by --common
DISTANT_OUT, FAR_REACH = Path(__file__).with_name("pair_attraction_distant.out"), 8  # written by --distant
PAGES_OUT, PAGE_LEAST, PAGE_EXPECTED, CLASS_MOST = Path(__file__).with_name("pair_attraction_pages.out"), 60, 1, .8  # written by --pages: words a page needs, a word's expected places on it, a word's largest share of its class
ONE_SIGN_OUT, SIGN_REACH = Path(__file__).with_name("pair_attraction_one_sign.out"), 5  # written by --one-sign
TAKEN = {"front mark (qo, o, y)": lambda w: re.match(r"(qo|[oy](?=.)|)", w)[0], "first sign": lambda w: OPENING.match(w)[0], "first sign after the mark": lambda w: OPENING.match(re.sub(r"^(qo(?=.)|[oy](?=.))", "", w))[0],
         "tall sign (k t p f)": lambda w: "".join(re.findall(r"[ktpf]", w))[:1], "ch or sh": lambda w: "".join(re.findall(r"[cs]h", w))[:2], "number of e": lambda w: w.count("e"), "number of i": lambda w: w.count("i"),
         "vowel a or o": lambda w: "".join(re.findall(r"[ao]", w[1:]))[-1:], "last sign": lambda w: w[-1], "ending": lambda w: ENDING.search(w)[0], "length": len}
SYLLABLE_PARTS = {"first consonant": lambda w: re.match(r"[^aeiouyøɐəɛɔœ]*", w)[0], "vowel": lambda w: "".join(re.findall(r"[aeiouyøɐəɛɔœ]+", w))[:1], "last sign": lambda w: w[-1], "rime": lambda w: re.sub(r"^[^aeiouyøɐəɛɔœ]*", "", w), "length": len}
PLACES_OUT, DIGIT_BITS = Path(__file__).with_name("pair_attraction_places.out"), math.log2(10)  # written by --places
WORD_PLACES = re.compile(r"(qo(?=.)|[oy](?=.)|)(.*?)(e*d?y|a?i*[nrlm]|o[lr]?|s|)$")  # front mark, middle, ending
DOWN_OUT, DOWN_REACH = Path(__file__).with_name("pair_attraction_down.out"), 60  # written by --down
RARE_OUT = Path(__file__).with_name("pair_attraction_rare_free.out")  # written by --rare-free
STEADY_WORDS, RARE_SPELLINGS = (0, 30, 100, 300), (3, 6, 12, 25)  # so many commonest words keep one spelling, the others have so many
NUMBERS_OUT = Path(__file__).with_name("pair_attraction_numbers.out")  # written by --numbers
DAILY_MOTION = {"Saturn": .033460, "Jupiter": .083091, "Mars": .524033, "Sun": .985647, "Venus": 1.602136, "Mercury": 4.092339, "Moon": 13.176396}  # mean, degrees a day
START_PLACE, DIGITS, HIGHEST_NUMBER = 47.0, "〇一二三四五六七八九", 9999  # START_PLACE times the row number of a planet: where the table begins
BOTH_WAYS = {"k and t": "kt", "q or none": ("q", ""), "o or none": ("o", ""), "d or none": ("d", ""), "l and r": "lr", "ch and sh": ("ch", "sh"), "one e more or less": ("e", ""), "one i more or less": ("i", "")}
RECIPE_BOOKS = {"cookery book 1460": "bs1", "cookery book, 16th c.": "wo7"}
MIXED_BOOK_LEAST, MIXED_BOOK_WORDS, VOYNICH_STRETCHES = 3000, 1500, 5  # mixed recipes: the start of every book long enough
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


def voynich_joints():
    toks = [t for t in tokens() if t.locus == "P" and t.word.isalpha()]
    beside = [(a, b) for a, b in zip(toks, toks[1:]) if (a.folio, a.line) == (b.folio, b.line) and not b.after_gap]
    return toks, [(a.word, b.word, (a.I + a.L, *group_of(a.word, b.word, 2))) for a, b in beside]


def joined_words(units, rng):
    """neighbouring syllables that form a fixed pair written as one word, the strongest first: as kind to Chinese as can be, since its pairs then sit inside the words"""
    bound, _ = joints_beyond([(a, b, i // (CONTROL_PAGE * CONTROL_SECTION)) for i, (a, b) in enumerate(zip(units, units[1:]))], rng, FREEDOM_DEALS)
    strength = {pair: z for z, pair, _, _ in bound}
    taken, start = [False] * len(units), {}
    for i in sorted((i for i in range(len(units) - 1) if (units[i], units[i + 1]) in strength), key=lambda i: -strength[units[i], units[i + 1]]):
        if not taken[i] and not taken[i + 1]:
            taken[i] = taken[i + 1] = start[i] = True
    return [units[i] + (units[i + 1] if i in start else "") for i in range(len(units)) if i in start or i - 1 not in start]


def canon_groups(author):
    """groups of words in the spells of the canon, each once"""
    from across_lines import canon_spells
    return list(dict.fromkeys(group for by, spell in canon_spells() if author in by for group in re.split("[。□]", re.sub("[² ]", "", spell))))


def book_text(book):
    """characters of a book, of a kind of texts from zh.wikisource (sequence_fit.GENRES), or of the spells of the canon with every group once"""
    from sequence_fit import GENRES, HAN, genre_text
    if book in CANON_KINDS:
        return "".join(canon_groups(CANON_KINDS[book]))
    return "".join(HAN.findall(genre_text(book) if book in GENRES else body(TEXTS[book])))


def linked_speech(book, size, lengths, rng, changed=1.0):
    """a Chinese book in Fuzhou Min, `size` words in lines; every word a list of syllables, as many as drawn from `lengths`; this share of the first sounds changed after the syllable before"""
    from across_lines import sound_of
    from word_edges import FUZHOU, liaison, one_letter_initial
    sound = sound_of(FUZHOU)
    plain = [one_letter_initial(s) for c in book_text(book) if (s := sound(c))]
    rows, at = [], 0
    while at < len(plain) and len(rows) * CONTROL_LINE < size:
        sizes = rng.choices(lengths, k=CONTROL_LINE)
        alone = plain[at:at + sum(sizes)]
        linked = liaison([alone], (WHOLE_LINE,), rng)[0]
        said = [b if rng.random() < changed else a for a, b in zip(alone, linked)]
        rows.append([word for k in range(len(sizes)) if (word := said[sum(sizes[:k]):sum(sizes[:k + 1])])])
        at += sum(sizes)
    return rows


def spelled_units(syllable, amount, rng):
    """letters of a syllable; its last vowel carries the number of the spelling"""
    from word_edges import FUZHOU_VOWELS
    vowel = max((i for i, c in enumerate(syllable) if c in FUZHOU_VOWELS), default=len(syllable) - 1)
    return [c + (str(rng.choices(range(amount), [1 / (k + 1) for k in range(amount)])[0]) if i == vowel and amount > 1 else "") for i, c in enumerate(syllable)]


def cut_row(out, rng, name, cut_as, spellings, words, joints):
    from across_lines import tie
    bound, _ = joints_beyond(joints, rng, FREEDOM_DEALS)
    counts = Counter(words)
    bits = -sum(c / len(words) * math.log2(c / len(words)) for c in counts.values())
    link = tie([[(a, b) for _, _, a, b in sorted({(a, b, group[-2], group[-1]) for a, b, group in joints})]], rng)
    out.append(f"{name:22}{cut_as:>18}{spellings:>10}{len(joints):8}{len(bound):7}{link:6.0f}{len(counts):8}{bits:7.2f}{sum(c == 1 for c in counts.values()) / len(counts):6.0%}")
    print(out[-1], flush=True)


def voynich_rows(row):
    toks, _ = voynich_joints()
    for language in ("AB", "A", "B"):
        part = [(a, b) for a, b in zip(toks, toks[1:]) if (a.folio, a.line) == (b.folio, b.line) and not b.after_gap and a.L in language]
        row(f"Voynich {language}", "-", "-", [t.word for t in toks if t.L in language], [(a.word, b.word, (a.I, a.word[-1], OPENING.match(b.word)[0])) for a, b in part])


def irregular_cuts():
    """Fuzhou Min as it is spoken, the changed first sounds written, and the gaps set by chance after one, two or three syllables: do the pairs go while the link stays?"""
    rng = random.Random(SEED)
    out = [CUT_HEAD]

    row = partial(cut_row, out, rng)
    voynich_rows(row)
    for book, size in CUT_BOOKS.items():
        for cut_as, lengths in CUTS.items():
            for spoken in (False, True):
                rows = [["".join(word) for word in row] for row in linked_speech(book, size, lengths, rng, float(spoken))]
                for amount in CUT_SPELLINGS if spoken else (1,):
                    def spelled(word):
                        return word[:-1] + str(rng.choices(range(amount), [1 / (k + 1) for k in range(amount)])[0]) + word[-1]
                    written = [[spelled(w) for w in row] for row in rows]
                    row(f"{book} {'spoken' if spoken else 'plain'}", cut_as, amount, [w for r in written for w in r],
                        [(a, b, (k * CONTROL_LINE // (CONTROL_PAGE * CONTROL_SECTION), x[-1], y[0])) for k, (r, source) in enumerate(zip(written, rows)) for a, b, x, y in zip(r, r[1:], source, source[1:])])
                print("    " + " ".join(rows[0]))
    CUTS_OUT.write_text("\n".join(out) + "\n", encoding="utf8")


def loose_link():
    """the same speech with the first sounds changed less often, close sounds written with one sign, and the spellings free syllable by syllable: link, counts and pairs at once?"""
    rng, out = random.Random(SEED), [CUT_HEAD]
    row = partial(cut_row, out, rng)
    voynich_rows(row)
    for name, lengths in LOOSE_CUTS.items():
        for changed in CHANGED_SHARES:
            for close in (False, True):
                rows = [[[s.translate(CLOSE_SOUNDS) if close else s for s in word] for word in line] for line in linked_speech("黃帝內經", CUT_BOOKS["黃帝內經"], lengths, rng, changed)]
                for amount in (1, 2, 4):
                    written = [["".join(u for s in word for u in spelled_units(s, amount, rng)) for word in line] for line in rows]
                    row(f"{changed:.0%} changed{', close = one' if close else ''}", name, amount, [w for line in written for w in line],
                        [(a, b, (k * CONTROL_LINE // (CONTROL_PAGE * CONTROL_SECTION), x[-1][-1], y[0][0])) for k, (line, source) in enumerate(zip(written, rows)) for a, b, x, y in zip(line, line[1:], source, source[1:])])
    LOOSE_OUT.write_text("\n".join(out) + "\n", encoding="utf8")


def guessing(words, before):
    """bits per sign when the signs before it in the word are known (the word gap counts as a sign)"""
    seen, after = Counter(), Counter()
    for word in words:
        signs = ["^"] * before + list(word) + ["$"]
        for k in range(before, len(signs)):
            seen[tuple(signs[k - before:k + 1])] += 1
            after[tuple(signs[k - before:k])] += 1
    return -sum(n * math.log2(n / after[gram[:-1]]) for gram, n in seen.items()) / seen.total()


def best_loose():
    """the setting of --loose that comes closest, on a second book, and how easy its signs are to guess inside the word"""
    from word_edges import voynich as sign_lines
    rng, out = random.Random(SEED), [CUT_HEAD]
    row = partial(cut_row, out, rng)
    voynich_rows(row)
    lengths, changed, amount = BEST_LOOSE
    texts = {f"Voynich {name[-1]}": [w for line in lines for w in line] for name, lines in sign_lines().items()}
    for book, size in CUT_BOOKS.items():
        rows = linked_speech(book, size, lengths, rng, changed)
        for spellings in (1, amount):
            units = [[[u for s in word for u in spelled_units(s, spellings, rng)] for word in line] for line in rows]
            written = [["".join(word) for word in line] for line in units]
            row(book, "2, every sixth", spellings, [w for line in written for w in line],
                [(a, b, (k * CONTROL_LINE // (CONTROL_PAGE * CONTROL_SECTION), x[-1][-1], y[0][0])) for k, (line, source) in enumerate(zip(written, rows)) for a, b, x, y in zip(line, line[1:], source, source[1:])])
            texts[f"{book}, {spellings} spellings"] = [tuple(word) for line in units for word in line]
        print("    " + " ".join("".join(word) for word in units[0]))
    for name, words in texts.items():
        out.append(f"{name:26}{len({u for w in words for u in w}):4} signs, {sum(map(len, words)) / len(words):.1f} a word, bits a sign: " + "  ".join(f"{guessing(words, k):.2f} after {k}" for k in (0, 1, 2)))
        print(out[-1])
    BEST_OUT.write_text("\n".join(out) + "\n", encoding="utf8")


def whole_words():
    """Chinese by ear cut into words instead of syllables: pairs between the words, word counts, and the same with free spelling"""
    rng = random.Random(SEED)
    toks, real = voynich_joints()
    out = [f"{'text':34}{'joined':>7}{'spellings':>10}{'joints':>8}{'bound':>7}{'share':>8}{'kinds':>8}{'bits':>7}{'once':>6}"]

    def row(name, rounds, spellings, units, joints):
        bound, _ = joints_beyond(joints, rng, FREEDOM_DEALS)
        counts = Counter(units)
        bits = -sum(c / len(units) * math.log2(c / len(units)) for c in counts.values())
        out.append(f"{name:34}{rounds:>7}{spellings:>10}{len(joints):8}{len(bound):7}{sum(r[2] - r[3] for r in bound) / len(joints):8.1%}{len(counts):8}{bits:7.2f}{sum(c == 1 for c in counts.values()) / len(counts):6.0%}")
        print(out[-1], flush=True)
    row("Voynich", "-", "-", [t.word for t in toks], real)
    for book in CONTROL_TEXTS:
        units = by_ear(book)
        for rounds in range(WHOLE_ROUNDS + 1):
            words = units[:len(toks)]
            for amount in WHOLE_SPELLINGS if rounds else (1,):
                written = [f"{u}{k}" for u, k in zip(words, rng.choices(range(amount), [1 / (k + 1) for k in range(amount)], k=len(words)))]
                row(f"{book} by ear", rounds, amount, written, [(written[i], written[i + 1], (i // (CONTROL_PAGE * CONTROL_SECTION), words[i][-1], words[i + 1][0])) for i in range(len(words) - 1) if (i + 1) % CONTROL_LINE])
            print("   ", " ".join(words[:18]))
            units = joined_words(units, rng)
    WHOLE_OUT.write_text("\n".join(out) + "\n", encoding="utf8")


def lists():
    """lists, recipes, magic names and Timm's rule-made text: their fixed pairs beside Voynich stretches with as many joints"""
    from litany_twins import litanies, prayers
    from recipe_repetition import RECIPES, plain_words, recipe_book
    from repeat_pool import timm_sample
    from ring_syllables import LATIN_WORDS
    rng = random.Random(SEED)
    prayers()
    made_names = (Path(__file__).parent / "data/litanies/ars_notoria_prayers.txt").read_text().splitlines()
    caesar = plain_words(re.split(r"\*\*\*[^*]*\*\*\*", (Path(__file__).parent / "data/pg18837.txt").read_text())[1])
    macer = plain_words((Path(__file__).parent / "data/litanies/macer.txt").read_text())
    books = [recipe_book(path)[1] for path in sorted(RECIPES.glob("*.xml"))]

    def rows_of(words):
        return [words[i:i + CONTROL_LINE] for i in range(0, len(words), CONTROL_LINE)]
    texts = {name: rows_of(recipe_book(RECIPES / f"{stem}.xml")[1]) for name, stem in RECIPE_BOOKS.items()}
    texts |= {"recipes, many books and spellings": rows_of([w for b in books if len(b) >= MIXED_BOOK_LEAST for w in b[:MIXED_BOOK_WORDS]]),
              "Macer, herbs in verse": rows_of(macer), "Caesar": rows_of(caesar), "Bible": rows_of([w.lower() for w in LATIN_WORDS]),
              "invented names, Ars notoria": [row.split() for row in made_names], "names and litanies, Juratus": litanies("juratus.txt"),
              "Timm, text made by a rule": timm_sample()[1]}
    beside_voynich(texts, LISTS_OUT, rng)


def spells():
    """Chinese spells (Indian words in Chinese syllables), by ear: do neighbours form fixed pairs beyond the joining rules? Beside them Chinese verse and medical books of the same size"""
    from across_lines import chinese as syllable_rows
    from chinese_varieties import CORE
    texts, size = {}, {}
    for name, rows in sorted(syllable_rows(), key=lambda text: "spells" not in text[0]):
        dialect = next(d for d in CORE if name.endswith(d))
        once = [list(row) for row in dict.fromkeys(map(tuple, rows))]
        if "spells" in name:
            size[dialect] = sum(len(row) - 1 for row in rows)
            texts |= {f"spells {dialect}": rows, f"  each group once {dialect}": once}
            continue
        kept = []
        for row in rows:
            if sum(len(r) - 1 for r in kept) < size[dialect]:
                kept.append(row)
        texts[f"{name.split()[1]} {dialect}"] = kept
    beside_voynich(texts, SPELLS_OUT, random.Random(SEED))


def canon():
    """the spells of the Buddhist canon (spell_corpus.py), every group of words once: fixed pairs at the full size of the Voynich; Amoghavajra (不空) alone as one hand"""
    from across_lines import CANON_TWINS, sound_of
    from chinese_varieties import CORE
    texts = {}
    for dialect, source in CORE.items():
        sound = sound_of(source, CANON_TWINS)
        for name, author in (("canon", ""), ("  不空 alone", "不空")):
            rows = [[sound(c) for c in group] for group in canon_groups(author)]
            texts[f"{name} {dialect}"] = [row for row in rows if len(row) > 1 and all(row)]
    beside_voynich(texts, CANON_OUT, random.Random(SEED))


def poems():
    """Chinese verse as the text with the least order between its words: fixed pairs of the 300 Tang poems and older verse beside Voynich stretches, one syllable a word; a novel and a medical book cut to the size of the poems"""
    from across_lines import sound_of
    from word_edges import FUZHOU
    sound, size = sound_of(FUZHOU), len(book_text("Tang poems"))
    texts = {}
    for book in POEM_BOOKS:
        words = [sound(c) or c for c in book_text(book)[:size]]
        texts[book] = [words[i:i + CONTROL_LINE] for i in range(0, len(words), CONTROL_LINE)]
    beside_voynich(texts, POEMS_OUT, random.Random(SEED))


def beside_voynich(texts, out_file, rng):
    """bound pairs of each text beside Voynich stretches with as many joints"""
    toks, real = voynich_joints()
    out = [f"{'text':36}{'joints':>8}{'bound':>7}{'chance':>7}{'share':>8}{'kinds':>8}{'once':>6}   Voynich, as many joints: bound (stretches)   strongest pairs"]
    for name, rows in texts.items():
        words = [w for row in rows for w in row]
        joints = [(a, b, (k * CONTROL_LINE // (CONTROL_PAGE * CONTROL_SECTION), a[-1], b[0])) for k, row in enumerate(rows) for a, b in zip(row, row[1:])][:len(real)]
        bound, chance = joints_beyond(joints, rng, FREEDOM_DEALS)
        starts = [int((len(real) - len(joints)) * k / (VOYNICH_STRETCHES - 1)) for k in range(VOYNICH_STRETCHES)] if len(joints) < len(real) else [0]
        beside = [len(joints_beyond(real[s:s + len(joints)], rng, FREEDOM_DEALS)[0]) for s in starts]
        counts = Counter(words[:len(joints)])
        out.append(f"{name:36}{len(joints):8}{len(bound):7}{chance:7.1f}{sum(r[2] - r[3] for r in bound) / len(joints):8.1%}{len(counts):8}{sum(c == 1 for c in counts.values()) / len(counts):6.0%}   "
                   f"{' '.join(map(str, beside)):24}   " + ", ".join(f"{a} {b} {n}/{e:.0f}" for _, (a, b), n, e in bound[:8]))
        print(out[-1], flush=True)
    out_file.write_text("\n".join(out) + "\n", encoding="utf8")


def change(first, second, cut):
    """what turns the first word into the second when one sign does it: (kind of change, sign before, sign after)"""
    if first == second:
        return "same word", "", ""
    a, b = cut(first), cut(second)
    if max(len(a), len(b)) < COPY_LEAST_SIGNS or abs(len(a) - len(b)) > 1:
        return None
    front = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
    if len(a) == len(b):
        if a[front + 1:] != b[front + 1:]:
            return None
        return ("first" if not front else "last" if front == len(a) - 1 else "inner") + " sign changed", a[front], b[front]
    longer, shorter = (a, b) if len(a) > len(b) else (b, a)
    if longer[front + 1:] != shorter[front:]:
        return None
    place = "front" if not front else "end" if front == len(longer) - 1 else "inside"
    return (f"sign dropped, {place}", a[front], "") if longer is a else (f"sign added, {place}", "", b[front])


def changed_copies():
    """a word and the next ones: the same but for one sign? Expected: any first word of the same page with the same last sign before the same opening, so joining rules and the page's lean stay"""
    from functools import lru_cache
    from litany_twins import litanies
    from repeat_pool import TIMM_LINES_PER_PAGE, timm_sample
    from ring_syllables import LATIN_WORDS
    from seed_words import SIGN
    lines = defaultdict(list)
    for t in tokens():
        if t.locus == "P" and t.word.isalpha():
            lines[t.L, t.folio, t.line].append(t.word)

    def paged(rows, lines_per_page):
        return [(i // lines_per_page, row) for i, row in enumerate(rows)]

    def cut_lines(words):
        return paged([words[i:i + CONTROL_LINE] for i in range(0, len(words), CONTROL_LINE)], CONTROL_PAGE // CONTROL_LINE)
    texts = {f"Voynich {language}": ([(page, row) for (kind, page, _), row in lines.items() if kind == language], SIGN.findall) for language in "AB"}
    texts["Timm, text made by a rule"] = (paged(timm_sample()[1], TIMM_LINES_PER_PAGE), SIGN.findall)
    texts["names and litanies, Juratus"] = (paged(litanies("juratus.txt"), CONTROL_PAGE // CONTROL_LINE), list)
    texts |= {f"{book} by ear": (cut_lines(by_ear(book, sum(map(len, lines.values())))), list) for book in CONTROL_TEXTS}
    texts["Bible"] = (cut_lines([w.lower() for w in LATIN_WORDS][:sum(map(len, lines.values()))]), list)
    out = []
    for name, (rows, cut) in texts.items():
        changed = lru_cache(None)(lambda a, b, cut=cut: change(a, b, cut))
        out.append(f"\n{name}: found / expected (ratio), by how many words apart")
        table, joints_at = defaultdict(list), {}
        for apart in range(1, COPY_REACH + 1):
            groups, place = defaultdict(list), 0
            for page, row in rows:
                for i, (a, b) in enumerate(zip(row, row[apart:]), place):
                    groups[page, (cut(a) or a)[-1], OPENING.match(b)[0]].append((a, i, b, i + apart))
                place += len(row)
            found = Counter(c for joints in groups.values() for a, _, b, _ in joints if (c := changed(a, b)))
            expected = Counter()
            for joints in groups.values():
                for _, _, b, own in joints:
                    others = [a for a, i, _, _ in joints if i != own]  # a word can't stand before itself
                    for a in others:
                        if c := changed(a, b):
                            expected[c] += 1 / len(others)
            for kind in sorted({c[0] for c in found | expected}):
                table[kind].append((apart, *(sum(v for c, v in counts.items() if c[0] == kind) for counts in (found, expected))))
            changes = [sum(v for c, v in counts.items() if c[0] != "same word") for counts in (found, expected)]
            table["ALL CHANGED COPIES"].append((apart, *changes))
            joints_at[apart] = sum(map(len, groups.values()))
            if cut == SIGN.findall:
                for label, signs in BOTH_WAYS.items():
                    table[f"~ {label}"].append((apart, *(sum(v for c, v in counts.items() if c[0] != "same word" and set(c[1:]) == set(signs)) for counts in (found, expected))))
            if apart == 1:
                exchanges = []
                for c in {c for c in found | expected if c[0] != "same word" and max(found[c], expected[c]) >= COPY_LEAST_PLACES}:
                    exchanges.append(((found[c] - expected[c]) / max(expected[c], 1) ** .5, c, found[c], expected[c]))
        for kind, cells in sorted(table.items()):
            by_reach = {apart: (n, e) for apart, n, e in cells}
            out.append(f"  {kind:24}" + "".join(f"{n:6} / {e:6.1f} ({n / e if e else 0:4.2f})" for n, e in (by_reach.get(k, (0, 0)) for k in range(1, COPY_REACH + 1))))
        out.append("  joints                  " + "".join(f"{joints_at[k]:6}{'':16}" for k in joints_at))
        out.append("  next word, strongest exchanges: " + ", ".join(f"{a or '+'}→{b or '-'} [{kind}] {n}/{e:.0f} z{z:+.1f}" for z, (kind, a, b), n, e in sorted(exchanges, reverse=True)[:COPY_SHOWN]))
        print("\n".join(out[-len(table) - 3:]), flush=True)
    COPIES_OUT.write_text("\n".join(out).lstrip() + "\n", encoding="utf8")


def numbers():
    """numbers written out: a true table (mean place of seven planets, day by day: sign, degree, minute) and numbers drawn at random, by syllables, by words and one number one word"""
    from spelled_numbers import spell, spell_big
    rng = random.Random(SEED)
    toks, real = voynich_joints()
    sounds = dialects()["Cantonese"]

    def chinese_number(n):
        for value, sign in ((1000, "千"), (100, "百")):
            if n >= value:
                return DIGITS[n // value] + sign + (chinese_number(n % value) if n % value else "")
        tens, unit = divmod(n, 10)
        return ("" if tens < 2 else DIGITS[tens]) + ("十" if tens else "") + (DIGITS[unit] if unit or not tens else "")
    days, places = [], []
    while sum(map(len, places)) < len(toks):
        minutes = [round((START_PLACE * k + speed * len(days)) * 60) % (360 * 60) for k, speed in enumerate(DAILY_MOTION.values())]
        places.append([m % HIGHEST_NUMBER + 1 for m in minutes])
        days.append([part for m in minutes for part in (m // 1800 + 1, m // 60 % 30 + 1, m % 60 + 1)])
    small_first = [1 / n for n in range(1, HIGHEST_NUMBER + 1)]
    drawn = rng.choices(range(1, HIGHEST_NUMBER + 1), small_first, k=len(toks))
    drawn = [drawn[i:i + CONTROL_LINE] for i in range(0, len(drawn), CONTROL_LINE)]
    units = {"Italian, one number one word": lambda n: [spell_big("Italian", n)], "German, one number one word": lambda n: [spell_big("German", n)]}
    by_parts = {"Chinese by ear, syllables": lambda n: [heard(sounds[c]) for c in chinese_number(n)], "Chinese by ear, one number one word": lambda n: ["".join(heard(sounds[c]) for c in chinese_number(n))]}
    out = [f"{'numbers':68}{'joints':>8}{'bound':>7}{'chance':>7}{'kinds':>8}{'bits':>7}{'once':>6}   strongest"]

    def row(name, lines, joints):
        words = [w for line in lines for w in line]
        bound, chance = joints_beyond(joints[:len(real)], rng, FREEDOM_DEALS)
        counts = Counter(words[:len(toks)])
        bits = -sum(c / counts.total() * math.log2(c / counts.total()) for c in counts.values())
        out.append(f"{name:68}{len(joints[:len(real)]):8}{len(bound):7}{chance:7.1f}{len(counts):8}{bits:7.2f}{sum(c == 1 for c in counts.values()) / len(counts):6.0%}   " + ", ".join(f"{a} {b} {n}/{e:.0f}" for _, (a, b), n, e in bound[:5]))
        print(out[-1], flush=True)
    row("Voynich", [[t.word for t in toks]], real)
    for source, table, ways in (("planet table, sign degree minute", days, units | by_parts | {"Latin, words": lambda n: spell("Latin", n).split()}), ("planet table, each place one number", places, units | by_parts), (f"drawn at random, 1 to {HIGHEST_NUMBER}, small ones commoner", drawn, units)):
        for way, written in ways.items():
            lines = [[w for n in line for w in written(n)] for line in table]
            row(f"{source}: {way}", lines, [(a, b, (k * CONTROL_LINE // (CONTROL_PAGE * CONTROL_SECTION), a[-1], b[0])) for k, line in enumerate(lines) for a, b in zip(line, line[1:])])
    NUMBERS_OUT.write_text("\n".join(out) + "\n", encoding="utf8")


def rare_free():
    """Chinese by whole words: the commonest words always spelled alike, the others in many ways. Does that give many words that occur once together with few pairs?"""
    rng = random.Random(SEED)
    toks, real = voynich_joints()
    out = [f"{'text':26}{'joined':>7}{'steady':>8}{'spellings':>10}{'bound':>7}{'kinds':>8}{'bits':>7}{'once':>6}{'top 100':>9}   strongest"]

    def row(name, rounds, steady, amount, words, joints):
        bound, _ = joints_beyond(joints, rng, FREEDOM_DEALS)
        counts = Counter(words)
        bits = -sum(c / len(words) * math.log2(c / len(words)) for c in counts.values())
        out.append(f"{name:26}{rounds:>7}{steady:>8}{amount:>10}{len(bound):7}{len(counts):8}{bits:7.2f}{sum(c == 1 for c in counts.values()) / len(counts):6.0%}{sum(c for _, c in counts.most_common(100)) / len(words):9.0%}   " + ", ".join(f"{a} {b} {n}/{e:.0f}" for _, (a, b), n, e in bound[:4]))
        print(out[-1], flush=True)
    row("Voynich", "-", "-", "-", [t.word for t in toks], real)
    for book in CONTROL_TEXTS[:2]:
        units = by_ear(book)
        for rounds in range(1, WHOLE_ROUNDS):
            units = joined_words(units, rng)
            words = units[:len(toks)]
            for steady in STEADY_WORDS:
                fixed = {w for w, _ in Counter(words).most_common(steady)}
                for amount in RARE_SPELLINGS:
                    weights = [1 / (k + 1) for k in range(amount)]
                    written = [w if w in fixed else f"{w}{rng.choices(range(amount), weights)[0]}" for w in words]
                    row(f"{book} by ear", rounds, steady, amount, written, [(written[i], written[i + 1], (i // (CONTROL_PAGE * CONTROL_SECTION), words[i][-1], words[i + 1][0])) for i in range(len(words) - 1) if (i + 1) % CONTROL_LINE])
    RARE_OUT.write_text("\n".join(out) + "\n", encoding="utf8")


def merged():
    """a sign taken off or two signs written alike: do the pairs, the page's habit or the link between words come out clearer than when another sign is taken off?"""
    rng = random.Random(SEED)
    toks = [t for t in tokens() if t.locus == "P" and t.word.isalpha()]
    out = [f"{'':22}{'changed':>8}{'kinds':>7}{'bits':>7}{'once':>6}{'bound':>7}{'chance':>7}{'link':>7}{'page':>7}{'same next':>11}{'expected':>9}   strongest pairs"]

    def tells(pairs):
        both, first, second, n = Counter(pairs), Counter(a for a, _ in pairs), Counter(b for _, b in pairs), len(pairs)
        return sum(c / n * math.log2(c * n / first[a] / second[b]) for (a, b), c in both.items())
    for name, steps in MERGES.items():
        words = []
        for t in toks:
            word = t.word
            for pattern, sign in steps:
                word = re.sub(pattern, sign, word) or word
            words.append(word)
        beside = [i for i in range(len(toks) - 1) if (toks[i].folio, toks[i].line) == (toks[i + 1].folio, toks[i + 1].line) and not toks[i + 1].after_gap]
        joints = [(words[i], words[i + 1], (toks[i].I + toks[i].L, *group_of(words[i], words[i + 1], 2))) for i in beside]
        bound, chance = joints_beyond(joints, rng)
        counts, pages = Counter(words), defaultdict(Counter)
        for t, w in zip(toks, words):
            pages[t.folio][w] += 1
        bits = -sum(c / len(words) * math.log2(c / len(words)) for c in counts.values())
        kind_page = [(t.folio, w) for t, w in zip(toks, words)]
        sections = defaultdict(list)
        for t, w in zip(toks, words):
            sections[t.I + t.L].append(w)
        for some in sections.values():
            rng.shuffle(some)
        page = tells(kind_page) - tells([(t.folio, sections[t.I + t.L].pop()) for t in toks])
        same = sum(words[i] == words[i + 1] for i in beside)
        expected = sum(c * (c - 1) / (n.total() - 1) for n in pages.values() if n.total() > 1 for c in n.values()) * len(beside) / len(words)
        out.append(f"{name:22}{sum(w != t.word for t, w in zip(toks, words)):8}{len(counts):7}{bits:7.2f}{sum(c == 1 for c in counts.values()) / len(counts):6.0%}{len(bound):7}{chance:7.1f}{tells([(a[-1], b[0]) for a, b, _ in joints]):7.3f}{page:7.3f}{same:11}{expected:9.0f}   "
                   + ", ".join(f"{a} {b} {n}/{e:.0f}" for _, (a, b), n, e in bound[:12]))
        print(out[-1], flush=True)
    MERGED_OUT.write_text("\n".join(out) + "\n", encoding="utf8")


def singles():
    """words that occur once: a common word with one sign changed, two common words run together, or new? Beside Chinese by whole words, and beside made-up words with the same local sign rules"""
    from seed_words import SIGN
    rng = random.Random(SEED)
    toks = [t for t in tokens() if t.locus == "P" and t.word.isalpha()]
    out = []

    def masks(signs):
        return {(i, *signs[:i], None, *signs[i + 1:]) for i in range(len(signs))}

    def kinds(words, counts, cut):
        common = {w for w, _ in counts.most_common(COMMON_WORDS)}
        often = [tuple(cut(w)) for w, n in counts.items() if n >= COMMON_LEAST]
        exact, masked = set(often), {m for w in often for m in masks(w)}
        shorter = {w[:i] + w[i + 1:] for w in often for i in range(len(w))}
        result = {}
        for w in words:
            signs = tuple(cut(w))
            near = signs in shorter or any(signs[:i] + signs[i + 1:] in exact for i in range(len(signs))) or not masks(signs).isdisjoint(masked)
            joined = any(w[:i] in common and w[i:] in common for i in range(1, len(w)))
            result[w] = ("both" if near and joined else "one sign changed" if near else "two common words" if joined else "new")
        return result

    def share(words, counts, cut):
        found = Counter(kinds(words, counts, cut).values())
        return "".join(f"{found[k] / len(words):20.0%}" for k in ("one sign changed", "both", "two common words", "new"))

    def made_up(counts, cut, amount):
        chain = defaultdict(Counter)
        for w, n in counts.items():
            signs = ["^", "^", *cut(w), "$"]
            for a, b, c in zip(signs, signs[1:], signs[2:]):
                chain[a, b][c] += n
        found = set()
        while len(found) < amount:
            signs = ["^", "^"]
            while signs[-1] != "$":
                after = chain[signs[-2], signs[-1]]
                signs.append(rng.choices(list(after), after.values())[0])
            if (word := "".join(signs[2:-1])) not in counts:
                found.add(word)
        return found
    out.append(f"{'words that occur once':38}{'number':>7}" + "".join(f"{k:>20}" for k in ("one sign changed", "both", "two common words", "new")))
    texts = {"Voynich": ([t.word for t in toks], SIGN.findall), **{f"Voynich {x}": ([t.word for t in toks if t.L == x], SIGN.findall) for x in "AB"}, **{f"{book} by ear, whole words": (joined_words(by_ear(book), rng)[:len(toks)], list) for book in CONTROL_TEXTS}}
    for name, (words, cut) in texts.items():
        counts = Counter(words)
        once = [w for w, n in counts.items() if n == 1]
        out.append(f"{name:38}{len(once):7}{share(once, counts, cut)}")
        out.append(f"{'  made up by its own sign rules':38}{len(once):7}{share(made_up(counts, cut, len(once)), counts, cut)}")
    counts = Counter(t.word for t in toks)
    sort_of = kinds([w for w, n in counts.items() if n == 1], counts, SIGN.findall)
    places = {"first word of a paragraph": lambda t: t.para_start and t.line_pos in ("first", "only"), "rest of a first line": lambda t: t.para_start and t.line_pos not in ("first", "only"),
              "first word of a later line": lambda t: not t.para_start and t.line_pos == "first", "last word of a later line": lambda t: not t.para_start and t.line_pos == "last",
              "inside a later line": inner}
    out += ["", f"{'where they stand':38}{'words':>7}{'occur once':>12}{'new kind':>10}"]
    for name, test in places.items():
        here = [t.word for t in toks if test(t)]
        out.append(f"{name:38}{len(here):7}{sum(w in sort_of for w in here) / len(here):12.1%}{sum(sort_of.get(w) == 'new' for w in here) / len(here):10.1%}")
    for kind in ("one sign changed", "both", "two common words", "new"):
        some = [w for w, k in sort_of.items() if k == kind]
        out.append(f"{kind}: " + " ".join(rng.sample(some, 40)))
    SINGLES_OUT.write_text("\n".join(out) + "\n", encoding="utf8")
    print("\n".join(out))


def inner(t):
    """inside a line that isn't the first of its paragraph: neither its first nor its last word"""
    return not t.para_start and t.line_pos not in ("first", "last", "only")


def inside():
    """the calm core of the text, without first lines and line edges, beside as many words of the whole text and of Chinese"""
    rng = random.Random(SEED)
    toks = [t for t in tokens() if t.locus == "P" and t.word.isalpha()]
    out = [f"{'text':44}{'words':>7}{'kinds':>7}{'bits':>7}{'once':>6}{'top 100':>9}{'80 % of words by':>18}{'joints':>8}{'bound':>7}   strongest"]

    def row(name, words, joints):
        counts, reached, needed = Counter(words), 0, 0
        for _, n in counts.most_common():
            reached, needed = reached + n, needed + 1
            if reached >= .8 * len(words):
                break
        bits = -sum(c / len(words) * math.log2(c / len(words)) for c in counts.values())
        bound, _ = joints_beyond(joints, rng)
        out.append(f"{name:44}{len(words):7}{len(counts):7}{bits:7.2f}{sum(c == 1 for c in counts.values()) / len(counts):6.0%}{sum(c for _, c in counts.most_common(100)) / len(words):9.0%}{needed:>12} kinds{len(joints):8}{len(bound):7}   "
                   + ", ".join(f"{a} {b} {n}/{e:.0f}" for _, (a, b), n, e in bound[:12]))
        print(out[-1], flush=True)

    def beside(some, form=str):
        return [(form(a.word), form(b.word), (a.I + a.L, *group_of(form(a.word), form(b.word), 2))) for a, b in zip(some, some[1:]) if (a.folio, a.line) == (b.folio, b.line) and not b.after_gap]
    core = [t for t in toks if inner(t)]
    edge = [t for t in toks if not inner(t)]
    row("whole text, as many words", [t.word for t in rng.sample(toks, len(core))], beside(toks)[:len(beside(core))])
    row("first lines and line edges", [t.word for t in edge], beside(edge))
    row("inside the lines", [t.word for t in core], beside(core))
    row("inside the lines, loosely spelled", [loose(t.word) for t in core], beside(core, loose))
    for language in "AB":
        some = [t for t in core if t.L == language]
        row(f"inside the lines, Currier {language}", [t.word for t in some], beside(some))
    for book in CONTROL_TEXTS:
        units = by_ear(book)
        for rounds, name in enumerate(("syllables", "joined once", "joined twice")):
            words = units[:len(core)]
            row(f"{book} by ear, {name}", words, [(a, b, (i // (CONTROL_PAGE * CONTROL_SECTION), a[-1], b[0])) for i, (a, b) in enumerate(zip(words, words[1:])) if (i + 1) % CONTROL_LINE])
            units = joined_words(units, rng)
    INSIDE_OUT.write_text("\n".join(out) + "\n", encoding="utf8")


def common_words():
    """the commonest words among themselves: which seek and which avoid each other, with and without the joining rules, beside the commonest Chinese syllables and words"""
    rng = random.Random(SEED)
    toks, _ = voynich_joints()
    core = [t for t in toks if inner(t)]
    out = []

    def table(name, joints):
        """joints (first, second, section): expected from the counts inside a section, then inside a section with last sign and opening kept"""
        counts = Counter(w for a, b, _ in joints for w in (a, b))
        common = {w for w, _ in counts.most_common(TOP_COMMON)}
        cells = []
        for keep_joint in (False, True):
            groups = defaultdict(list)
            for a, b, section in joints:
                groups[(section, *(group_of(a, b, 2) if keep_joint else ()))].append((a, b))
            expected, found = Counter(), Counter((a, b) for a, b, _ in joints if a in common and b in common)
            for rows in groups.values():
                firsts, seconds = (Counter(w for w in side if w in common) for side in zip(*rows))
                for a, n in firsts.items():
                    for b, m in seconds.items():
                        expected[a, b] += n * m / len(rows)
            likely = [pair for pair, e in expected.items() if e >= MIN_EXPECTED and pair[0] != pair[1]]
            strength = {pair: (found[pair] - expected[pair]) / expected[pair] ** .5 for pair in likely}
            cells.append((len(likely), sum(z * z for z in strength.values()) / max(len(likely), 1), sum(found[p] >= 2 * expected[p] for p in likely) / max(len(likely), 1), sum(found[p] <= expected[p] / 2 for p in likely) / max(len(likely), 1),
                          sorted(strength, key=strength.get), found, expected))
        for label, (number, spread, double, half, order, found, expected) in zip(("free", "joining rules kept"), cells):
            out.append(f"{name:36}{label:>20}{number:7}{spread:9.2f}{double:9.0%}{half:7.0%}")
            for word, some in (("seek", order[::-1]), ("avoid", order)):
                out.append(f"      {word}: " + ", ".join(f"{a} {b} {found[a, b]}/{expected[a, b]:.0f}" for a, b in some[:14]))
        print("\n".join(out[-6:]), flush=True)
    out.append(f"{f'the {TOP_COMMON} commonest among themselves':36}{'':>20}{'pairs':>7}{'spread':>9}{'double':>9}{'half':>7}   (spread 1 = chance)")
    print(out[0])
    voynich = [(a, b) for a, b in zip(core, core[1:]) if (a.folio, a.line) == (b.folio, b.line) and not b.after_gap]
    table("Voynich, inside the lines", [(a.word, b.word, a.I + a.L) for a, b in voynich])
    for language in "AB":
        table(f"Voynich {language}, inside the lines", [(a.word, b.word, a.I) for a, b in voynich if a.L == language])
    for book in CONTROL_TEXTS:
        units = by_ear(book)
        for name in ("syllables", "joined once", "joined twice"):
            words = units[:len(core)]
            table(f"{book}, {name}", [(a, b, i // (CONTROL_PAGE * CONTROL_SECTION)) for i, (a, b) in enumerate(zip(words, words[1:])) if (i + 1) % CONTROL_LINE])
            units = joined_words(units, rng)
    COMMON_OUT.write_text("\n".join(out) + "\n", encoding="utf8")


def sources(least_page=0):
    """running texts as rows of (page, section, line's words): Voynich A and B, Chinese by ear in syllables and whole words, cut into pages and lines of the same size"""
    toks = [t for t in tokens() if t.locus == "P" and t.word.isalpha()]
    lines = defaultdict(list)
    for t in toks:
        lines[t.L, t.I, t.folio, t.line].append(t.word)
    texts = {f"Voynich {language}": [(folio, section, row) for (kind, section, folio, _), row in lines.items() if kind == language] for language in "AB"}
    rng = random.Random(SEED)
    for book in CONTROL_TEXTS:
        units = by_ear(book)
        for name in ("syllables", "joined once", "joined twice"):
            words = units[:len(toks)]
            texts[f"{book}, {name}"] = [(i // CONTROL_PAGE, i // (CONTROL_PAGE * CONTROL_SECTION), words[i:i + CONTROL_LINE]) for i in range(0, len(words), CONTROL_LINE)]
            units = joined_words(units, rng)
    sizes = Counter()
    for name, rows in texts.items():
        for page, _, row in rows:
            sizes[name, page] += len(row)
    return {name: [r for r in rows if sizes[name, r[0]] >= least_page] for name, rows in texts.items()}


def distant():
    """do common words keep company with the second, third … word after them? Expected from the words of the same page; for the next word the joining rules are kept as well"""
    rng = random.Random(SEED)
    out = [f"spread of found against expected among the {TOP_COMMON} commonest words, by distance in the line, other order of the page's words in brackets; 1 = chance", f"{'':28}" + "".join(f"{d:>14}" for d in range(1, FAR_REACH + 1)) + f"{'next, rules kept':>20}"]

    def spread(joints, common):
        groups = defaultdict(list)
        for a, b, group in joints:
            groups[group].append((a, b))
        expected, found = Counter(), Counter((a, b) for a, b, _ in joints if a in common and b in common)
        for rows in groups.values():
            firsts, seconds = (Counter(w for w in side if w in common) for side in zip(*rows))
            for a, n in firsts.items():
                for b, m in seconds.items():
                    expected[a, b] += n * m / len(rows)
        likely = [p for p, e in expected.items() if e >= MIN_EXPECTED and p[0] != p[1]]
        strength = {p: (found[p] - expected[p]) / expected[p] ** .5 for p in likely}
        return sum(z * z for z in strength.values()) / max(len(likely), 1), sorted(((z, p, found[p], expected[p]) for p, z in strength.items()), reverse=True)

    def dealt(joints):
        groups = defaultdict(list)
        for a, b, group in joints:
            groups[group].append((a, b))
        return [(a, b, g) for g, rows in groups.items() for a, (_, b) in zip(rng.sample([a for a, _ in rows], len(rows)), rows)]
    for name, texts in sources().items():
        common = {w for w, _ in Counter(w for _, _, row in texts for w in row).most_common(TOP_COMMON)}
        cells, listed = [], []
        for distance in range(1, FAR_REACH + 1):
            joints = [(a, b, page) for page, _, row in texts for a, b in zip(row, row[distance:])]
            value, order = spread(joints, common)
            cells.append(f"{value:6.2f} ({spread(dealt(joints), common)[0]:4.2f})")
            if distance in (2, 3):
                listed.append(f"      {distance} on: " + ", ".join(f"{a} … {b} {n}/{e:.0f}" for _, (a, b), n, e in order[:10]) + "   never or seldom: " + ", ".join(f"{a} … {b} {n}/{e:.0f}" for _, (a, b), n, e in order[:-7:-1]))
        kept = [(a, b, (page, *group_of(a, b, 2))) for page, _, row in texts for a, b in zip(row, row[1:])]
        out += [f"{name:28}" + "".join(f"{c:>14}" for c in cells) + f"{spread(kept, common)[0]:13.2f} ({spread(dealt(kept), common)[0]:4.2f})", *listed]
        print("\n".join(out[-3:]), flush=True)
    DISTANT_OUT.write_text("\n".join(out) + "\n", encoding="utf8")


def page_company():
    """which common words gather on some pages of a section, beyond the page's lean to an ending (and opening), and which gather on the same pages?"""
    rng = random.Random(SEED)
    out = [f"{'':28}{'kept':>20}{'words':>7}{'clumping':>10}{'chance':>8}{'pairs':>9}{'chance':>8}   (clumping 1 = spread evenly; pairs = share of word pairs that go together or apart beyond 2 deviations)"]

    def classes(word, level):
        return (ENDING.search(word)[0], OPENING.match(word)[0])[:level]

    def measure(rows, level, common):
        """rows (page, section, word) → a word's clumping over pages and the pairs that share them"""
        whole, page_class, section_word = Counter(), Counter(), Counter()
        for page, section, w in rows:
            whole[section, classes(w, level)] += 1
            page_class[page, section, classes(w, level)] += 1
            section_word[section, w] += 1
        here = Counter((page, w) for page, _, w in rows)
        gaps = {w: {} for w in common}
        for (page, section, kind), n in page_class.items():
            for w in common:
                if classes(w, level) == kind and (share := section_word[section, w] / whole[section, kind]) and share < CLASS_MOST and n * share >= PAGE_EXPECTED:
                    gaps[w][page] = (here[page, w] - n * share) / (n * share * (1 - share)) ** .5
        clump = {w: sum(z * z for z in g.values()) / len(g) for w, g in gaps.items() if len(g) >= 8}
        together = {}
        for a, b in combinations(sorted(clump), 2):
            if classes(a, 1) != classes(b, 1) and len(shared := gaps[a].keys() & gaps[b].keys()) >= 15:
                x, y = ([gaps[w][p] for p in shared] for w in (a, b))
                size = (sum(v * v for v in x) * sum(v * v for v in y)) ** .5
                together[a, b] = sum(v * u for v, u in zip(x, y)) / size * len(shared) ** .5
        return clump, together, here
    for name, texts in sources(PAGE_LEAST).items():
        rows = [(page, section, w) for page, section, row in texts for w in row]
        common = {w for w, _ in Counter(w for _, _, w in rows).most_common(TOP_COMMON)}
        for level, label in enumerate(("nothing", "ending", "ending, opening")):
            clump, together, here = measure(rows, level, common)
            groups = defaultdict(list)
            for i, (_, section, w) in enumerate(rows):
                groups[section, classes(w, level)].append(i)
            stirred = list(rows)
            for places in groups.values():
                for i, j in zip(places, rng.sample(places, len(places))):
                    stirred[i] = (*rows[i][:2], rows[j][2])
            even, by_chance, _ = measure(stirred, level, common)

            def mean(values):
                return sum(values) / max(len(values), 1)

            def strong(pairs):
                return mean([abs(z) > 2 for z in pairs.values()])
            out.append(f"{name:28}{label:>20}{len(clump):7}{mean(list(clump.values())):10.2f}{mean(list(even.values())):8.2f}{strong(together):9.1%}{strong(by_chance):8.1%}")
            if level:
                best = sorted(clump, key=clump.get, reverse=True)[:12]
                out.append("      gather most: " + ", ".join(f"{w} {clump[w]:.1f} ({', '.join(f'{p} {n}' for (p, x), n in here.most_common() if x == w and n > 2)[:40]})" for w in best))
                order = sorted(together, key=together.get, reverse=True)
                out.append("      same pages: " + ", ".join(f"{a} {b} {together[a, b]:+.1f}" for a, b in order[:14]) + "   apart: " + ", ".join(f"{a} {b} {together[a, b]:+.1f}" for a, b in order[:-9:-1]))
        print("\n".join(out[-7:]), flush=True)
    PAGES_OUT.write_text("\n".join(out) + "\n", encoding="utf8")


def informed(pairs):
    """bits the first of a pair tells about the second"""
    both, first, second, n = Counter(pairs), Counter(a for a, _ in pairs), Counter(b for _, b in pairs), len(pairs)
    return sum(c / n * math.log2(c * n / first[a] / second[b]) for (a, b), c in both.items())


def one_sign():
    """one part of every word as a row of signs of its own: does it have an order, beyond the words that share a line? Against the same lines with their words in another order"""
    rng = random.Random(SEED)
    out = [f"thousandths of a bit one word's part tells about the same part of a later word, above {FREEDOM_DEALS} other orders of each line; z in brackets", f"{'':26}{'part':>28}" + "".join(f"{f'{d} on':>16}" for d in range(1, SIGN_REACH + 1))]
    for name, texts in sources().items():
        if "joined" in name:
            continue
        lines = [row for _, _, row in texts]
        dealt = [[rng.sample(row, len(row)) for row in lines] for _ in range(FREEDOM_DEALS)]
        for part, take in (TAKEN if name.startswith("Voynich") else SYLLABLE_PARTS).items():
            taken = {w: take(w) for row in lines for w in row}
            cells = []
            for d in range(1, SIGN_REACH + 1):
                def value(rows):
                    return informed([(taken[a], taken[b]) for row in rows for a, b in zip(row, row[d:])])
                chance = [value(rows) for rows in dealt]
                mean = sum(chance) / len(chance)
                off = (sum((c - mean) ** 2 for c in chance) / len(chance)) ** .5
                cells.append(f"{1000 * (value(lines) - mean):7.1f} ({(value(lines) - mean) / off:5.1f})")
            out.append(f"{name:26}{part:>28}" + "".join(f"{c:>16}" for c in cells))
            print(out[-1], flush=True)
    ONE_SIGN_OUT.write_text("\n".join(out) + "\n", encoding="utf8")


def down():
    """the words in another reading order: every second, third … sixtieth word of a page, and the word at the same place one or more lines below"""
    rng = random.Random(SEED)
    out = [f"spread of found against expected among the {TOP_COMMON} commonest words, expected from the words of the same page; other order of the page's words in brackets; 1 = chance"]

    def spread(joints, common):
        groups = defaultdict(list)
        for a, b, group in joints:
            groups[group].append((a, b))
        expected, found = Counter(), Counter((a, b) for a, b, _ in joints if a in common and b in common)
        for rows in groups.values():
            firsts, seconds = (Counter(w for w in side if w in common) for side in zip(*rows))
            for a, n in firsts.items():
                for b, m in seconds.items():
                    expected[a, b] += n * m / len(rows)
        likely = [p for p, e in expected.items() if e >= MIN_EXPECTED and p[0] != p[1]]
        return sum((found[p] - expected[p]) ** 2 / expected[p] for p in likely) / max(len(likely), 1), len(likely)
    for name, texts in sources().items():
        if name == "Voynich A" or "joined twice" in name:
            continue
        pages = defaultdict(list)
        for page, _, row in texts:
            pages[page].append(row)
        common = {w for w, _ in Counter(w for rows in pages.values() for row in rows for w in row).most_common(TOP_COMMON)}
        mixed = {}
        for page, rows in pages.items():
            words = iter(rng.sample([w for row in rows for w in row], sum(map(len, rows))))
            mixed[page] = [[next(words) for _ in row] for row in rows]

        def apart(book, d):
            return [(a, b, page) for page, rows in book.items() for words in [[w for row in rows for w in row]] for a, b in zip(words, words[d:])]

        def below(book, d, from_end=False):
            return [(a, b, page) for page, rows in book.items() for upper, lower in zip(rows, rows[d:]) for a, b in (zip(upper[::-1], lower[::-1]) if from_end else zip(upper, lower))]
        values = {d: (*spread(apart(pages, d), common), spread(apart(mixed, d), common)[0]) for d in range(1, DOWN_REACH + 1)}
        out.append(f"\n{name}, pairs judged {values[2][1]}\n  words on: " + "  ".join(f"{d}: {v:.2f} ({c:.2f})" for d, (v, _, c) in values.items()))
        out.append("  same place, lines below, counted from the left: " + "  ".join(f"{d}: {spread(below(pages, d), common)[0]:.2f} ({spread(below(mixed, d), common)[0]:.2f})" for d in range(1, 7)))
        out.append("  the same, counted from the right: " + "  ".join(f"{d}: {spread(below(pages, d, True), common)[0]:.2f} ({spread(below(mixed, d, True), common)[0]:.2f})" for d in range(1, 7)))
        print("\n".join(out[-3:]), flush=True)
    DOWN_OUT.write_text("\n".join(out) + "\n", encoding="utf8")


def places():
    """a word as a code number: how many digits' worth is in it, how many values has each place, are the places free of each other? Beside numbers of three digits"""
    rng = random.Random(SEED)
    toks = [t for t in tokens() if t.locus == "P" and t.word.isalpha()]
    core = [t for t in toks if inner(t)]
    texts = {"Voynich": [t.word for t in toks], "Voynich, inside the lines": [t.word for t in core], "the same, loosely spelled": [loose(t.word) for t in core],
             **{f"inside the lines, Currier {x}": [t.word for t in core if t.L == x] for x in "AB"}}
    rows = {name: [WORD_PLACES.match(w).groups() for w in words] for name, words in texts.items()}
    size = len(core)
    rows["numbers 000 to 999, all alike"] = [tuple(f"{rng.randrange(1000):03}") for _ in range(size)]
    rows["the same, small numbers commoner (1/n)"] = [tuple(f"{n:03}") for n in rng.choices(range(1000), [1 / (n + 1) for n in range(1000)], k=size)]
    order = rng.sample(range(1000), 1000)
    rows["code numbers for words, shuffled (1/n)"] = [tuple(f"{order[n]:03}") for n in rng.choices(range(1000), [1 / (n + 1) for n in range(1000)], k=size)]

    def bits(values):
        counts = Counter(values)
        return -sum(c / len(values) * math.log2(c / len(values)) for c in counts.values())

    def values_for(values, part=.95):
        reached, needed = 0, 0
        for _, n in Counter(values).most_common():
            reached, needed = reached + n, needed + 1
            if reached >= part * len(values):
                return needed
    out = [f"{'':42}{'bits':>6}{'digits':>8}   {'front: bits, values':>20}{'middle':>14}{'ending':>14}   shared bits: front-middle, middle-ending, front-ending (by chance)    parts free: sum of bits - bits"]
    for name, words in rows.items():
        whole = bits(words)
        parts = list(zip(*words))
        shared = []
        for a, b in ((0, 1), (1, 2), (0, 2)):
            chance = informed(list(zip(parts[a], rng.sample(parts[b], len(parts[b])))))
            shared.append(f"{informed(list(zip(parts[a], parts[b]))):.2f} ({chance:.2f})")
        out.append(f"{name:42}{whole:6.2f}{whole / DIGIT_BITS:8.2f}   " + "".join(f"{bits(p):8.2f} {values_for(p):5}" for p in parts) + f"      {'  '.join(shared)}    {sum(map(bits, parts)) - whole:6.2f}")
    for i, place in enumerate(("front", "middle", "ending")):
        counts = Counter(row[i] or "none" for row in rows["Voynich, inside the lines"])
        out.append(f"{place}: " + ", ".join(f"{v} {n / size:.0%}" for v, n in counts.most_common(24)))
    PLACES_OUT.write_text("\n".join(out) + "\n", encoding="utf8")
    print("\n".join(out))


def freedom():
    """how many spellings must every word or syllable have before its fixed pairs vanish, and what do the word counts look like then?"""
    from ring_dot_vowels import german_words
    from ring_syllables import LATIN_WORDS
    from scribal_ties import GERMAN_SYLLABLE, INITIAL_V_AS_U, SYLLABLE, syllabified
    rng = random.Random(SEED)
    toks, _ = voynich_joints()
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
    if "--places" in sys.argv:
        sys.exit(places())
    if "--one-sign" in sys.argv:
        sys.exit(one_sign())
    if "--down" in sys.argv:
        sys.exit(down())
    if "--distant" in sys.argv:
        sys.exit(distant())
    if "--pages" in sys.argv:
        sys.exit(page_company())
    if "--inside" in sys.argv:
        sys.exit(inside())
    if "--common" in sys.argv:
        sys.exit(common_words())
    if "--merged" in sys.argv:
        sys.exit(merged())
    if "--singles" in sys.argv:
        sys.exit(singles())
    if "--rare-free" in sys.argv:
        sys.exit(rare_free())
    if "--numbers" in sys.argv:
        sys.exit(numbers())
    if "--changed-copies" in sys.argv:
        sys.exit(changed_copies())
    if "--best-loose" in sys.argv:
        sys.exit(best_loose())
    if "--loose" in sys.argv:
        sys.exit(loose_link())
    if "--cuts" in sys.argv:
        sys.exit(irregular_cuts())
    if "--whole-words" in sys.argv:
        sys.exit(whole_words())
    if "--poems" in sys.argv:
        sys.exit(poems())
    if "--canon" in sys.argv:
        sys.exit(canon())
    if "--spells" in sys.argv:
        sys.exit(spells())
    if "--lists" in sys.argv:
        sys.exit(lists())
    if "--freedom" in sys.argv:
        sys.exit(freedom())
    if "--beyond-rules" in sys.argv:
        sys.exit(beyond_rules())
    voynich()
    chinese()
    written_by_sound()
    most_attracted()
