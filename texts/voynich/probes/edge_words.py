"""Do the words at the edges of a written stretch come from the middle's word list once their edge signs are off? A stretch
opens with a mark (y-, d-, s-) and closes after l/r with a stop form (-y, -dy, -am). Per page: strip the mark from first
words (line start or after a drawing gap) and the stop form from last words (line end or before a gap), then count how
often the remainder occurs bare in the middle of lines on the same page. Controls: the same stripping on middle words
(the word itself left out of the count), the unstripped edge words, edge words checked against a random other page and
against a like page (same section and language, middle of similar size; partner), and as yardstick the edge words that
carry no edge sign at all, checked the same way."""
import random
import re
from collections import Counter, defaultdict

from voynich_corpus import tokens

SEED = 17
OPEN_MARK = re.compile(r"^(?:y|d|s(?!h))(?=..)")  # s of sh is no mark
STOP_FORM = re.compile(r"(?<=[lr])(dy|y|am)$")
SHOWN = 12
SIZE_RATIO = 1.5  # a like page's middle has at most this many times more or fewer words


def page_kinds():
    return {t.folio: (t.I, t.L) for t in tokens()}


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
    kind = page_kinds()
    size = {p: sum(middle[p].values()) for p in pages}
    like = {p: [q for q in pages if q != p and kind[q] == kind[p] and 1 / SIZE_RATIO <= size[q] / size[p] <= SIZE_RATIO]
            for p in pages}

    def found(page, word, own=False):
        return middle[page][word] - own > 0

    def share(cases, page_of):
        cases = [(page_of(p), w) for p, w in cases]
        cases = [(p, w) for p, w in cases if p]
        return f"{sum(found(p, w) for p, w in cases) / len(cases):5.1%}"

    other = lambda p: rng.choice([q for q in pages if q != p])
    like_page = lambda p: rng.choice(like[p]) if like[p] else None

    print("Share of words that occur bare in the middle of lines on the same page (another page: a random other page)\n")
    for place in ("first", "last"):
        edge = [(p, w) for p, pl, w in rows if pl == place]
        touched = [(p, w, stripped(w, place)) for p, w in edge if stripped(w, place) != w]
        same_mid = [(p, w, stripped(w, place)) for p, pl, w in rows if pl == "mid" and stripped(w, place) != w]
        sign = "mark y-/d-/s-" if place == "first" else "stop form -y/-dy/-am after l/r"
        print(f"{place} words of a stretch ({len(edge)}), {len(touched)} carry the {sign}")
        signed = [(p, s) for p, _, s in touched]
        bare = [(p, w) for p, w in edge if stripped(w, place) == w]
        print(f"  edge word, sign off: same page {share(signed, lambda p: p)}  like page {share(signed, like_page)}  other page {share(signed, other)}")
        print(f"  yardstick, edge words with no sign ({len(bare)}): same page {share(bare, lambda p: p)}  like page {share(bare, like_page)}")
        print(f"  edge word as written, same page:    {sum(found(p, w) for p, w, _ in touched) / len(touched):5.1%}")
        print(f"  middle words, same sign off:        {sum(found(p, s) for p, _, s in same_mid) / len(same_mid):5.1%} of {len(same_mid)}")
        print(f"  middle words as written (self out): {sum(found(p, w, own=True) for p, w, _ in same_mid) / len(same_mid):5.1%}")
        pairs = Counter((w, s) for _, w, s in touched)
        print("  commonest: " + "  ".join(f"{w}→{s} {c}" for (w, s), c in pairs.most_common(SHOWN)) + "\n")


if __name__ == "__main__":
    main()
