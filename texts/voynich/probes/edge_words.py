"""Do the words at the edges of a written stretch come from the middle's word list once their edge signs are off? A stretch
opens with a mark (y-, d-, s-) and closes after l/r with a stop form (-y, -dy, -am). Per page: strip the mark from first
words (line start or after a drawing gap) and the stop form from last words (line end or before a gap), then count how
often the remainder occurs bare in the middle of lines on the same page. Controls: the same stripping on middle words
(the word itself left out of the count), the unstripped edge words, and edge words checked against another page."""
import random
import re
from collections import Counter, defaultdict

from voynich_corpus import tokens

SEED = 17
OPEN_MARK = re.compile(r"^(?:y|d|s(?!h))(?=..)")  # s of sh is no mark
STOP_FORM = re.compile(r"(?<=[lr])(dy|y|am)$")
SHOWN = 12


def stretches():
    """(page, place, word) for paragraph words: place = first / last / mid of an uninterrupted stretch"""
    all_tokens = [t for t in tokens() if t.locus == "P"]
    for i, t in enumerate(all_tokens):
        following = all_tokens[i + 1] if i + 1 < len(all_tokens) else None
        last = following is None or (following.folio, following.line) != (t.folio, t.line) or following.after_gap
        first = t.line_pos in ("first", "only") or t.after_gap
        if not (first and last):
            yield t.folio, "first" if first else "last" if last else "mid", t.word


def stripped(word, place):
    pattern = OPEN_MARK if place == "first" else STOP_FORM
    return pattern.sub("", word)


def main():
    rng = random.Random(SEED)
    rows = list(stretches())
    middle = defaultdict(Counter)
    for page, place, word in rows:
        if place == "mid":
            middle[page][word] += 1
    pages = sorted(middle)

    def found(page, word, own=False):
        return middle[page][word] - own > 0

    print("Share of words that occur bare in the middle of lines on the same page (another page: a random other page)\n")
    for place in ("first", "last"):
        edge = [(p, w) for p, pl, w in rows if pl == place]
        touched = [(p, w, stripped(w, place)) for p, w in edge if stripped(w, place) != w]
        same_mid = [(p, w, stripped(w, place)) for p, pl, w in rows if pl == "mid" and stripped(w, place) != w]
        sign = "mark y-/d-/s-" if place == "first" else "stop form -y/-dy/-am after l/r"
        print(f"{place} words of a stretch ({len(edge)}), {len(touched)} carry the {sign}")
        print(f"  edge word, sign off, same page:     {sum(found(p, s) for p, _, s in touched) / len(touched):5.1%}")
        print(f"  edge word, sign off, other page:    {sum(found(rng.choice([q for q in pages if q != p]), s) for p, _, s in touched) / len(touched):5.1%}")
        print(f"  edge word as written, same page:    {sum(found(p, w) for p, w, _ in touched) / len(touched):5.1%}")
        print(f"  middle words, same sign off:        {sum(found(p, s) for p, _, s in same_mid) / len(same_mid):5.1%} of {len(same_mid)}")
        print(f"  middle words as written (self out): {sum(found(p, w, own=True) for p, w, _ in same_mid) / len(same_mid):5.1%}")
        pairs = Counter((w, s) for _, w, s in touched)
        print("  commonest: " + "  ".join(f"{w}→{s} {c}" for (w, s), c in pairs.most_common(SHOWN)) + "\n")


if __name__ == "__main__":
    main()
