#!/usr/bin/env python3
"""Which edges of two neighbouring words are tied? (night shift, 2026-12-28)
Idea: if each word is written backwards, the joint of the plain text (end of one word, start of the next) turns up between the START of one
Voynich word and the END of the next; if the whole line is written backwards it stays end-to-start but the roles swap. A shift that carries
over from word to word could also tie start to start or end to end.
Measure: bits above the same words dealt inside their line, for all four pairs of edges (last/first sign of word i, last/first sign of word i+1),
in Currier A and B and in Latin, Bavarian and German recipes as written, with each word reversed, and with the word order of each line reversed.
The languages are cut into lines of LINE words.
Follow-ups (user's choice, 2026-12-28):
"examples": the pairs of ending and next first sign that come most above chance, with glyphs.
"second": is first i -> first i+1 only passed on through the joint? Bits above dealt with the last sign of word i held (and
last i -> last i+1 with the first sign of word i+1 held).
"planted": Latin enciphered with shifts that carry on: by the plain letter before (over the space too), by the cipher letter before
(autokey), and only over the space (the first letter of a word moved by the last plain letter of the word before).
"chinese": Chinese syllables (Journey to the West) in Min, Wu, Hakka, Cantonese and Tang readings, and Tibetan syllables, as words;
with "shifted" too, the Chinese readings enciphered with the same three carried shifts as "planted" (user's choice).
"chinese marks": the Chinese readings with a front piece (one of MARKS, chosen by the last letter of the word before through a fixed dealt
table) put before each syllable, alone and together with the shift by the plain letter before (user's choice).
"chinese soft": the front piece follows the table only in a share of the words (SHARES), else it is free (user's choice).
"chinese fitted": the Voynich's own lean planted: the Chinese final letters matched to the Voynich endings by rank of frequency, and each
front piece (qo-, o-, y-, other) drawn from what the Voynich puts after that ending (user's choice).
"chinese both": as "fitted", but the front piece drawn from what the Voynich puts between that ending before and the word's own
ending: a word shaped from both sides (2026-12-28).
"chinese liaison": Fuzhou Min as it is spoken: inside a phrase the end of a syllable changes the first sound of the next (after a vowel p > β,
t s > l, k h > nothing, ts > ʒ; after ŋ p > m, t s l > n, k h nothing > ŋ, ts > ʒ; after ʔ no change; rules from general knowledge of
the dialect). Phrases of FEET syllables (LINE = the whole line), and the same with the Voynich's lean on top (2026-12-29).
"chinese added": a sound added between two words, as in 啊 = ya, wa, na, nga (from general knowledge): a syllable that starts with a vowel gets y
after a front vowel or a, w after u and o, the nasal again after a nasal, nothing after a stop; medical books, the rule kept in the whole line
(user's choice "What makes the word link", 2026-12-31). With it the Voynich without its front pieces: how much of the link do qo-, o-, y- hold?
"stems": the same stem bare and with a sign in front, at the line start and after each kind of ending: does the front sign look like
a first sound that is kept after a pause and lost inside a phrase (2026-12-29)?
"starts": which pairs of first signs (word i, word i+1) come above or below chance, as counted and with the ending of word i held
(excess = observed - expected, summed over the endings).
"chinese sticky": the soft front piece (30 % by the table), and in STICKS of the words the front piece of the word before again
(user's choice, 2026-12-28: a choice that sticks from word to word).
"pairs": two words for one syllable or letter (night shift, 2026-12-28)? Then the joint inside a pair and the joint between pairs differ, and
they take turns along the line. Bits of the four edges at the odd joints (word 1|2, 3|4 …) and at the even ones (2|3, 4|5 …), counted from
the line's start and from its end, against the words dealt inside their line. Check: Chinese syllables written as two words each,
initial and rime (Hakka).
"ring": do the joints of the Voynich follow the f57v ring? For ending and next first sign that are both ring signs, the excess over chance by
their distance on the ring (next minus last, 13 places), and how much one distance stands out, against rings dealt again (RINGS).
usage: PYTHONPATH=. python3 word_edges.py [examples|stems|second|planted|chinese [shifted|marks|soft|fitted|both|sticky|liaison|added]|ring] > word_edges[_mode].out"""
import random
import sys
from collections import Counter

from far_phrases import hands
from free_spellings import one_sign
from own_or_next import LANGUAGES
from place_tables import bits

SEED, DEALS, LINE = 1, 10, 10
SHOWN, COMMON = 12, 30  # examples: how many pairs, and how often a pair must occur
CHINESE_BOOK = "西遊記"
MARKS = ("Q", "O", "Y", "")  # front pieces like qo-, o-, y- and none
RINGS = 1000
SHARES = (0.1, 0.2, 0.3, 0.5)
STICKS = (0.1, 0.2, 0.4)
STEMS = ("aiin", "ain", "ar", "al", "ol", "or", "chedy", "chey", "chol", "shedy", "kaiin", "keedy")
FEET = ((2,), (1, 2, 3), (1, 2, 3, 4), (LINE,))  # phrase lengths, dealt evenly along the text
FUZHOU_VOWELS = set("aeiouyɛɔøœ")
OPEN_SOUNDS, ROUNDED, NASALS = set("aeiouyɛɔøœəɐɑɒɨɯʉɪʊʌɤæɿʅ"), set("uoɔʊʉ"), set("nmŋ")
FUZHOU = "福州话同音字表2025-5-21.tsv"
INITIALS = {"tsʰ": "C", "ts": "Z", "pʰ": "P", "tʰ": "T", "kʰ": "K"}  # one letter each, so that the first letter is the whole first sound
AFTER_VOWEL = {"p": "β", "P": "β", "t": "l", "T": "l", "s": "l", "k": "", "K": "", "h": "", "Z": "ʒ", "C": "ʒ"}
AFTER_NASAL = {"p": "m", "P": "m", "t": "n", "T": "n", "s": "n", "l": "n", "k": "ŋ", "K": "ŋ", "h": "ŋ", "Z": "ʒ", "C": "ʒ"}
FRONTS = (("qo", "Q"), ("o", "O"), ("y", "Y"))
EDGES = {"first": lambda w: w[0], "last": lambda w: w[-1]}
PAIRS = [("last", "first"), ("first", "last"), ("first", "first"), ("last", "last")]
WRITINGS = {"as written": lambda line: line, "each word backwards": lambda line: [w[::-1] for w in line], "line backwards": lambda line: line[::-1]}


def tied(lines, left, right):
    return bits([(EDGES[left](a), EDGES[right](b)) for line in lines for a, b in zip(line, line[1:])])


def above_dealt(lines, left, right, rng):
    dealt = []
    for _ in range(DEALS):
        shuffled = [rng.sample(line, len(line)) for line in lines]
        dealt.append(tied(shuffled, left, right))
    return 1000 * (tied(lines, left, right) - sum(dealt) / DEALS)


def report(name, lines, rng):
    cells = "  ".join(f"{above_dealt(lines, a, b, rng):7.1f}" for a, b in PAIRS)
    print(f"{name:42} {cells}")


def given(lines, left, right, held):
    """bits that edge `left` of word i tells about edge `right` of word i+1 beyond what `held` (a function of the pair) tells"""
    triples = [(EDGES[left](a), EDGES[right](b), held(a, b)) for line in lines for a, b in zip(line, line[1:])]
    total = 0.0
    for key, count in Counter(h for _, _, h in triples).items():
        total += count / len(triples) * bits([(x, y) for x, y, h in triples if h == key])
    return total


def cut(words):
    words = [w for w in words if w]
    return [words[i:i + LINE] for i in range(0, len(words) - LINE, LINE)]


def voynich():
    return {f"Currier {hand}": [[one_sign(w) for w in line if one_sign(w)] for line in lines.values()] for hand, lines in hands().items()}


def table(texts, rng):
    print(f"millibits above the same words dealt inside the line; columns: {'  '.join(f'{a} i -> {b} i+1' for a, b in PAIRS)}")
    for name, lines in texts.items():
        lines = [line for line in lines if len(line) >= 2]
        for writing, turn in WRITINGS.items():
            report(f"{name}, {writing}", [turn(line) for line in lines], rng)


def examples():
    from free_spellings import eva
    from homonyms import glyphs
    for name, lines in voynich().items():
        pairs = Counter((a[-1], b[0]) for line in lines for a, b in zip(line, line[1:]))
        lasts, firsts, n = Counter(), Counter(), sum(pairs.values())
        for (a, b), c in pairs.items():
            lasts[a] += c
            firsts[b] += c
        ratio = {p: c * n / (lasts[p[0]] * firsts[p[1]]) for p, c in pairs.items() if c >= COMMON}
        print(f"\n## {name}: {n} joints; pairs seen {COMMON}+ times, times as often as chance")
        for label, order in (("most above chance", True), ("most below chance", False)):
            print(label)
            for (a, b) in sorted(ratio, key=ratio.get, reverse=order)[:SHOWN]:
                words = Counter((x, y) for line in lines for x, y in zip(line, line[1:]) if x[-1] == a and y[0] == b).most_common(3)
                shown = ", ".join(f"{eva(x)} {eva(y)} {glyphs(eva(x))} {glyphs(eva(y))}" for (x, y), _ in words)
                print(f"  -{eva(a):3} {glyphs(eva(a))} | {eva(b):3}- {glyphs(eva(b))}  {ratio[(a, b)]:4.2f}x  {pairs[(a, b)]:5}   {shown}")


def stems():
    from homonyms import glyphs
    for hand, lines in hands().items():
        print(f"\n## Currier {hand}: share of each form of the stem, by what stands before it")
        for stem in STEMS:
            places = {}
            for line in lines.values():
                for before, word in zip([None, *line], line):
                    if word.endswith(stem) and len(word) <= len(stem) + 2:
                        place = "line start" if before is None else "after -" + before[-1]
                        places.setdefault(place, Counter())[word[:-len(stem)] or "bare"] += 1
            print(f"{stem} {glyphs(stem)}")
            for place in ("line start", "after -y", "after -n", "after -r", "after -l", "after -s", "after -o"):
                forms = places.get(place, Counter())
                n = sum(forms.values())
                print(f"  {place:10} {n:5}  " + "  ".join(f"{front} {c / n:.0%}" for front, c in forms.most_common(7)))


def start_excess(lines, held):
    strata = {}
    for line in lines:
        for a, b in zip(line, line[1:]):
            strata.setdefault(held(a), Counter())[(a[0], b[0])] += 1
    excess, seen = Counter(), Counter()
    for pairs in strata.values():
        n, firsts, nexts = sum(pairs.values()), Counter(), Counter()
        for (a, b), c in pairs.items():
            firsts[a] += c
            nexts[b] += c
        for pair, c in pairs.items():
            excess[pair] += c - firsts[pair[0]] * nexts[pair[1]] / n
            seen[pair] += c
    return excess, seen


def starts():
    from free_spellings import eva
    from homonyms import glyphs
    for name, lines in voynich().items():
        for label, held in (("as counted", lambda w: ""), ("ending of word i held", lambda w: w[-1])):
            excess, seen = start_excess(lines, held)
            print(f"\n## {name}, first sign of word i -> first sign of word i+1, {label}: observed, excess over chance")
            for title, order in (("above", True), ("below", False)):
                cells = [f"{eva(a)}- {glyphs(eva(a))} {eva(b)}- {glyphs(eva(b))} {seen[(a, b)]} {excess[(a, b)]:+.0f}"
                         for a, b in sorted(excess, key=excess.get, reverse=order)[:SHOWN]]
                print(f"  {title}: " + " | ".join(cells))


def at_joints(lines, parity, from_end):
    out = []
    for line in lines:
        line = line[::-1] if from_end else line
        pairs = [(a, b) for k, (a, b) in enumerate(zip(line, line[1:])) if k % 2 == parity]
        out.append(pairs)
    return out


def joint_bits(lines, parity, from_end, left, right):
    joints = [p for line in at_joints(lines, parity, from_end) for p in line]
    if from_end:
        joints = [(b, a) for a, b in joints]
    return bits([(EDGES[left](a), EDGES[right](b)) for a, b in joints])


def pair_report(name, lines, rng):
    print(f"\n## {name}: millibits above dealt at odd joints (1|2, 3|4 ...) / even joints (2|3, 4|5 ...); columns as in the main table")
    for from_end in (False, True):
        cells = []
        for left, right in PAIRS:
            row = []
            for parity in (0, 1):
                dealt = [joint_bits([rng.sample(l, len(l)) for l in lines], parity, from_end, left, right) for _ in range(DEALS)]
                row.append(1000 * (joint_bits(lines, parity, from_end, left, right) - sum(dealt) / DEALS))
            cells.append(f"{row[0]:6.1f} / {row[1]:6.1f}")
        print(f"  {'from the end' if from_end else 'from the start':15} " + "   ".join(cells))


def word_pairs(rng):
    from chinese_varieties import CORE, readings
    from entropy_languages import CHINESE, han
    from sticky_choice import split_syllable
    for name, lines in voynich().items():
        pair_report(name, [l for l in lines if len(l) >= 3], rng)
    known = readings(CORE["Hakka (Meixian, 1900s)"])
    syllables = [known[c] for c in han(CHINESE[CHINESE_BOOK]) if c in known]
    halves = [half for s in syllables for half in (split_syllable(s)["onset"], split_syllable(s)["coda"])]
    pair_report("check: Hakka syllables as two words, initial + rime", cut(halves), rng)


def second(rng):
    print("millibits above dealt: first i -> first i+1 with last i held; last i -> last i+1 with first i+1 held")
    texts = voynich() | {name: cut(words) for name, words in LANGUAGES.items()}
    for name, lines in texts.items():
        lines = [line for line in lines if len(line) >= 2]
        cells = []
        for left, right, held in (("first", "first", lambda a, b: a[-1]), ("last", "last", lambda a, b: b[0])):
            dealt = [given([rng.sample(l, len(l)) for l in lines], left, right, held) for _ in range(DEALS)]
            cells.append(1000 * (given(lines, left, right, held) - sum(dealt) / DEALS))
        print(f"{name:20} {cells[0]:7.1f} {cells[1]:7.1f}")


def enciphered(lines, rule):
    letters = sorted({x for line in lines for w in line for x in w})
    place = {x: i for i, x in enumerate(letters)}
    out = []
    for line in lines:
        plain_before = cipher_before = None
        new_line = []
        for word in line:
            new = ""
            for k, x in enumerate(word):
                step = {"plain letter before": plain_before, "cipher letter before": cipher_before,
                        "only over the space": plain_before if k == 0 else None}[rule]
                c = letters[(place[x] + place[step]) % len(letters)] if step is not None else x
                new += c
                plain_before, cipher_before = x, c
            new_line.append(new)
        out.append(new_line)
    return out


RULES = {"plain letter before": "shift by the plain letter before", "cipher letter before": "shift by the cipher letter before",
         "only over the space": "shift only over the space"}


def with_shifts(name, lines):
    return {name: lines} | {f"{name}, {label}": enciphered(lines, rule) for rule, label in RULES.items()}


def planted(rng):
    table(with_shifts("Latin", cut(LANGUAGES["Latin"])), rng)


def marked(lines, rng, share=1.0, stick=0.0):
    letters = sorted({x for line in lines for w in line for x in w})
    choice = {x: rng.choice(MARKS) for x in letters}
    out = []
    for line in lines:
        new, last = [line[0]], None
        for before, word in zip(line, line[1:]):
            if stick and last is not None and rng.random() < stick:
                mark = last
            else:
                mark = choice[before[-1]] if rng.random() < share else rng.choice(MARKS)
            new.append(mark + word)
            last = mark
        out.append(new)
    return out


def front(word):
    return next((mark for eva_mark, mark in FRONTS if word.startswith(eva_mark) and len(word) > len(eva_mark)), "")


def voynich_lean(both):
    """(ending before[, own ending]) -> Counter of the front piece, and the endings by frequency"""
    lean, endings = {}, Counter()
    for line in (l for lines in hands().values() for l in lines.values()):
        for a, b in zip(line, line[1:]):
            key = (one_sign(a)[-1], one_sign(b)[-1]) if both else (one_sign(a)[-1],)
            lean.setdefault(key, Counter())[front(b)] += 1
            endings[one_sign(a)[-1]] += 1
    return lean, [e for e, _ in endings.most_common()]


def fitted(lines, rng, both=False):
    lean, endings = voynich_lean(both)
    finals = [x for x, _ in Counter(w[-1] for line in lines for w in line).most_common()]
    matched = {x: endings[min(i, len(endings) - 1)] for i, x in enumerate(finals)}

    def draw(before, word):
        key = (matched[before], matched[word[-1]]) if both else (matched[before],)
        options = lean.get(key) or Counter({"": 1})  # a pair of endings the Voynich never shows: no front piece
        return rng.choices(list(options), weights=list(options.values()))[0]
    return [[w if k == 0 else draw(line[k - 1][-1], w) + w for k, w in enumerate(line)] for line in lines]


def ring_joints():
    from page_turn import RING, signs
    out = Counter()
    for lines in hands().values():
        for line in lines.values():
            ends = [signs(w) for w in line if one_sign(w)]
            for a, b in zip(ends, ends[1:]):
                if a and b and isinstance(a[-1][0], int) and isinstance(b[0][0], int):
                    out[(RING[a[-1][0]], RING[b[0][0]])] += 1
    return out, len(RING)


def standing_out(pairs, place, size):
    """excess over chance by ring distance; share of the positive excess held by the best distance"""
    n = sum(pairs.values())
    lasts, firsts = Counter(), Counter()
    for (a, b), c in pairs.items():
        lasts[a] += c
        firsts[b] += c
    excess = Counter()
    for a in lasts:
        for b in firsts:
            excess[(place[b] - place[a]) % size] += pairs[(a, b)] - lasts[a] * firsts[b] / n
    positive = sum(v for v in excess.values() if v > 0)
    return excess, max(excess.values()) / positive


def ring(rng):
    from page_turn import RING
    pairs, size = ring_joints()
    excess, share = standing_out(pairs, {x: i for i, x in enumerate(RING)}, size)
    print(f"joints between two ring signs (both hands): {sum(pairs.values())}; excess over chance by distance on the ring (next - last):")
    print("  ".join(f"{d}: {excess[d]:+.0f}" for d in range(size)))
    dealt = []
    for _ in range(RINGS):
        order = rng.sample(RING, len(RING))
        dealt.append(standing_out(pairs, {x: i for i, x in enumerate(order)}, size)[1])
    print(f"best distance holds {share:.2f} of the positive excess; dealt rings as high or higher: {sum(d >= share for d in dealt)} of {RINGS}"
          f" (median {sorted(dealt)[RINGS // 2]:.2f})")
    for d in sorted(excess, key=excess.get, reverse=True)[:3]:
        top = sorted(((pairs[(a, b)], a, b) for a, b in pairs if (RING.index(b) - RING.index(a)) % size == d), reverse=True)[:6]
        print(f"distance {d}: " + ", ".join(f"-{a}|{b}- {c}" for c, a, b in top))


def one_letter_initial(syllable):
    return next((letter + syllable[len(sound):] for sound, letter in INITIALS.items() if syllable.startswith(sound)), syllable)


def liaison(lines, feet, rng):
    def joined(before, word):
        if before[-1] == "ŋ":
            return "ŋ" + word if word[0] in FUZHOU_VOWELS else AFTER_NASAL.get(word[0], word[0]) + word[1:]
        if before[-1] in FUZHOU_VOWELS and word[1:]:
            return AFTER_VOWEL.get(word[0], word[0]) + word[1:]
        return word
    out = []
    for line in lines:
        new, left = [], 0
        for k, word in enumerate(line):
            new.append(joined(line[k - 1], word) if left else word)
            left = (left or rng.choice(feet)) - 1
        out.append(new)
    return out


def added(lines):
    """an added sound before every syllable that starts with a vowel, chosen by the end of the syllable before"""
    def joined(before, word):
        if word[0] not in OPEN_SOUNDS:
            return word
        last = before[-1]
        return (last if last in NASALS else "w" if last in ROUNDED else "j" if last in OPEN_SOUNDS else "") + word
    return [[line[0]] + [joined(a, b) for a, b in zip(line, line[1:])] for line in lines]


def with_added(rng):
    from bath_homophones import TEXTS
    from chinese_varieties import CORE, readings
    from entropy_languages import han
    from freq_candidates import MEDICAL_TEXTS
    text = "".join(han(TEXTS[name]) for name in MEDICAL_TEXTS)
    texts = voynich()
    for name, lines in list(texts.items()):
        marks = [m for line in lines for word in line for m in ("qo", "o") if word.startswith(m) and word != m]
        bare = [[word.removeprefix("q").removeprefix("o") or word for word in line] for line in lines]
        texts[f"{name}, o- and qo- taken off ({len(marks) / sum(map(len, lines)):.0%} of the words)"] = bare
    for name, source in CORE.items():
        known = {c: sound.replace("ng", "ŋ") for c, sound in readings(source).items()}
        lines = cut([known[c] for c in text if c in known])
        open_start = sum(w[0] in OPEN_SOUNDS for line in lines for w in line) / sum(map(len, lines))
        texts |= {f"{name}, medical books ({open_start:.0%} start with a vowel)": lines, f"{name}, with the added sound": added(lines)}
    print(f"millibits above the same words dealt inside the line; columns: {'  '.join(f'{a} i -> {b} i+1' for a, b in PAIRS)}")
    for name, lines in texts.items():
        report(name, [line for line in lines if len(line) >= 2], rng)


def fuzhou(text, rng):
    from chinese_varieties import readings
    known = readings(FUZHOU)
    lines = cut([one_letter_initial(known[c]) for c in text if c in known])
    spoken = {f"Fuzhou, first sounds changed in phrases of {'/'.join(map(str, feet))}": liaison(lines, feet, rng) for feet in FEET}
    return {"Fuzhou, dictionary readings": lines} | spoken | {f"{name}, + the Voynich's lean": fitted(l, rng) for name, l in spoken.items()}


def chinese(rng):
    from chinese_varieties import CORE, readings
    from entropy_languages import CHINESE, han, tibetan
    text = han(CHINESE[CHINESE_BOOK])
    if "liaison" in sys.argv:
        return table(fuzhou(text, rng), rng)
    texts = {}
    for name, source in CORE.items():
        known = readings(source)
        lines = cut([known[c] for c in text if c in known])
        if "sticky" in sys.argv:
            texts |= {f"{name}, front piece 30 % by the table, {stick:.0%} the one before": marked(lines, rng, 0.3, stick) for stick in STICKS}
        elif "soft" in sys.argv:
            texts |= {f"{name}, front piece {share:.0%} by the table": marked(lines, rng, share) for share in SHARES}
        elif "both" in sys.argv:
            texts |= {name: lines, f"{name}, lean from both sides": fitted(lines, rng, both=True)}
        elif "fitted" in sys.argv:
            texts |= {name: lines, f"{name}, the Voynich's own lean": fitted(lines, rng)}
        elif "marks" in sys.argv:
            texts |= {name: lines, f"{name}, front piece": marked(lines, rng),
                      f"{name}, front piece + shift": marked(enciphered(lines, "plain letter before"), rng)}
        else:
            texts |= with_shifts(name, lines) if "shifted" in sys.argv else {f"{name} ({CHINESE_BOOK})": lines}
    if not {"shifted", "marks", "soft", "fitted", "both", "sticky"} & set(sys.argv):
        texts["Tibetan syllables"] = cut("".join(tibetan()).split())
    table(texts, rng)


def main():
    rng = random.Random(SEED)
    if "examples" in sys.argv:
        return examples()
    if "second" in sys.argv:
        return second(rng)
    if "planted" in sys.argv:
        return planted(rng)
    if "pairs" in sys.argv:
        return word_pairs(rng)
    if "stems" in sys.argv:
        return stems()
    if "starts" in sys.argv:
        return starts()
    if "ring" in sys.argv:
        return ring(rng)
    if "added" in sys.argv:
        return with_added(rng)
    if "chinese" in sys.argv:
        return chinese(rng)
    table(voynich() | {name: cut(words) for name, words in LANGUAGES.items()}, rng)


if __name__ == "__main__":
    main()
