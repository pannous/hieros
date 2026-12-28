#!/usr/bin/env python3
"""Every page its own setting of the ring (night shift 2026-12-27): the scribe turns the disk once per page, as Alberti did now and then.
Then two pages share many words only after one of them is turned back by the difference of their settings. Since four ring places are
hardly used, a turn over all 17 places would scatter those signs over the text, so only the 13 used places count here (o l d r k m p t s n y c q;
f = p, benches and gallows keep their mark). For every pair of pages of one hand: likeness of their words (cosine of the word counts) for each of
the 13 turns; printed how often no turn is best and how much the best turn gains. Control: the same pages, each turned at random first; the test
must find those turns again.
usage: PYTHONPATH=. python3 page_turn.py > page_turn.out
"lines": the setting changes with every line (or every paragraph). Each line is turned 13 ways and scored by how well its words fit the words of
all other pages of the hand (log share, rare words smoothed); counted how often no turn fits best. Control: every line turned at random first, scored
against the rest left as written. PYTHONPATH=. python3 page_turn.py lines > page_turn_lines.out
"words": a shift that moves from word to word would write a word said twice in one line as two turned forms. Counted for each turn: pairs of words up to
NEAR apart in one line where the second is the first turned by that many places, against the same for words of two different lines of the page.
PYTHONPATH=. python3 page_turn.py words > page_turn_words.out
"inside": a shift that moves on from sign to sign inside the word (progressive key) writes the same letters at the 2nd place of a word turned by one
step against the 1st, at the 3rd by two … Then the ring signs at place n+1 are spread like those at place n turned by the step. For every pair of
neighbouring places (counted among the ring signs of the word, from the start and from the end): likeness of the two spreads for each turn.
Beside it Latin, German and Bavarian as written and with a step of 1, 2 and 5 a letter. PYTHONPATH=. python3 page_turn.py inside > page_turn_inside.out
"markers": the key moves only at certain signs (an e, an i, a gallows, a bench …). Then the ring signs after such a sign are spread like the ring signs
at the same places of words without it, turned by the step. For every sign: the turn that makes the two spreads most alike. Beside it Latin and
German where the letters after E (or after S) are moved on by 3. PYTHONPATH=. python3 page_turn.py markers > page_turn_markers.out
"alberti": o as Alberti's index (night shift 2026-12-28): the sign after a word's first o sets the ring anew for the rest of the word. For every
indicator: the turn that makes the ring signs after o + indicator most like the same places in words without o. Check: the same words with the
signs after o + indicator really turned by the indicator's ring place. PYTHONPATH=. python3 page_turn.py alberti > page_turn_alberti.out"""
import random
from collections import Counter
from itertools import combinations
import math
import sys

from free_spellings import one_sign
from letter_per_word import LANGUAGE
from spell_key_without_x import LINES

RING = "oldrkmptsnycq"
BASE = {"f": "p", "C": "c", "S": "s", "T": "t", "K": "k", "P": "p", "F": "p"}
NEAR = 3
SEED, FEWEST_WORDS, EXAMPLES = 1, 60, 8
SKIP = -1  # after_marker: leave the word out


def signs(word):
    """(ring place or sign, mark): the mark keeps benches and gallows apart from the plain sign"""
    return tuple((RING.index(BASE.get(x, x)), x in BASE and x != "f") if BASE.get(x, x) in RING else (x, False) for x in one_sign(word))


def turned(word, step):
    return tuple(((x + step) % len(RING), mark) if isinstance(x, int) else (x, mark) for x, mark in word)


def likeness(a, b):
    return sum(n * b[w] for w, n in a.items()) / math.sqrt(sum(n * n for n in a.values()) * sum(n * n for n in b.values()))


def best_turns(pages):
    out = []
    for (p, a), (q, b) in combinations(pages.items(), 2):
        scores = [likeness(a, Counter({turned(w, s): n for w, n in b.items()})) for s in range(len(RING))]
        best = max(range(len(RING)), key=scores.__getitem__)
        out.append((p, q, best, scores[best], scores[0]))
    return out


def report(name, pages, truth=None):
    result = best_turns(pages)
    zero = sum(r[2] == 0 for r in result)
    line = f"{name:34} {len(pages)} pages, {len(result)} pairs: no turn best in {zero} ({zero / len(result):.0%}), mean likeness unturned {sum(r[4] for r in result) / len(result):.3f}, best {sum(r[3] for r in result) / len(result):.3f}"
    if truth:
        right = sum((truth[p] - truth[q]) % len(RING) == best for p, q, best, *_ in result)
        line += f", true difference found in {right / len(result):.0%}"
    print(line)
    for p, q, best, score, unturned in sorted((r for r in result if r[2]), key=lambda r: r[4] - r[3])[:EXAMPLES]:
        print(f"    {p} / {q}: turn {best}: {unturned:.3f} → {score:.3f}")


def fit(words, known, total):
    return sum(math.log((known[w] + .1) / total) for w in words)


def line_turns(name, lines, known, total, truth=None):
    best = []
    for i, line in enumerate(lines):
        others = known - Counter(line)
        scores = [fit([turned(w, s) for w in line], others, total) for s in range(len(RING))]
        best.append(max(range(len(RING)), key=scores.__getitem__))
    zero = best.count(0)
    text = f"{name:44} {len(lines)} pieces: no turn best in {zero} ({zero / len(lines):.0%})"
    if truth:
        text += f", true turn found in {sum(b == (-t) % len(RING) for b, t in zip(best, truth)) / len(lines):.0%}"
    print(text + "   other turns: " + " ".join(f"{s}:{n}" for s, n in sorted(Counter(b for b in best if b).items())))
    return best


def by_line():
    rng = random.Random(SEED)
    for hand in "AB":
        lines = {place: [signs(w) for w in words] for place, words in LINES.items() if LANGUAGE.get(place[0]) == hand}
        known = Counter(w for line in lines.values() for w in line)
        print(f"\n## {hand}")
        best = line_turns("Voynich lines as written", list(lines.values()), known, known.total())
        for (place, words), b in zip(lines.items(), best):
            if b and len(words) > 6:
                print(f"    {place[0]}.{place[1]} turn {b}: " + " ".join(LINES[place]))
        truth = [rng.randrange(len(RING)) for _ in lines]
        line_turns("control: every line turned", [[turned(w, t) for w in line] for line, t in zip(lines.values(), truth)], known, known.total(), truth)


def by_page():
    rng = random.Random(SEED)
    for hand in "AB":
        pages = {}
        for (folio, _), words in LINES.items():
            if LANGUAGE.get(folio) == hand:
                pages.setdefault(folio, Counter()).update(signs(w) for w in words)
        pages = {p: c for p, c in pages.items() if c.total() >= FEWEST_WORDS}
        print(f"\n## {hand}")
        report("Voynich as written", pages)
        truth = {p: rng.randrange(len(RING)) for p in pages}
        report("control: every page turned", {p: Counter({turned(w, truth[p]): n for w, n in c.items()}) for p, c in pages.items()}, truth)


def turn_between(a, b, size=len(RING)):
    """the turn that makes word a into word b, or None"""
    if len(a) != len(b) or any(isinstance(x, int) != isinstance(y, int) or m != n or (not isinstance(x, int) and x != y) for (x, m), (y, n) in zip(a, b)):
        return None
    steps = {(y - x) % size for (x, _), (y, _) in zip(a, b) if isinstance(x, int)}
    return steps.pop() if len(steps) == 1 else None


def turned_pairs(name, pages, size):
    """pages of lines of (shown word, signs): pairs up to NEAR apart in one line that are turns of each other, against two lines of the page"""
    near, far, examples = Counter(), Counter(), {}
    for lines in pages:
        for i, line in enumerate(lines):
            for p, (word, a) in enumerate(line):
                for word2, b in line[p + 1:p + 1 + NEAR]:
                    if (k := turn_between(a, b, size)) is not None:
                        near[k] += 1
                        examples.setdefault(k, []).append(f"{word} {word2}")
                for other in lines[i + 1:]:
                    for _, b in other[p + 1:p + 1 + NEAR]:
                        if (k := turn_between(a, b, size)) is not None:
                            far[k] += 1
    tries_near = sum(min(NEAR, len(line) - p - 1) for lines in pages for line in lines for p in range(len(line)))
    tries_far = sum(min(NEAR, len(other) - p - 1) for lines in pages for i, line in enumerate(lines) for p in range(len(line)) for other in lines[i + 1:] if len(other) > p + 1)
    scale = tries_near / tries_far
    turns = sum(near[k] for k in range(1, size)), sum(far[k] for k in range(1, size)) * scale
    print(f"{name:40} same word {near[0]:5} / {far[0] * scale:7.1f}   turned {turns[0]:5} / {turns[1]:7.1f}   "
          + ", ".join(e for k in range(1, size) for e, _ in Counter(examples.get(k, [])).most_common(1)))


def by_word():
    from free_spellings import LANGUAGES, spelled
    from own_or_next import FULL
    for hand in "AB":
        pages = {}
        for place, words in LINES.items():
            if LANGUAGE.get(place[0]) == hand:
                pages.setdefault(place[0], []).append(words)
        print(f"\n## {hand}: pairs up to {NEAR} apart in one line / in two lines of the page (scaled to the same number of tries); examples")
        turned_pairs("Voynich", [[[(w, signs(w)) for w in line] for line in lines] for lines in pages.values()], len(RING))
        for language, plain_words in LANGUAGES.items():
            source = iter(spelled([w], FULL) for w in plain_words)
            plain = [[[next(source) for _ in line] for line in lines] for lines in pages.values()]
            as_signs = lambda w, k=0: tuple(((FULL.index(x) + k) % len(FULL), False) for x in w)
            turned_pairs(f"{language} as written", [[[(w, as_signs(w)) for w in line] for line in lines] for lines in plain], len(FULL))
            moved = [[[(w, as_signs(w, FULL.index(line[j - 1][-1]) if j else 0)) for j, w in enumerate(line)] for line in lines] for lines in plain]
            turned_pairs(f"{language}, shift = last letter before", moved, len(FULL))
            counted = [[[(w, as_signs(w, j)) for j, w in enumerate(line)] for line in lines] for lines in plain]
            turned_pairs(f"{language}, shift = place in the line", counted, len(FULL))


PLACES = 5


def spreads(words, size):
    """place in the word → counts of the ring places, from the start and from the end"""
    out = {}
    for w in words:
        ring = [x for x, _ in w if isinstance(x, int)]
        for p in range(min(PLACES, len(ring))):
            out.setdefault(("start", p), Counter())[ring[p]] += 1
            out.setdefault(("end", p), Counter())[ring[-1 - p]] += 1
    return out


def inside_report(name, words, size):
    held, best = spreads(words, size), []
    for side in ("start", "end"):
        for p in range(PLACES - 1):
            a, b = held.get((side, p)), held.get((side, p + 1))
            if not a or not b:
                continue
            scores = [likeness(a, Counter({(x + k) % size: n for x, n in b.items()})) for k in range(size)]
            k = max(range(size), key=scores.__getitem__)
            best.append(f"{side[0]}{p + 1}>{p + 2}: {k:2} ({scores[0]:.2f}→{scores[k]:.2f})")
    print(f"{name:34} " + "  ".join(best))


def by_inside():
    from free_spellings import LANGUAGES, spelled
    from own_or_next import FULL
    print("best turn between neighbouring places (likeness unturned → turned); s = counted from the start, e = from the end")
    for hand in "AB":
        inside_report(f"Voynich {hand}", [signs(w) for (folio, _), words in LINES.items() if LANGUAGE.get(folio) == hand for w in words], len(RING))
    for language, plain_words in LANGUAGES.items():
        plain = [spelled([w], FULL) for w in plain_words]
        for step in (0, 1, 2, 5):
            inside_report(f"{language}, step {step}", [tuple(((FULL.index(x) + step * i) % len(FULL), False) for i, x in enumerate(w)) for w in plain], len(FULL))


def first_marker(is_marker):
    return lambda w: next((i for i, x in enumerate(w) if is_marker(x)), None)


def after_marker(words, find, size):
    """(ring places after the place find(w) gives, the same places in words where it gives None) as counts; SKIP leaves a word out"""
    after, places, plain = Counter(), Counter(), {}
    for w in words:
        j = find(w)
        if j == SKIP:
            continue
        if j is None:
            for i, (x, _) in enumerate(w):
                if isinstance(x, int):
                    plain.setdefault(i, Counter())[x] += 1
        else:
            places[j] += 1
            after.update(x for x, _ in w[j + 1:] if isinstance(x, int))
    without = Counter()
    for j, n in places.items():
        for i, counts in plain.items():
            if i > j:
                without.update({x: c * n for x, c in counts.items()})
    return after, without


def marker_report(name, words, markers, size, finder=first_marker):
    out = []
    for label, is_marker in markers.items():
        after, without = after_marker(words, finder(is_marker), size)
        if after.total() < 200 or not without:
            continue
        scores = [likeness(without, Counter({(x - k) % size: n for x, n in after.items()})) for k in range(size)]
        k = max(range(size), key=scores.__getitem__)
        out.append(f"{label}: {k:2} ({scores[0]:.2f}→{scores[k]:.2f})")
    print(f"{name:30} " + "  ".join(out))


def by_markers():
    from free_spellings import LANGUAGES, spelled
    from own_or_next import FULL
    print("best turn of the ring signs after the sign (likeness unturned → turned), against the same places in words without it")
    voynich = {x: (lambda s, x=x: s == (x, False) or (isinstance(s[0], int) and RING[s[0]] == x.lower() and s[1] == x.isupper()))
               for x in ("e", "i", "a", "h", "o", "y", "d", "l", "r", "k", "t", "K", "T", "P", "F", "C", "S")}
    for hand in "AB":
        marker_report(f"Voynich {hand}", [signs(w) for (folio, _), words in LINES.items() if LANGUAGE.get(folio) == hand for w in words], voynich, len(RING))
    for language, plain_words in LANGUAGES.items():
        plain = [spelled([w], FULL) for w in plain_words]
        latin = {x: (lambda s, x=x: s == (FULL.index(x), False)) for x in "AEIOSTRN"}
        marker_report(f"{language} as written", [tuple((FULL.index(x), False) for x in w) for w in plain], latin, len(FULL))
        for moving in "ES":
            def moved(w):
                out, step = [], 0
                for x in w:
                    out.append(((FULL.index(x) + step) % len(FULL), False))
                    step += 3 * (x == moving)
                return tuple(out)
            marker_report(f"{language}, after {moving} +3", [moved(w) for w in plain], {moving: lambda s, m=moving: s == (FULL.index(m), False)}, len(FULL))


def alberti_indicator(is_indicator):
    """the place of the sign after the word's first o, if is_indicator(that sign); None for words without o; SKIP for other indicators"""
    def find(w):
        j = next((i for i, x in enumerate(w) if x == (0, False)), None)
        if j is None:
            return None
        return j + 1 if j + 1 < len(w) and is_indicator(w[j + 1]) else SKIP
    return find


def alberti_enciphered(w):
    """the ring signs after o + indicator turned by the indicator's ring place"""
    j = next((i for i, x in enumerate(w) if x == (0, False)), None)
    if j is None or j + 1 >= len(w) or not isinstance(w[j + 1][0], int):
        return w
    return w[:j + 2] + turned(w[j + 2:], w[j + 1][0])


def by_alberti():
    print("best turn of the ring signs after o + indicator (likeness unturned → turned), against the same places in words without o")
    indicators = {RING[p] + ("'" if mark else ""): (lambda s, p=p, mark=mark: s == (p, mark)) for p in range(1, len(RING)) for mark in (False, True)}
    for hand in "AB":
        words = [signs(w) for (folio, _), ws in LINES.items() if LANGUAGE.get(folio) == hand for w in ws]
        marker_report(f"Voynich {hand}", words, indicators, len(RING), alberti_indicator)
        marker_report(f"check: {hand} turned by the indicator", [alberti_enciphered(w) for w in words], indicators, len(RING), alberti_indicator)


if __name__ == "__main__":
    by_alberti() if "alberti" in sys.argv else by_markers() if "markers" in sys.argv else by_inside() if "inside" in sys.argv else by_word() if "words" in sys.argv else by_line() if "lines" in sys.argv else by_page()
