"""How freely do the two pieces of a word combine? In a language the first half of a word limits the second (Latin
domi- takes few endings); in a list code or a number notation the halves are independent. Voynich words of exactly two
pieces (cut after l, r, y inside the word) against two-syllable words of the Latin Bible, equally many, same measure:
mutual information between first and second half, minus the same after dealing the second halves out again among
words with the same join (last sign of half 1 + first sign of half 2). Reported also as a share of the second half's
entropy, so inventories of different size compare."""
import math
import random
import re
from collections import Counter, defaultdict
from pathlib import Path

from voynich_corpus import split_prefix, tokens

UNIT = re.compile(r"ch|sh|e+|i*n|i+|.")
CUTS = {"l", "r", "y"}
LATIN = Path(__file__).resolve().parent / "data" / "latin"
VOWEL_GROUP = re.compile(r"[aeiouyæœ]+")
ROUNDS = 50
SEED = 17


def voynich_halves():
    out = []
    for t in tokens():
        if t.locus != "P":
            continue
        units = UNIT.findall(split_prefix(t.word)[1])
        cuts = [i for i, u in enumerate(units[:-1]) if u in CUTS]
        if len(cuts) == 1:
            i = cuts[0] + 1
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
    return [h for w in latin_words() if (h := syllables_of_two(w))]


def mutual_information(pairs):
    joint = Counter(pairs)
    left, right = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    n = len(pairs)
    return sum(c / n * math.log2(c * n / (left[a] * right[b])) for (a, b), c in joint.items())


def entropy(values):
    counts, n = Counter(values), len(values)
    return -sum(c / n * math.log2(c / n) for c in counts.values())


def dealt(pairs, rng):
    groups = defaultdict(list)
    for i, (a, b) in enumerate(pairs):
        groups[(a[-1], b[0])].append(i)
    seconds = [b for _, b in pairs]
    for members in groups.values():
        values = [seconds[i] for i in members]
        rng.shuffle(values)
        for i, v in zip(members, values):
            seconds[i] = v
    return list(zip((a for a, _ in pairs), seconds))


def report(name, pairs, rng):
    real = mutual_information(pairs)
    chance = sum(mutual_information(dealt(pairs, rng)) for _ in range(ROUNDS)) / ROUNDS
    h2 = entropy([b for _, b in pairs])
    firsts, seconds = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    print(f"{name:28} {len(pairs):6} words  {len(firsts):5} first / {len(seconds):5} second halves  "
          f"MI {real:.3f} chance {chance:.3f} net {real - chance:+.3f} bits = {(real - chance) / h2:.1%} of H(second) {h2:.2f}")
    print(f"{'':28} commonest: " + "  ".join(f"{a}+{b} {c}" for (a, b), c in Counter(pairs).most_common(10)))


def main():
    rng = random.Random(SEED)
    voynich, latin = voynich_halves(), latin_halves()
    n = min(len(voynich), len(latin))
    report("Voynich (cut after l r y)", rng.sample(voynich, n), rng)
    report("Latin Bible, two syllables", rng.sample(latin, n), rng)


if __name__ == "__main__":
    main()
