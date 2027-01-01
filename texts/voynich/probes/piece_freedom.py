"""How freely do the two pieces of a word combine? In a language the first half of a word limits the second (Latin
domi- takes few endings); in a list code or a number notation the halves are independent. Voynich words of exactly two
pieces (cut after l, r, y inside the word) against two-syllable words of the Latin Bible, equally many, same measure:
mutual information between first and second half, minus the same after dealing the second halves out again among
words with the same join (last sign of half 1 + first sign of half 2). Reported also as a share of the second half's
entropy, so inventories of different size compare. First halves of one sign are left out (partner): when half 1 is only
l, r or y the join keeps all of it and the net link is zero by construction. Also given: net of a plain re-deal (the join
itself may carry the rule) and the same on word types, since a few words rule the tokens."""
import math
import random
import re
import sys
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

import numpy as np

from across_lines import CANON_TWINS, sound_of
from bath_homophones import TEXTS
from pair_attraction import CANON_KINDS, CONTROL_LINE, CONTROL_TEXTS, CUT_BOOKS, book_text, by_ear, joints_beyond, linked_speech, spelled_units
from voynich_corpus import split_prefix, tokens
from word_edges import FUZHOU, FUZHOU_VOWELS

UNIT = re.compile(r"ch|sh|e+|i*n|i+|.")
CUTS = {"l", "r", "y"}
LATIN = Path(__file__).resolve().parent / "data" / "latin"
VOWEL_GROUP = re.compile(r"[aeiouyæœ]+")
ROUNDS = 50
SEED = 17
CUT_SAMPLE, CUT_DEALS = 10000, 60
JOINED_SIGNS, JOIN_STEPS = 24, 12
KNOWN_JOININGS = {
    "Chinese": {"planted, undone": lambda u: u.strip("':")},
    "Voynich": {"k t ch sh e i": lambda u: {"t": "k", "sh": "ch"}.get(u, re.sub(r"(e|i)+", r"\1", u)),
                "k t only": lambda u: {"t": "k"}.get(u, u), "ch sh only": lambda u: {"sh": "ch"}.get(u, u),
                "l r": lambda u: {"r": "l"}.get(u, u), "all n r l": lambda u: "l" if u in ("r", "l") or u[-1] == "n" else u}}
RETURN_SPELLINGS = (1, 2, 4, 8)
RETURNS_HEAD = "equal joints found / chance, section held | page held; in each: touching sounds held (all leaves, odd, even), then the place alone held (all words, without the 30 commonest)\n" + f"{'text':44}{'joints':>8}{'words':>7}"
EDGES_OFF = ((1, 0), (0, 1), (1, 1), (2, 1), (1, 2))  # signs
PLACES_ON, LINES_BELOW, ORDER_LINES = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 20, 30), (1, 2, 3, 4, 5, 6), 20
LINE_SHIFTS = (("lines below", 0, False), ("lines below, one place left", -1, False), ("lines below, one place right", 1, False), ("lines below, from the line's end", 0, True))
LEFT_OUT = 30  # commonest words
PLACES = (400, 20)  # lines in a section, lines on a page
KINDS = (*TEXTS, "buddhist", "dharani", "verse", "Tang poems", "star song", *CANON_KINDS)
PLANTED_CHANGED, PLANTED_SECTION, PLANTED_LEAF = 0.35, 1200, 40  # share of changed first sounds; lines
LINKED_SIZE, LINKED_SPELLINGS, CUT_SIGNS = 33000, (1, 2, 4), 8
LINKED_CUTS = {"two syllables in every third word": (1, 1, 2), "two syllables in every second word": (1, 2)}
LATIN_ENDINGS = sorted("a ae am arum as is us i o um orum os em e es ibus it at et unt ant ent".split(), key=len, reverse=True)
COMMON_STEMS = 15
FREE_PIECES = ("al", "dal", "kal", "ar", "chol", "tal", "tol", "pol")
SHOWN_FOLLOWERS = 8
MIN_FIRST = 2  # signs (Voynich units) or letters (Latin) in the first half


def voynich_halves():
    out = []
    for t in tokens():
        if t.locus != "P":
            continue
        units = UNIT.findall(split_prefix(t.word)[1])
        cuts = [i for i, u in enumerate(units[:-1]) if u in CUTS]
        if len(cuts) == 1:
            i = cuts[0] + 1
            if i >= MIN_FIRST:
                out.append(("".join(units[:i]), "".join(units[i:])))
    return out


def latin_words():
    for path in sorted(LATIN.glob("*.html")):
        text = re.sub(r"<[^>]+>", " ", path.read_text()).lower()
        yield from re.findall(r"[a-zæœ]+", text)


def syllables_of_two(word):
    """V-CV and VC-CV split for words with exactly two vowel groups (qu and gu count as consonants)"""
    plain = word.replace("qu", "q").replace("gu", "g")
    groups = list(VOWEL_GROUP.finditer(plain))
    if len(groups) != 2:
        return None
    between = plain[groups[0].end():groups[1].start()]
    cut = groups[0].end() + max(len(between) - 1, 0)
    return plain[:cut], plain[cut:]


def latin_halves():
    return [h for w in latin_words() if (h := syllables_of_two(w)) and len(h[0]) >= MIN_FIRST]


def latin_stem_endings():
    """stem + longest ending from a fixed case/verb list, stems of at least MIN_FIRST letters (partner)"""
    out = []
    for w in latin_words():
        ending = next((e for e in LATIN_ENDINGS if w.endswith(e) and len(w) - len(e) >= MIN_FIRST), None)
        if ending:
            out.append((w[:-len(ending)], ending))
    return out


def endings_per_stem(name, pairs):
    endings = defaultdict(Counter)
    for a, b in pairs:
        endings[a][b] += 1
    common = sorted(endings, key=lambda a: -sum(endings[a].values()))[:COMMON_STEMS]
    mean = sum(len(endings[a]) for a in common) / len(common)
    print(f"  {name}: different endings per common first half, mean {mean:.1f} of {len(set(b for _, b in pairs))}: " + "  ".join(
        f"{a}({sum(endings[a].values())}):{len(endings[a])}" for a in common))


def free_piece_pairs():
    """(piece, next word without its prefix) where the piece stands as a word of its own, same line"""
    out, previous = [], None
    for t in tokens():
        if t.locus == "P" and previous is not None and previous.word in FREE_PIECES and t.line_pos not in ("first", "only"):
            if body := split_prefix(t.word)[1]:
                out.append((previous.word, body))
        previous = t if t.locus == "P" else None
    return out


def cosine(a, b):
    return sum(a[k] * b[k] for k in a) / math.sqrt(sum(v * v for v in a.values()) * sum(v * v for v in b.values()))


def inside_against_free(voynich, rng):
    inside = [pair for pair in voynich if pair[0] in FREE_PIECES]
    free = free_piece_pairs()
    n = min(len(inside), len(free))
    print(f"\nThe same first pieces inside a word and standing free before the next word ({n} each)")
    report("inside a word", rng.sample(inside, n), rng)
    report("free, next word in the line", rng.sample(free, n), rng)
    for piece in FREE_PIECES:
        a, b = Counter(x for p, x in inside if p == piece), Counter(x for p, x in free if p == piece)
        if not a or not b:
            continue
        print(f"  {piece:5} inside {sum(a.values()):4} free {sum(b.values()):4}  cosine {cosine(a, b):.2f}")
        print("        inside: " + "  ".join(f"{x} {c}" for x, c in a.most_common(SHOWN_FOLLOWERS)))
        print("        free:   " + "  ".join(f"{x} {c}" for x, c in b.most_common(SHOWN_FOLLOWERS)))


def mutual_information(pairs):
    joint = Counter(pairs)
    left, right = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    n = len(pairs)
    return sum(c / n * math.log2(c * n / (left[a] * right[b])) for (a, b), c in joint.items())


def entropy(values):
    counts, n = Counter(values), len(values)
    return -sum(c / n * math.log2(c / n) for c in counts.values())


def dealt(pairs, rng, keep_join=True):
    groups = defaultdict(list)
    for i, (a, b) in enumerate(pairs):
        groups[(a[-1], b[0]) if keep_join else None].append(i)
    seconds = [b for _, b in pairs]
    for members in groups.values():
        values = [seconds[i] for i in members]
        rng.shuffle(values)
        for i, v in zip(members, values):
            seconds[i] = v
    return list(zip((a for a, _ in pairs), seconds))


def report(name, pairs, rng):
    real = mutual_information(pairs)
    h2 = entropy([b for _, b in pairs])
    firsts, seconds = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    cells = []
    for label, keep in (("join kept", True), ("plain re-deal", False)):
        chance = sum(mutual_information(dealt(pairs, rng, keep)) for _ in range(ROUNDS)) / ROUNDS
        cells.append(f"{label}: net {real - chance:+.3f} = {(real - chance) / h2:5.1%}")
    print(f"{name:34} {len(pairs):6}  {len(firsts):5} first / {len(seconds):5} second halves  MI {real:.3f}  H(second) {h2:.2f}  "
          + "   ".join(cells))
    print(f"{'':28} commonest: " + "  ".join(f"{a}+{b} {c}" for (a, b), c in Counter(pairs).most_common(10)))


def sign_chain(words, rng):
    """as many made-up words, every unit drawn after the two before it: only the local sign rules of real words"""
    follow = defaultdict(list)
    for w in words:
        padded = ["^", "^", *w, "$"]
        for k in range(len(padded) - 2):
            follow[padded[k], padded[k + 1]].append(padded[k + 2])
    out = []
    for _ in words:
        made = ["^", "^"]
        while (unit := rng.choice(follow[made[-2], made[-1]])) != "$":
            made.append(unit)
        out.append(made[2:])
    return out


def every_cut():
    """cut the word after its first, second … or before its last, second last … unit, or after one kind of sign: do the halves bind anywhere more than local sign rules give?"""
    rng = random.Random(SEED)
    words = [UNIT.findall(split_prefix(t.word)[1]) for t in tokens() if t.locus == "P" and t.word.isalpha()]
    whole = [UNIT.findall(t.word) for t in tokens() if t.locus == "P" and t.word.isalpha()]
    rules = {f"after unit {k}": lambda w, k=k: k for k in (1, 2, 3)} | {f"before the last {k}": lambda w, k=k: len(w) - k for k in (1, 2, 3)}
    rules |= {f"after the first {name}": lambda w, signs=signs: next((i + 1 for i, u in enumerate(w) if u[0] in signs), 0)
              for name, signs in (("l r y", "lry"), ("tall sign", "ktpf"), ("ch sh", "cs"), ("e", "e"), ("o a", "oa"), ("d", "d"), ("l", "l"), ("r", "r"), ("y", "y"), ("o", "o"), ("s", "s"))}
    for source, real in (("front mark off", words), ("whole word", whole)):
        cut_by(rules, source, real, sign_chain(real, rng), rng)


def cut_by(rules, source, real, made, rng):
    """words as lists of units, cut by every rule: bound pairs of halves in the real words beside made-up ones"""
    print(f"\n{source}: bound pairs of halves, join kept: real words / made-up words (share of the words cut)")
    for name, rule in rules.items():
        cells = []
        for material in (real, made):
            halves = [(w[:i], w[i:]) for w in material if 0 < (i := rule(w)) < len(w)]
            sample = rng.sample(halves, min(len(halves), CUT_SAMPLE))
            if not sample:
                break
            bound, chance = joints_beyond([("".join(a), "".join(b), (a[-1], b[0])) for a, b in sample], rng, CUT_DEALS)
            cells.append((len(sample), len(bound), sum(r[2] - r[3] for r in bound) / len(sample), bound))
        else:
            (n, r, share, bound), (_, m, made_share, _) = cells
            print(f"  {name:24}{n:6} words  {r:4} / {m:4}   ({share:5.1%} / {made_share:5.1%})   " + "  ".join(f"{a}+{b} {c}/{e:.0f}" for _, (a, b), c, e in bound[:6]))


def linked_cuts():
    """Chinese speech with changed first sounds, two syllables in some words by chance, every syllable in a few spellings: cut by the same kinds of rules, do its halves bind more than the Voynich's?"""
    rng = random.Random(SEED)
    for cut_as, lengths in LINKED_CUTS.items():
        rows = linked_speech("黃帝內經", LINKED_SIZE, lengths, rng)
        for amount in LINKED_SPELLINGS:
            words, joints = [], {}
            for word in (word for row in rows for word in row):
                units = [spelled_units(syllable, amount, rng) for syllable in word]
                words.append([u for syllable in units for u in syllable])
                joints[id(words[-1])] = len(units[0]) if len(units) == 2 else 0
            common = [u for u, _ in Counter(u[0] for w in words for u in w).most_common(CUT_SIGNS)]
            rules = {"between the syllables": lambda w, joints=joints: joints.get(id(w), 0)}
            rules |= {f"after unit {k}": lambda w, k=k: k for k in (1, 2, 3)} | {f"before the last {k}": lambda w, k=k: len(w) - k for k in (1, 2, 3)}
            rules |= {f"after the first {sign}": lambda w, sign=sign: next((i + 1 for i, u in enumerate(w) if u[0] == sign), 0) for sign in common}
            made = sign_chain(words, rng)
            cut_by({"between the syllables": rules.pop("between the syllables")}, f"{cut_as}, {amount} spellings a syllable, known syllables", words, words, rng)
            cut_by(rules, f"{cut_as}, {amount} spellings a syllable", words, made, rng)


def against_chinese():
    """the two halves of a Voynich word against neighbouring syllables of Chinese books by ear, drawn at random, equally many"""
    rng = random.Random(SEED)
    voynich = voynich_halves()
    sources = {"Voynich halves": voynich} | {f"{book}, neighbours": list(zip(units := by_ear(book), units[1:])) for book in CONTROL_TEXTS}
    for name, pairs in sources.items():
        sample = rng.sample(pairs, min(len(voynich), len(pairs)))
        report(name, sample, rng)
        for label, group in (("join kept", lambda a, b: (a[-1], b[0])), ("plain", lambda a, b: 0)):
            bound, chance = joints_beyond([(a, b, group(a, b)) for a, b in sample], rng)
            print(f"{'':10}bound pairs, {label}: {len(bound)} (chance {chance:.1f}), {sum(r[2] - r[3] for r in bound) / len(sample):.1%} of all; " + "  ".join(f"{a}+{b} {n}/{e:.1f}" for _, (a, b), n, e in bound[:12]))


def returning(kinds, joints, same):
    """do pairs return more often than the joining rules let them when the signs in `same` are read as one? joints = (first word, second word, group) as numbers.
    Pairs of equal joints, found and by chance (every group dealt by itself), and the surplus in deviations; a word beside itself is left out"""
    merged = np.unique(["".join(same.get(u, u) for u in word) for word in kinds], return_inverse=True)[1]
    first, second, group = merged[joints[0]], merged[joints[1]], joints[2]
    _, found = np.unique((first * len(kinds) + second)[first != second], return_counts=True)
    shape, size = (group.max() + 1, merged.max() + 1), np.maximum(np.bincount(group), 1)
    ahead, after = (np.bincount(group * shape[1] + side, minlength=shape[0] * shape[1]).reshape(shape).astype(np.float32) for side in (first, second))
    def across_groups(a, b):  # the two joints in different groups, then in one group, where a word is dealt only once
        share = a / size[:, None]
        every = ((share @ a.T) * (b @ (b / size[:, None]).T)).sum() - ((share * b).sum(0) ** 2).sum()
        apart = ((a * a).sum(1) * (b * b).sum(1) - ((a * b) ** 2).sum(1)) / size ** 2
        twice = a * (a - 1), b * (b - 1)
        within = (twice[0].sum(1) * twice[1].sum(1) - (twice[0] * twice[1]).sum(1)) / np.maximum(size * (size - 1), 1)
        return every - apart.sum() + within.sum()
    chance = across_groups(ahead, after) / 2
    equal = (found * (found - 1)).sum() / 2
    return (equal - chance) / chance ** .5, equal, chance


def joints_for(material, half=None, touching=True):
    """words as numbers for `returning`, dealt among joints of one place, and with the same touching sounds if `touching`; material = (first word, second word, place, half, last sound, first sound)"""
    kinds = sorted({tuple(w) for a, b, *_ in material for w in (a, b)})
    number, groups = {w: k for k, w in enumerate(kinds)}, {}
    return kinds, np.array([(number[tuple(a)], number[tuple(b)], groups.setdefault((place, last, first) if touching else place, len(groups)))
                            for a, b, place, part, last, first in material if half in (None, part)]).T


def voynich_material(place, languages="AB"):
    toks = [t for t in tokens() if t.locus == "P" and t.word.isalpha()]
    return [(units := UNIT.findall(a.word), after := UNIT.findall(b.word), place(a), int("".join(re.findall(r"\d", a.folio)) or 0) % 2, units[-1], after[0])
            for a, b in zip(toks, toks[1:]) if (a.folio, a.line) == (b.folio, b.line) and not b.after_gap and a.L in languages]


def spoken_material(rows, spell, lines_together):
    """lines of Chinese words, every syllable through `spell`; the spelling never changes the sounds that touch"""
    out = []
    for k, row in enumerate(rows):
        written = [[u for syllable in word for u in spell(syllable)] for word in row]
        out += [(a, b, k // lines_together, k // PLANTED_LEAF % 2, x[-1][-1], y[0][0]) for a, b, x, y in zip(written, written[1:], row, row[1:])]
    return out


def returns_row(name, by_place):
    """equal joints found / chance for every way of holding the place: with the touching sounds held (all leaves, odd, even), and with the place alone held (all words; without the commonest, which weigh most)"""
    common = {w for w, _ in Counter(tuple(a) for a, *_ in by_place[0]).most_common(LEFT_OUT)}
    cells = []
    for material in by_place:
        rarer = [joint for joint in material if not common & {tuple(joint[0]), tuple(joint[1])}]
        parts = [returning(*joints_for(*how), {}) for how in ((material,), (material, 1), (material, 0), (material, None, False), (rarer, None, False))]
        cells.append(" ".join(f"{equal / chance:5.2f}" for _, equal, chance in parts))
    print(f"{name:44}{len(material):8}{len({tuple(a) for a, *_ in material}):7}   " + "  |  ".join(cells), flush=True)


def voynich_returns():
    print(RETURNS_HEAD)
    for languages in ("AB", "A", "B"):
        returns_row(f"Voynich {languages}", [voynich_material(place, languages) for place in (lambda t: t.I, lambda t: t.folio)])


def returns():
    """free spelling thins the fixed pairs out, but not the ratio of equal joints, found to chance: how high is it in the Voynich and in Chinese? Page or section held, with the sounds that touch"""
    rng = random.Random(SEED)
    voynich_returns()
    for book, size in CUT_BOOKS.items():
        for lengths in ((1,), (1, 1, 1, 1, 1, 2)):
            rows = linked_speech(book, size, lengths, rng, PLANTED_CHANGED)
            for amount in RETURN_SPELLINGS:
                fixed = random.Random(SEED)
                made = [[[spelled_units(s, amount, fixed) for s in word] for word in line] for line in rows]
                by_place = []
                for together in PLACES:
                    spelled = iter([s for line in made for word in line for s in word])
                    by_place.append(spoken_material(rows, lambda _, spelled=spelled: next(spelled), together))
                returns_row(f"{book}, {'one syllable' if len(lengths) == 1 else 'every sixth word two'}, {amount} spellings", by_place)


def kinds_of_text():
    """which kind of Chinese text has as little order between its words as the Voynich? One syllable a word, one spelling (the number of spellings does not matter, see returns).
    A character without a reading stays as itself, so that no false neighbours come about"""
    rng = random.Random(SEED)
    sound = sound_of(FUZHOU, CANON_TWINS)
    voynich_returns()
    for book in KINDS:
        text = book_text(book)[:CUT_BOOKS["黃帝內經"]]
        words = [[sound(c) or c] for c in text]
        name = f"{book} ({sum(sound(c) is not None for c in text) / len(text):.0%} read)"
        for label, order in ((name, words), ("   dealt anew (control)", rng.sample(words, len(words)))):
            rows = [order[i:i + CONTROL_LINE] for i in range(0, len(order), CONTROL_LINE)]
            returns_row(label, [spoken_material(rows, list, together) for together in PLACES])


def changed_by_neighbour(material, rng):
    """the last sign of every word turned into another one, by a fixed table that looks at the next word's first sign; then that first sign by the last one"""
    lasts, firsts = (sorted({joint[side] for joint in material}) for side in (4, 5))
    last_table = {first: dict(zip(lasts, rng.sample(lasts, len(lasts)))) for first in firsts}
    first_table = {last: dict(zip(firsts, rng.sample(firsts, len(firsts)))) for last in lasts}
    out = []
    for a, b, place, half, last, first in material:
        new_last = last_table[first][last]
        new_first = first_table[new_last][first]
        out.append(([*a[:-1], new_last], [new_first, *b[1:]], place, half, new_last, new_first))
    return out


def without_edges(material, last, first):
    """so many signs taken off the end of the first word and the front of the second: what a neighbour can have changed is gone"""
    return [(a[:len(a) - last], b[first:], *rest) for a, b, *rest in material]


def neighbour_changes():
    """a sign that changes beside the neighbouring word: can it hide the order between words? Planted in Chinese, then looked at with the touching signs taken off"""
    rng = random.Random(SEED)
    print(RETURNS_HEAD)
    rows = linked_speech("黃帝內經", LINKED_SIZE, (1, 1, 1, 1, 1, 2), rng, PLANTED_CHANGED)
    made = [[[spelled_units(s, 4, rng) for s in word] for word in row] for row in rows]
    chinese = []
    for together in PLACES:
        spelled = iter([s for row in made for word in row for s in word])
        chinese.append([(a, b, place, half, a[-1], b[0]) for a, b, place, half, *_ in spoken_material(rows, lambda _, spelled=spelled: next(spelled), together)])
    planted = [changed_by_neighbour(material, random.Random(SEED)) for material in chinese]
    voynich = [voynich_material(place) for place in (lambda t: t.I, lambda t: t.folio)]
    for name, by_place in {"黃帝內經, four spellings": chinese, "  the same, edges changed by the neighbour": planted, "Voynich": voynich}.items():
        returns_row(name, by_place)
        for last, first in EDGES_OFF:
            returns_row(f"     off: {last} at the end, {first} at the front", [without_edges(material, last, first) for material in by_place])


def other_orders():
    """are the words there, but in another reading order? Equal joints, found / chance with the page held, for the word so many places on, and for the word at the same place so many lines below; Tang poems as written, and written down in columns"""
    sound = sound_of(FUZHOU)
    toks = [t for t in tokens() if t.locus == "P" and t.word.isalpha()]
    pages = {}
    for t in toks:
        pages.setdefault(t.folio, {}).setdefault(t.line, []).append(tuple(t.word))
    voynich = [list(lines.values()) for lines in pages.values()]
    said = [tuple(sound(c) or c) for c in book_text("Tang poems")]
    sheet = ORDER_LINES * CONTROL_LINE
    sheets = [said[i:i + sheet] for i in range(0, len(said) - sheet + 1, sheet)]
    poems = [[words[k * CONTROL_LINE:(k + 1) * CONTROL_LINE] for k in range(ORDER_LINES)] for words in sheets]
    columns = [[words[k::ORDER_LINES] for k in range(ORDER_LINES)] for words in sheets]
    zigzag = [[line[::-1] if k % 2 else line for k, line in enumerate(page)] for page in poems]
    every_second = [[line[::2] + line[1::2] for line in page] for page in poems]
    for name, book in {"Voynich": voynich, "Tang poems": poems, "  written in columns": columns, "  every other line backwards": zigzag, "  first every second word of a line": every_second}.items():
        cells = {"places on": [], "lines below": [], "lines below, one place left": [], "lines below, one place right": [], "lines below, from the line's end": []}
        for label, far, pairs in [*(("places on", d, lambda page, d=d: (lambda run: zip(run, run[d:]))([w for line in page for w in line])) for d in PLACES_ON),
                                  *((label, d, lambda page, d=d, shift=shift, back=back: [(x[i], y[-1 - i if back else i + shift]) for x, y in zip(page, page[d:]) for i in range(len(x)) if 0 <= i + shift < len(y)])
                                    for label, shift, back in LINE_SHIFTS for d in LINES_BELOW)]:
            material = [(a, b, n, 0, "", "") for n, page in enumerate(book) for a, b in pairs(page)]
            _, equal, chance = returning(*joints_for(material, touching=False), {})
            cells[label].append(f"{far}: {equal / chance:.2f}")
        print(f"\n{name}, {sum(len(line) for page in book for line in page)} words")
        for label, row in cells.items():
            print(f"   {label:34}" + "  ".join(row), flush=True)


def joinings():
    """which signs must be read as one (or not at all) so that the returning pairs come back? Learnt step by step on the odd leaves, judged on the even ones; Chinese with two double spellings planted shows whether the search finds them"""
    rng = random.Random(SEED)
    rows = linked_speech("黃帝內經", LINKED_SIZE, (1, 1, 1, 1, 1, 2), rng, PLANTED_CHANGED)
    materials = {"Chinese, every syllable in four spellings (marks ' and :)": spoken_material(rows, lambda syllable: twice_double(syllable, rng), PLANTED_SECTION),
                 "Voynich": voynich_material(lambda t: t.I)}
    for name, material in materials.items():
        kinds, joints = joints_for(material)
        half_of = np.array([part for _, _, _, part, *_ in material])
        halves = [joints[:, half_of == half] for half in (1, 0)]
        common = [u for u, n in Counter(u for a, _, *_ in material for u in a).most_common(JOINED_SIGNS)]
        def show(step, same):
            learnt, judged = (returning(kinds, half, same) for half in halves)
            left = len({"".join(same.get(u, u) for u in w) for w in kinds})
            print(f"  {step:18} learnt {learnt[0]:6.1f}   judged {judged[0]:6.1f} (equal joints {judged[1]:.0f}, {judged[1] / judged[2]:.2f} times chance)   {left} different words", flush=True)
            return learnt[0]
        print(f"\n{name}: {len(kinds)} different words, {halves[0].shape[1]} joints learnt, {halves[1].shape[1]} judged; surplus in deviations")
        same, best = {}, show("as written", {})
        for label, known in KNOWN_JOININGS[name[:7]].items():
            show(label, {u: known(u) for w in kinds for u in w})
        for _ in range(JOIN_STEPS):
            tried = []
            for a, b in combinations(["", *common], 2):
                left, right = same.get(a, a), same.get(b, b)
                if left != right:
                    new = {u: left if same.get(u, u) == right else same.get(u, u) for u in {*same, a, b, right}}
                    tried.append((returning(kinds, halves[0], new)[0], a, b, new))
            gain, a, b, new = max(tried, key=lambda t: t[0])
            if gain <= best:
                break
            best, same = gain, new
            show(f"+ {a or 'nothing'} = {b}", same)


def twice_double(syllable, rng):
    """letters of a syllable, its first one with or without the mark ', its last vowel with or without the mark :"""
    vowel = max((i for i, c in enumerate(syllable) if c in FUZHOU_VOWELS), default=len(syllable) - 1)
    return [c + ("'" if i == 0 and rng.random() < .5 else "") + (":" if i == vowel and rng.random() < .5 else "") for i, c in enumerate(syllable)]


def main():
    if "--returns" in sys.argv:
        returns()
        return
    if "--kinds" in sys.argv:
        kinds_of_text()
        return
    if "--neighbour" in sys.argv:
        neighbour_changes()
        return
    if "--orders" in sys.argv:
        other_orders()
        return
    if "--joinings" in sys.argv:
        joinings()
        return
    if "--linked" in sys.argv:
        linked_cuts()
        return
    if "--cuts" in sys.argv:
        every_cut()
        return
    if "--chinese" in sys.argv:
        against_chinese()
        return
    rng = random.Random(SEED)
    voynich, latin = voynich_halves(), latin_halves()
    n = min(len(voynich), len(latin))
    report("Voynich tokens (cut after l r y)", rng.sample(voynich, n), rng)
    report("Latin Bible tokens, two syllables", rng.sample(latin, n), rng)
    stems = latin_stem_endings()
    sample_v, sample_s = rng.sample(voynich, n), rng.sample(stems, n)
    report("Latin Bible tokens, stem + ending", sample_s, rng)
    print()
    endings_per_stem("Voynich", sample_v)
    endings_per_stem("Latin stem + ending", sample_s)
    inside_against_free(voynich, rng)
    voynich_types, latin_types = sorted(set(voynich)), sorted(set(latin))
    n = min(len(voynich_types), len(latin_types))
    print()
    report("Voynich word types", rng.sample(voynich_types, n), rng)
    report("Latin word types", rng.sample(latin_types, n), rng)


if __name__ == "__main__":
    main()
