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
from pathlib import Path

from pair_attraction import CONTROL_TEXTS, by_ear, joints_beyond, linked_speech, spelled_units
from voynich_corpus import split_prefix, tokens

UNIT = re.compile(r"ch|sh|e+|i*n|i+|.")
CUTS = {"l", "r", "y"}
LATIN = Path(__file__).resolve().parent / "data" / "latin"
VOWEL_GROUP = re.compile(r"[aeiouyæœ]+")
ROUNDS = 50
SEED = 17
CUT_SAMPLE, CUT_DEALS = 10000, 60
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


def main():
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
