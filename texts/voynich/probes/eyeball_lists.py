"""The well-defined lists for reading by eye (user rule: no statistics on them): each item as written, in glyphs, and with
the stop form (-y, -dy, -am after l or r) taken off, which labels standing alone should carry most. Lists: the f67v1
rim labels and the 17 text rays, the f57v rings and labels.
--moving-key: the f67v1 rays and rim labels read with the f57v ring as a 17-letter table that turns by one place per
ray or label (a key that moves on item by item, Alberti-like), forwards and backwards, from the own-line and the
line-before start; the fixed table for comparison. Read by eye only.
--lists-of-17: each f67v1 ray beside the item of the same place in known lists of 17 (Latin, medieval wording), with
word counts and the gallows and twin words of the ray, so that shapes (twins, shared words, short items) can be
compared by eye.
--label-pieces: multi-word labels that contain a free-standing ar, al, or, ol or am, f101v and the zodiac pages first,
with the place (first, middle, last) each piece takes in its label.
--schema: the lists read with the user's sign table of 17.md (2026-12-25): rare forms with their common sign
(a with o, g j with d, z with k, b with y), i kept as the vowel i, e and h as breathing marks (h), ch/sh as one unit;
shifted (Isidore's line before) and unshifted. Read by eye only.
--autokey: o/a, e/h and i taken as marks (no letter), the rest as ring places; each word moves the table on by the
place of the last letter of the word before it (the shift carries over, autokey), read forwards and backwards, with
the line start unshifted or one back. Read by eye only.
--ending-carry: vowels kept as vowels (o a e i), consonants from the ring; the word after a stop form (-y, -dy, -am)
is read with the shifted table (Isidore's line before), every other word unshifted, or the other way round. Read by eye
only.
--mirror: each word written backwards (the stop ending becomes the front), the front marks q/o/y of the written word
dropped, vowels kept as vowels, consonants from the ring, shifted and unshifted. Read by eye only.
--positional: signs read by their place in the word: the front mark (qo, o, y) dropped, o/a inside as O/A, a final r as
ring place 12 (the second r of the ring, drawn differently), a final y/dy as the Latin ending -us/-bus, the rest from
the ring, shifted and unshifted. Read by eye only.
--line-carry: the shift crosses the line break: the line above sets the table of the next line, by the ring place of
the first sign of the word above (the nearest written sign) or of the last sign of the line above; either the first
word or the whole line is read with it; vowels plain, the rest from the ring. Read by eye only.
--ring-step: inside a word each sign is read by its ring distance from the sign before it (Alberti's disk turned by
the last sign), the first sign by its own place; e, h, i as marks; forwards and backwards distance, plain and one
letter back (Isidore's line before). Read by eye only.
--dividers: 󿐔 o and 󿐐 a as syllable dividers (written ·), q dropped, the pieces between them from the ring with e, i
as vowels, shifted and unshifted; and the same pieces spelt with Isidore's letter names (l = el, m = em …). Read by eye
only.
--shift-sweep: the ring with vowels plain, every sign moved by -2 … +2 places (+1 = Isidore's line before, -1 = the
letter after), forwards and with each word backwards. Read by eye only.
--skeleton: a scribe dropping vowels (abbreviation): each item read with the ring, shifted and unshifted, all vowel
letters and marks dropped, and the most common Latin words (Vulgate pages in data/latin) with the same consonant
skeleton listed beside it, forwards and backwards. Candidates to read by eye, not a score.
--mirror-ring: the lead from --skeleton: the front mark (qo, o, y) dropped, the word reversed, every sign from the
shifted ring with o/a as U (their ring letter) or as A, e/h silent, i as i; also with the final y dropped as a stop
mark. Read by eye only.
--mirror-starts: the --mirror-ring reading (c = S, o/a = U, t = M, d = B from the shifted ring, front mark dropped,
word reversed) with other values for the Voynich endings, which become the Latin word starts: l, r, n/in/iin, final y,
m and s tried as their sound (l, r, in), as their ring letter, or as Latin prefixes. Read by eye only."""
from collections import Counter, defaultdict
import sys
import re

from read_aloud import eva_to_unicode
from ring_mapping import homed_table, spell
from voynich_corpus import CORPUS, LINE, clean

STOP_FORM = re.compile(r"(?<=[lr])(dy|y|am)$")
LISTS = (
    ("f67v1 rim labels (12)", "f67v1", range(1, 13)),
    ("f67v1 text rays (17)", "f67v1", range(13, 30)),
    ("f57v labels and rings", "f57v", range(1, 40)),
)
MOVING_KEY_LISTS = (("f67v1 text rays", "f67v1", range(13, 30)), ("f67v1 rim labels", "f67v1", range(1, 13)))
STARTS = {"own": 0, "line before": 1}
STEPS = {"fixed": 0, "turns forwards": 1, "turns backwards": -1}
COMMANDMENTS = ("non habebis deos alienos", "non assumes nomen dei tui in vanum", "memento ut diem sabbati sanctifices",
                "honora patrem tuum et matrem tuam", "non occides", "non moechaberis", "non furtum facies",
                "non loqueris contra proximum tuum falsum testimonium", "non concupisces uxorem proximi tui",
                "non concupisces rem proximi tui")
SEVENS = {"gifts (Isaiah 11)": "sapientia intellectus consilium fortitudo scientia pietas timor",
          "deadly sins (SALIGIA)": "superbia avaritia luxuria invidia gula ira acedia",
          "virtues": "fides spes caritas prudentia iustitia fortitudo temperantia"}
ISIDORE_NAMES = "a be ce de e ef ge i el em en o pe er es te u".split()
GALLOWS = re.compile(r"[ktpf]")
FREE_PIECES = ("ar", "al", "or", "ol", "am")
ZODIAC = re.compile(r"f7[0-3]")
SCHEMA_SHIFTED = {"o": "U", "a": "U", "l": "A", "d": "B", "g": "B", "j": "B", "r": "C", "v": "D", "x": "E", "k": "F",
                  "z": "F", "m": "G", "f": "I", "p": "I", "t": "M", "s": "N", "n": "P", "y": "R", "b": "R", "c": "S",
                  "q": "T", "i": "i", "e": "h", "h": "h", "u": "UP"}
SCHEMA_UNSHIFTED = {"o": "A", "a": "A", "l": "B", "d": "C", "g": "C", "j": "C", "r": "D", "v": "E", "x": "F", "k": "G",
                    "z": "G", "m": "I", "f": "L", "p": "L", "t": "N", "s": "O", "n": "R", "y": "S", "b": "S", "c": "T",
                    "q": "U", "i": "i", "e": "h", "h": "h", "u": "AR"}
ISIDORE = "ABCDEFGILMNOPRSTU"
MARKS = set("oaehi")
SCHEMA_LISTS = LISTS + (("f70v2 zodiac labels", "f70v2", range(2, 34)), ("f101v labels", "f101v", range(1, 40)))
WORD_SPLIT = re.compile(r"[.,\s]+")
RING_CODES = {"@169;": "\U000ff469", "@170;": "\U000ff46a", "@171;": "\U000ff46b", "@172;": "\U000ff440"}
TABLE = eva_to_unicode() | RING_CODES


def glyphs(word):
    """PUA glyphs; signs the table lacks (rare @-codes, capitals) stay as written, in brackets"""
    out = ""
    while word:
        n = next((n for n in range(len(word), 0, -1) if word[:n] in TABLE), 0)
        out, word = (out + TABLE[word[:n]], word[n:]) if n else (out + f"[{word[0]}]", word[1:])
    return out


def lines(folio, numbers):
    for raw in CORPUS.read_text().splitlines():
        if (m := LINE.match(raw)) and m.group(1) == folio and int(m.group(2)) in numbers:
            yield int(m.group(2)), m.group(4) + m.group(5), [w for w in WORD_SPLIT.split(clean(m.group(6))) if w and w != "-"]


def show(word):
    plain = STOP_FORM.sub("", word)
    mark = f"  →  {plain} {glyphs(plain)}" if plain != word else ""
    return f"{word} {glyphs(word)}{mark}"


def main():
    for title, folio, numbers in LISTS:
        print(f"\n## {title}")
        for number, locus, words in lines(folio, numbers):
            print(f"{number:3} {locus:4} " + "   ".join(show(w) for w in words))


def moving_key():
    for title, folio, numbers in MOVING_KEY_LISTS:
        items = list(lines(folio, numbers))
        for start_name, start in STARTS.items():
            for step_name, step in STEPS.items():
                print(f"\n## {title}: start {start_name}, key {step_name}")
                for place, (number, _, words) in enumerate(items, 1):
                    table = homed_table(start + step * place)
                    print(f"{place:3}  {' '.join(spell(w, table) for w in words):40} {' '.join(words)}")


def twins(words):
    """words of the ray that share their first three signs with another word of the same ray"""
    return [w for w in words if sum(v[:3] == w[:3] for v in words) > 1]


def lists_of_17():
    rays = [words for _, _, words in lines("f67v1", range(13, 30))]
    columns = {name: list(COMMANDMENTS) + items.split() for name, items in SEVENS.items()}
    print("ray  words  gallows  twins            ray text                                   Isidore  "
          + "  |  ".join(f"10 + {name}" for name in columns))
    for place, words in enumerate(rays, 1):
        gallows = "".join(GALLOWS.findall("".join(words)))
        ray = f"{place:3}  {len(words):5}  {gallows:7}  {' '.join(twins(words)):16} {' '.join(words):42} "
        items = [column[place - 1] for column in columns.values()]
        shared = items[0] if place <= len(COMMANDMENTS) else "  |  ".join(items)
        print(f"{ray}{ISIDORE_NAMES[place - 1]:7}  {shared}")


def label_pieces():
    rows = []
    for raw in CORPUS.read_text().splitlines():
        if (m := LINE.match(raw)) and m.group(4) == "L":
            words = [w for w in WORD_SPLIT.split(clean(m.group(6))) if w]
            if len(words) > 1 and set(words) & set(FREE_PIECES):
                rows.append((m.group(1), m.group(2), words))
    places = defaultdict(Counter)
    for folio, number, words in sorted(rows, key=lambda r: (r[0] != "f101v", not ZODIAC.match(r[0]))):
        for i, word in enumerate(words):
            if word in FREE_PIECES:
                places[word]["first" if i == 0 else "last" if i == len(words) - 1 else "middle"] += 1
        print(f"{folio:7} {number:>3}  {' '.join(words):28} {' '.join(glyphs(w) for w in words)}")
    print()
    for piece in FREE_PIECES:
        print(piece, glyphs(piece), dict(places[piece]))


def schema_spell(word, table):
    word = re.sub(r"[cs]h", lambda m: m.group(0)[0], re.sub(r"(?<=[cs])h", "h", word))
    return "".join(table.get(sign, sign) for sign in word)


def schema():
    for name, table in (("shifted", SCHEMA_SHIFTED), ("unshifted", SCHEMA_UNSHIFTED)):
        for title, folio, numbers in SCHEMA_LISTS:
            print(f"\n## {title}, {name}")
            for number, locus, words in lines(folio, numbers):
                if len(words) <= 20:
                    print(f"{number:3} {' '.join(schema_spell(w, table) for w in words):45} {' '.join(words)}")


def autokey_spell(word, shift, backwards):
    """letters of the word moved on by shift ring places, and the place of its last letter (the next shift)"""
    places = [ISIDORE.index(SCHEMA_UNSHIFTED[s]) for s in schema_spell(word, {})
              if s not in MARKS and len(SCHEMA_UNSHIFTED.get(s, "")) == 1 and SCHEMA_UNSHIFTED[s] in ISIDORE]
    letters = "".join(ISIDORE[(p - shift) % len(ISIDORE)] for p in places)
    return (letters[::-1] if backwards else letters).lower() or "·", places[-1] if places else shift


def autokey():
    for backwards in (False, True):
        for start_name, start in STARTS.items():
            print(f"\n# {'backwards' if backwards else 'forwards'}, line start {start_name}")
            for title, folio, numbers in SCHEMA_LISTS:
                print(f"\n## {title}")
                for number, locus, words in lines(folio, numbers):
                    shift, read = start, []
                    for w in words:
                        letters, shift = autokey_spell(w, shift, backwards)
                        read.append(letters)
                    if len(words) <= 20:
                        print(f"{number:3} {' '.join(read):45} {' '.join(words)}")


def reversed_autokey():
    """Night shift: the whole line written backwards (words in reverse order, each word reversed). Then the ending
    that looks ahead to the next written word is a plaintext first letter chosen by the plaintext word before it, an
    ordinary autokey: each plaintext word is moved on by the ring place of the last letter of the word before it.
    Read in plaintext order (the line from its end), the shift starting unshifted or one back. Read by eye only."""
    for start_name, start in STARTS.items():
        print(f"\n# whole line backwards, autokey from the plaintext word before, line start {start_name}")
        for title, folio, numbers in SCHEMA_LISTS:
            print(f"\n## {title}")
            for number, locus, words in lines(folio, numbers):
                shift, read = start, []
                for w in reversed(words):
                    places = [ISIDORE.index(SCHEMA_UNSHIFTED[x]) for x in schema_spell(w, {})[::-1]
                              if x not in MARKS and len(SCHEMA_UNSHIFTED.get(x, "")) == 1 and SCHEMA_UNSHIFTED[x] in ISIDORE]
                    read.append("".join(ISIDORE[(q - shift) % len(ISIDORE)] for q in places).lower() or "·")
                    shift = places[-1] if places else shift
                if len(words) <= 20:
                    print(f"{number:3} {' '.join(read):45} {' '.join(reversed(words))}")


VOWELS = {"o": "o", "a": "a", "e": "e", "i": "i", "h": ""}
STOP_ENDING = re.compile(r"(y|am)$")


def ending_carry():
    tables = {"stop form shifts the next word": (SCHEMA_UNSHIFTED, SCHEMA_SHIFTED),
              "stop form keeps the next word unshifted": (SCHEMA_SHIFTED, SCHEMA_UNSHIFTED)}
    for name, (plain, after_stop) in tables.items():
        print(f"\n# {name}")
        for title, folio, numbers in SCHEMA_LISTS:
            print(f"\n## {title}")
            for number, locus, words in lines(folio, numbers):
                read, table = [], plain
                for w in words:
                    read.append(schema_spell(w, table | VOWELS).lower())
                    table = after_stop if STOP_ENDING.search(w) else plain
                if len(words) <= 20:
                    print(f"{number:3} {' '.join(read):45} {' '.join(words)}")


FRONT_MARK = re.compile(r"^(qo|q|o|y)(?=.)")


def mirror():
    for name, table in (("shifted", SCHEMA_SHIFTED), ("unshifted", SCHEMA_UNSHIFTED)):
        print(f"\n# mirrored words, {name}")
        for title, folio, numbers in SCHEMA_LISTS:
            print(f"\n## {title}")
            for number, locus, words in lines(folio, numbers):
                read = [schema_spell(FRONT_MARK.sub("", w)[::-1], table | VOWELS).lower() for w in words]
                if len(words) <= 20:
                    print(f"{number:3} {' '.join(read):45} {' '.join(words)}")


PLACE_12 = {"shifted": "n", "unshifted": "o"}
FINAL = {"dy": "bus", "y": "us"}


def positional_spell(word, name, table):
    body = FRONT_MARK.sub("", word)
    tail = next((FINAL[e] for e in FINAL if body.endswith(e) and len(body) > len(e)), "")
    body = body[: len(body) - len(next(e for e in FINAL if FINAL[e] == tail))] if tail else body
    last_r = body.endswith("r")
    letters = schema_spell(body[:-1] if last_r else body, table | VOWELS).lower()
    return letters + (PLACE_12[name] if last_r else "") + tail


def positional():
    for name, table in (("shifted", SCHEMA_SHIFTED), ("unshifted", SCHEMA_UNSHIFTED)):
        print(f"\n# by place in the word, {name}")
        for title, folio, numbers in SCHEMA_LISTS:
            print(f"\n## {title}")
            for number, locus, words in lines(folio, numbers):
                if len(words) <= 20:
                    print(f"{number:3} {' '.join(positional_spell(w, name, table) for w in words):45} {' '.join(words)}")


def ring_places(word):
    return [ISIDORE.index(SCHEMA_UNSHIFTED[s]) for s in schema_spell(word, {})
            if s not in MARKS and len(SCHEMA_UNSHIFTED.get(s, "")) == 1 and SCHEMA_UNSHIFTED[s] in ISIDORE]


def shifted_letters(word, shift):
    return "".join(VOWELS.get(s, ISIDORE[(ISIDORE.index(SCHEMA_UNSHIFTED[s]) - shift) % len(ISIDORE)]
                   if len(SCHEMA_UNSHIFTED.get(s, "")) == 1 and SCHEMA_UNSHIFTED[s] in ISIDORE else s)
                   for s in schema_spell(word, {})).lower()


LINE_CARRY_SOURCES = {"first sign of the word above": lambda above: ring_places(above[0])[:1],
                      "last sign of the line above": lambda above: ring_places(above[-1])[-1:]}
LINE_CARRY_SPANS = {"first word": 1, "whole line": None}


def line_carry():
    for source_name, source in LINE_CARRY_SOURCES.items():
        for span_name, span in LINE_CARRY_SPANS.items():
            print(f"\n# shift from the {source_name}, applied to the {span_name}")
            for title, folio, numbers in SCHEMA_LISTS:
                print(f"\n## {title}")
                above = None
                for number, locus, words in lines(folio, numbers):
                    shift = (source(above) or [0])[0] if above else 0
                    count = span or len(words)
                    read = [shifted_letters(w, shift if i < count else 0) for i, w in enumerate(words)]
                    if len(words) <= 20:
                        print(f"{number:3} +{shift:<2} {' '.join(read):45} {' '.join(words)}")
                    above = words


def all_ring_places(word):
    """ring places of every sign that has one, o/a included (place 0)"""
    return [ISIDORE.index(SCHEMA_UNSHIFTED[s]) for s in schema_spell(word, {})
            if s not in "ehi" and len(SCHEMA_UNSHIFTED.get(s, "")) == 1 and SCHEMA_UNSHIFTED[s] in ISIDORE]


def ring_step_spell(word, direction, back):
    places = all_ring_places(word)
    steps = places[:1] + [direction * (b - a) for a, b in zip(places, places[1:])]
    return "".join(ISIDORE[(step - back) % len(ISIDORE)] for step in steps).lower() or "·"


def ring_step():
    for direction_name, direction in (("forwards", 1), ("backwards", -1)):
        for back_name, back in STARTS.items():
            print(f"\n# ring distance {direction_name}, letters {back_name}")
            for title, folio, numbers in SCHEMA_LISTS:
                print(f"\n## {title}")
                for number, locus, words in lines(folio, numbers):
                    if len(words) <= 20:
                        print(f"{number:3} {' '.join(ring_step_spell(w, direction, back) for w in words):45} {' '.join(words)}")


LETTER_NAMES = dict(zip(ISIDORE.lower(), ISIDORE_NAMES))
DIVIDER = re.compile(r"[oa]+")


def divided(word, table, names):
    pieces = [schema_spell(piece, table | {"e": "e", "i": "i", "h": ""}).lower() for piece in DIVIDER.split(word.lstrip("q"))]
    if names:
        pieces = ["".join(LETTER_NAMES.get(c, c) for c in piece) for piece in pieces]
    return "·".join(pieces)


def dividers():
    for names in (False, True):
        for name, table in (("shifted", SCHEMA_SHIFTED), ("unshifted", SCHEMA_UNSHIFTED)):
            print(f"\n# o/a as dividers, {name}{', letter names' if names else ''}")
            for title, folio, numbers in SCHEMA_LISTS:
                print(f"\n## {title}")
                for number, locus, words in lines(folio, numbers):
                    if len(words) <= 20:
                        print(f"{number:3} {' '.join(divided(w, table, names) for w in words):50} {' '.join(words)}")


SWEEP = (-2, -1, 2)


def shift_sweep():
    for backwards in (False, True):
        for shift in SWEEP:
            print(f"\n# shift {shift:+}{', words backwards' if backwards else ''}")
            for title, folio, numbers in SCHEMA_LISTS:
                print(f"\n## {title}")
                for number, locus, words in lines(folio, numbers):
                    read = [shifted_letters(w[::-1] if backwards else w, shift) for w in words]
                    if len(words) <= 20:
                        print(f"{number:3} {' '.join(read):45} {' '.join(words)}")


SKELETON_DROP = re.compile(r"[AEIOUH]")
SKELETON_MIN, SKELETON_SHOWN = 2, 4


def skeleton_candidates():
    from ring_mapping import latin_words
    by_skeleton = defaultdict(list)
    for word, count in latin_words().most_common():
        by_skeleton[SKELETON_DROP.sub("", word)].append(word.lower())
    return by_skeleton


def skeleton():
    candidates = skeleton_candidates()
    for name, table in (("shifted", SCHEMA_SHIFTED), ("unshifted", SCHEMA_UNSHIFTED)):
        for backwards in (False, True):
            print(f"\n# consonant skeleton, {name}{', backwards' if backwards else ''}")
            for title, folio, numbers in SCHEMA_LISTS:
                print(f"\n## {title}")
                for number, locus, words in lines(folio, numbers):
                    if len(words) > 20:
                        continue
                    shown = []
                    for w in words:
                        bone = SKELETON_DROP.sub("", schema_spell(w, table).upper().replace("I", ""))
                        bone = bone[::-1] if backwards else bone
                        found = candidates.get(bone, [])[:SKELETON_SHOWN] if len(bone) >= SKELETON_MIN else []
                        shown.append(f"{bone.lower() or '·'}({'/'.join(found)})" if found else bone.lower() or "·")
                    print(f"{number:3} {' '.join(shown):60} {' '.join(words)}")


MIRROR_RING_TABLES = {"o/a = U": SCHEMA_SHIFTED | {"e": "", "h": ""},
                      "o/a = A": SCHEMA_SHIFTED | {"o": "A", "a": "A", "e": "", "h": ""}}


FINAL_Y = re.compile(r"(?<=.)y$")


def mirror_ring():
    for (name, table), drop_y in [(t, d) for d in (False, True) for t in MIRROR_RING_TABLES.items()]:
        print(f"\n# shifted ring, front mark dropped, reversed, {name}{', final y dropped' if drop_y else ''}")
        for title, folio, numbers in SCHEMA_LISTS:
            print(f"\n## {title}")
            for number, locus, words in lines(folio, numbers):
                if len(words) <= 20:
                    read = [schema_spell(FRONT_MARK.sub("", FINAL_Y.sub("", w) if drop_y else w)[::-1], table).lower()
                            for w in words]
                    print(f"{number:3} {' '.join(read):45} {' '.join(words)}")


IN_RUN = re.compile(r"i*n")
MIRROR_STARTS = {
    "sounds: l r, iin = in, final y silent": {"l": "L", "r": "R", "N": "IN", "Y": ""},
    "sounds, final y = e": {"l": "L", "r": "R", "N": "IN", "Y": "E"},
    "ring letters: l = A, r = C, iin = P, final y silent": {"l": "A", "r": "C", "N": "P", "Y": ""},
    "prefixes: l = AD, r = RE, iin = IN, final y = E": {"l": "AD", "r": "RE", "N": "IN", "Y": "E"},
}


def mirror_starts_spell(word, values):
    body = IN_RUN.sub("N", FRONT_MARK.sub("", word))
    body = body[:-1] + "Y" if body.endswith("y") and len(body) > 1 else body
    table = SCHEMA_SHIFTED | {"e": "", "h": ""} | values
    return schema_spell(body[::-1], table).lower()


def mirror_starts():
    for name, values in MIRROR_STARTS.items():
        print(f"\n# reversed shifted ring, {name}")
        for title, folio, numbers in SCHEMA_LISTS:
            print(f"\n## {title}")
            for number, locus, words in lines(folio, numbers):
                if len(words) <= 20:
                    print(f"{number:3} {' '.join(mirror_starts_spell(w, values) for w in words):45} {' '.join(words)}")


ZODIAC_LABEL_PAGES = ("f70v2", "f70v1", "f71r", "f71v", "f72r1", "f72r2", "f72r3", "f72v3", "f72v2", "f72v1", "f73r",
                      "f73v")
ENDING_LISTS = LISTS[:2] + tuple((f"{page} zodiac labels", page, range(1, 80)) for page in ZODIAC_LABEL_PAGES)


def endings():
    """Partner (ping-pong): the endings alone in list order, one line per list, then the bodies, to see whether the
    ending runs or stays constant like a second small digit. Body and ending split as in ending_or_class.body.
    Read by eye only."""
    from ending_or_class import body
    for title, folio, numbers in ENDING_LISTS:
        words = [w for _, locus, ws in lines(folio, numbers) if title.startswith("f67v1") or locus.startswith("L")
                 for w in ws]
        if not words:
            continue
        split = [(body(w), w[len(body(w)):]) for w in words]
        print(f"\n## {title} ({len(words)} words)")
        print("endings: " + "  ".join(f"{e or '-'} {glyphs(e)}" for _, e in split))
        print("bodies:  " + "  ".join(f"{b or '-'} {glyphs(b)}" for b, _ in split))


MODES = {"--reversed-autokey": reversed_autokey, "--endings": endings, "--mirror-starts": mirror_starts, "--mirror-ring": mirror_ring, "--skeleton": skeleton, "--shift-sweep": shift_sweep, "--dividers": dividers, "--ring-step": ring_step, "--line-carry": line_carry, "--positional": positional, "--mirror": mirror, "--ending-carry": ending_carry, "--autokey": autokey, "--schema": schema, "--label-pieces": label_pieces, "--moving-key": moving_key, "--lists-of-17": lists_of_17}
if __name__ == "__main__":
    MODES.get(sys.argv[-1], main)()
