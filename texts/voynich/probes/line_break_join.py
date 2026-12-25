"""Does a line-final -am mean "the text goes on"? Inside paragraphs, the first word of the next line is compared after
a line-final -am, after -y/-dy on an l/r stem, after a bare l/r word and after anything else. If a word is split over
the break, last word (also with its ending taken off) + first word of the next line should exist as one word elsewhere
more often than when the next-line words are dealt out at random within the same class."""
import random
import re
from collections import Counter, defaultdict

from voynich_corpus import split_prefix, tokens

SEED = 17
ROUNDS = 50
SHOWN = 8
STOP_ENDINGS = re.compile(r"(am|dy|y)$")


def end_class(word):
    body = split_prefix(word)[1]
    if body.endswith("am"):
        return "-am"
    if re.search(r"[lr](dy|y)$", body):
        return "l/r + y/dy"
    if body[-1:] in ("l", "r"):
        return "bare l/r"
    return "other"


def opening(word):
    prefix, body = split_prefix(word)
    return prefix or (body[:2] if body[:2] in ("ch", "sh") else body[:1])


def line_breaks():
    """(last word of a line, first word of the next line) inside paragraphs, same page"""
    lines = defaultdict(list)
    ends = {}
    for t in tokens():
        if t.locus == "P":
            lines[(t.folio, t.line)].append(t.word)
            ends[(t.folio, t.line)] = t.para_end
    keys = list(lines)
    for here, there in zip(keys, keys[1:]):
        if here[0] == there[0] and not ends[here]:
            yield lines[here][-1], lines[there][0]


def exists_joined(left, right, words):
    stripped = STOP_ENDINGS.sub("", left)
    return left + right in words or (stripped != left and stripped + right in words)


def main():
    rng = random.Random(SEED)
    words = {t.word for t in tokens()}
    by_class = defaultdict(list)
    for left, right in line_breaks():
        by_class[end_class(left)].append((left, right))
    overall = Counter(opening(r) for pairs in by_class.values() for _, r in pairs)
    total = sum(overall.values())
    print("First word of the next line by the ending of the line before (inside paragraphs)\n")
    print(f"  {'all':12} {total:5}  " + "  ".join(f"{o} {c / total:.0%}" for o, c in overall.most_common(SHOWN)))
    for cls, pairs in sorted(by_class.items(), key=lambda kv: -len(kv[1])):
        counts = Counter(opening(r) for _, r in pairs)
        n = len(pairs)
        print(f"  {cls:12} {n:5}  " + "  ".join(f"{o} {counts[o] / n:.0%}" for o, _ in overall.most_common(SHOWN)))
    print("\nLast word + next line's first word (also with -am/-y/-dy taken off) exists as a word: real / dealt at random")
    for cls, pairs in sorted(by_class.items(), key=lambda kv: -len(kv[1])):
        real = sum(exists_joined(l, r, words) for l, r in pairs) / len(pairs)
        rights = [r for _, r in pairs]
        dealt = sum(sum(exists_joined(l, r, words) for (l, _), r in zip(pairs, rng.sample(rights, len(rights))))
                    for _ in range(ROUNDS)) / (ROUNDS * len(pairs))
        examples = [f"{l}|{r}" for l, r in pairs if exists_joined(l, r, words)][:SHOWN]
        print(f"  {cls:12} {real:5.1%} / {dealt:5.1%} of {len(pairs):5}   e.g. {' '.join(examples)}")


if __name__ == "__main__":
    main()
