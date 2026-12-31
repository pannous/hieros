#!/usr/bin/env python3
"""Does the last word of a line still steer the first word of the next line in the same paragraph?
Openings of the first word by the ending of the line above, against the same with the line beginnings dealt again
among the lines of one page (so that a page's own habits cannot fake a link). Beside it the same cells inside the line.
"--verse" (user's choice, 2026-12-31): does the link from the last letter of a word to the first of the next stop at the end of a verse line?
Latin, Middle High German, Sanskrit and Chinese verse, Chinese spells (dharani), beside prose cut into lines of the same length (sources: data/verse/README.md).
"--once": is the link only made by repeats? every line and every pair of neighbours counted once.
"--rules": which last sound seeks or avoids which first sound, Voynich beside the spells.
"--places": does an ending seek a start made at the same place in the mouth?
"--names": do foreign names in Chinese characters (foreign_names.txt) join inside by that rule?
usage: PYTHONPATH=. python3 across_lines.py [--verse|--once|--rules|--places|--names] > across_lines[_verse|_once|_rules|_places|_names].out"""
import html
import random
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

from edge_by_hand import information
from place_tables import bits
from repeat_pool import SEED
from voynich_corpus import tokens

DEALS = 2000
OPENINGS = ("qo", "o", "y", "ch", "sh", "d", "s", "a", "l")
ENDINGS = {"-y": "y", "-n": "n", "-r": "r", "-l": "l", "-m": "m"}
RANGE = (0.05, 0.95)
LANGUAGES = "AB"
VERSE_DATA = Path(__file__).parent / "data" / "verse"
RULE_FLOOR, RULES_SHOWN = 4, 12  # expected joints a rule needs to be shown
SAME_PLACE = (("ŋ", "back k g"), ("n", "teeth t d n"), ("m", "lips p b m"), ("t", "l"))  # ending, start: the rule of the spells
FOREIGN_NAMES, NAME_DEALS = Path(__file__).parent / "foreign_names.txt", 2000
PLACES = {  # endings, and starts by place in the mouth; Voynich signs as one_sign writes them: C = ch, S = sh, capitals = benched tall signs
    "Chinese": ("ŋnmt", {"back k g": "kgɡqŋ", "teeth t d n": "tdnʈɖɳ", "s ts": "sʃɕʂczʑ", "lips p b m": "pbmfv", "l": "l"}),
    "Voynich": ("ynlr", {"q": "q", "k t": "kt", "ch": "C", "sh s": "Ss", "d": "d", "l r": "lr", "o a y": "oay"})}
BLOCK = 20  # verse lines dealt among each other, the size of a Voynich page
VERSE_DEALS, SAMPLES = 50, 20
PROSE_LINE = {"Latin": 6, "German": 7, "Sanskrit": 5}  # words, as long as the verse lines


def lines_of(language):
    lines = defaultdict(list)
    for t in tokens():
        if t.locus == "P" and t.L == language:
            lines[t.folio, t.line].append(t)
    return lines


def across(lines):
    """page -> [(last word of a line, first word of the next)], inside paragraphs only"""
    pages = defaultdict(list)
    for (folio, number), line in lines.items():
        below = lines.get((folio, number + 1))
        if below and not line[0].para_end and not below[0].para_start:
            pages[folio].append((line[-1].word, below[0].word))
    return pages


def share(pairs, ending, opening):
    nexts = [b for a, b in pairs if a.endswith(ending)]
    return sum(b.startswith(opening) for b in nexts) / len(nexts), len(nexts)


def dealt(pages, rng):
    out = []
    for pairs in pages.values():
        above, below = zip(*pairs)
        out += zip(above, rng.sample(below, len(below)))
    return out


def plain(text):
    """words in small letters without accents; a letter's own mark (ṃ, ḥ, ś) is lost, long vowels become short"""
    return re.findall("[a-z]+", "".join(c for c in unicodedata.normalize("NFD", text.lower()) if not unicodedata.combining(c)))


def page_text(name, line_mark):
    raw = (VERSE_DATA / name).read_text(errors="replace")
    raw = re.sub(r"<span style=\"font-size[^>]*>.*?</span>", "", raw)  # verse numbers
    return html.unescape(re.sub(r"<[^>]+>", "", re.sub(line_mark, "\n", raw.replace("\r", "").replace("\n", " "))))


def verse_lines(names, line_mark):
    lines = [plain(line) for name in names for line in page_text(name, line_mark).split("\n")]
    return [line for line in lines if 3 <= len(line) <= 14]


def cut(words, length):
    return [words[i:i + length] for i in range(0, len(words) - length, length)]


def sanskrit():
    """half verses of the Hitopadeśa and its prose; both written with the sounds linked"""
    text = (VERSE_DATA / "hitopadesa.txt").read_text().split("\n# Text")[-1]
    blocks = [b.strip() for b in re.split(r"\n\s*\n", text)]
    verses = [b for b in blocks if re.search(r"// hit_", b)]
    prose = [b for b in blocks if b not in set(verses)]
    halves = [plain(re.sub(r"//.*", "", half)) for b in verses for half in b.split("\n")]
    return [h for h in halves if len(h) >= 3], cut(plain(" ".join(prose)), PROSE_LINE["Sanskrit"])


def chinese():
    from chinese_varieties import CORE, readings
    from sequence_fit import HAN, genre_text
    from weight_ring import SPELL_CHARACTERS
    for name, source in CORE.items():
        known = readings(source)
        for kind, genre in (("verse", "verse"), ("spells", "dharani"), ("medical prose, ends at the commas", "medical")):
            runs = [[known.get(c) or known.get(SPELL_CHARACTERS.get(c)) for c in run] for run in HAN.findall(genre_text(genre))]
            yield f"Chinese {kind}, {name}", [run for run in runs if len(run) >= 3 and all(run)]


def verse_texts():
    from own_or_next import LANGUAGES as PLAIN_WORDS
    from word_edges import voynich
    yield from ((f"Voynich, {name}", [line for line in lines if len(line) >= 3]) for name, lines in voynich().items())
    yield "Latin verse, Vergil", verse_lines([f"vergil_aeneid{n}.html" for n in (1, 2, 4, 6)], "<br ?/?>")
    yield "Latin prose, Caesar", cut(plain(page_text("caesar_gallic1.html", "<br ?/?>")), PROSE_LINE["Latin"])
    yield "German verse, Nibelungen B", verse_lines([f"nibelungen_b_{n:02}.html" for n in range(1, 13)], "</?h3[^>]*>")
    yield "German prose, Megenberg", cut(plain(" ".join(PLAIN_WORDS["Bavarian"])), PROSE_LINE["German"])
    verses, prose = sanskrit()
    yield "Sanskrit verse, Hitopadesha", verses
    yield "Sanskrit prose, Hitopadesha", prose
    yield from chinese()


def tie(blocks, rng):
    """millibits that the last letter tells about the next first one, above the second words dealt inside their block"""
    flat = [p for block in blocks for p in block]
    chance = sum(bits([p for block in blocks for p in zip([a for a, _ in block], rng.sample([b for _, b in block], len(block)))])
                 for _ in range(VERSE_DEALS)) / VERSE_DEALS
    return 1000 * (bits(flat) - chance)


def verse():
    rng = random.Random(SEED)
    print("Link from the last letter of a word to the first letter of the next, millibits above chance (next words dealt among "
          f"{BLOCK} lines). 'inside' is measured on as many joints as there are line ends, mean of {SAMPLES} draws [lowest - highest].\n")
    print(f"{'text':52} {'lines':>6} {'inside the line':>24} {'across its end':>15}")
    for name, lines in verse_texts():
        blocks = [lines[i:i + BLOCK] for i in range(0, len(lines) - BLOCK, BLOCK)]
        ends = [[(a[-1][-1], b[0][0]) for a, b in zip(block, block[1:])] for block in blocks]
        joints = [[(a[-1], b[0]) for line in block for a, b in zip(line, line[1:])] for block in blocks]
        inside = sorted(tie([rng.sample(j, min(len(j), len(e))) for j, e in zip(joints, ends)], rng) for _ in range(SAMPLES))
        print(f"{name:52} {len(lines):6} {sum(inside) / SAMPLES:8.1f} [{inside[0]:5.1f} - {inside[-1]:5.1f}] {tie(ends, rng):15.1f}   "
              f"{' '.join(lines[len(lines) // 2])}", flush=True)


def once():
    """the link inside the line when repeats are taken out: every line once, then every pair of neighbours once (dealt in one block)"""
    rng = random.Random(SEED)
    print(f"{'text':52} {'all':>8} {'lines once':>11} {'pairs once':>11}   different pairs")
    for name, lines in verse_texts():
        if not re.search("Voynich|spells|Chinese verse|Sanskrit", name):
            continue
        lines_once = [list(line) for line in dict.fromkeys(map(tuple, lines))]
        joints = [[pair for line in kept for pair in zip(line, line[1:])] for kept in (lines, lines_once)]
        joints.append(sorted(set(joints[1])))
        ties = [tie([[(a[-1], b[0]) for a, b in pairs]], rng) for pairs in joints]
        print(f"{name:52} {ties[0]:8.1f} {ties[1]:11.1f} {ties[2]:11.1f}   {len(joints[2])}", flush=True)


def rules():
    """which last sound goes with which first sound, every pair of neighbours once: found / expected, strongest first"""
    for name, lines in verse_texts():
        if not re.search("Voynich|spells|Sanskrit verse", name):
            continue
        pairs = {pair for line in lines for pair in zip(line, line[1:])}
        joints = Counter((a[-1], b[0]) for a, b in pairs)
        ends, starts = Counter(a[-1] for a, _ in pairs), Counter(b[0] for _, b in pairs)
        pull = {(e, s): (joints[e, s] - ends[e] * starts[s] / len(pairs)) / (ends[e] * starts[s] / len(pairs)) ** .5
                for e in ends for s in starts if ends[e] * starts[s] / len(pairs) >= RULE_FLOOR}
        print(f"\n{name} ({len(pairs)} pairs)")
        for title, order in (("seek", sorted(pull, key=pull.get, reverse=True)), ("avoid", sorted(pull, key=pull.get))):
            print(f"  {title:5}", "  ".join(f"-{e} {s}- {joints[e, s]}/{ends[e] * starts[s] / len(pairs):.0f}" for e, s in order[:RULES_SHOWN]))


def places():
    """does an ending seek a start made at the same place in the mouth? every pair of neighbours once: found / expected"""
    for name, lines in verse_texts():
        if not re.search("Voynich|spells|Chinese verse", name):
            continue
        pairs = {pair for line in lines for pair in zip(line, line[1:])}
        joints = Counter((a[-1], b[0]) for a, b in pairs)
        ends, starts = Counter(a[-1] for a, _ in pairs), Counter(b[0] for _, b in pairs)
        endings, classes = PLACES["Voynich" if "Voynich" in name else "Chinese"]
        print(f"\n{name} ({len(pairs)} pairs)")
        for e in filter(ends.get, endings):
            print(f"  -{e}  " + "  ".join(f"{title} {sum(joints[e, s] for s in signs)}/{sum(ends[e] * starts[s] for s in signs) / len(pairs):.0f}"
                                         for title, signs in classes.items()))


def same_place(blocks, rng):
    """joints at the same place in the mouth: found, mean when the second words are dealt anew, share of deals with as many"""
    pairs = [(a[-1], b[0]) for a, b in blocks]
    classes = PLACES["Chinese"][1]
    fits = lambda chosen: sum(any(e == ending and s in classes[start] for ending, start in SAME_PLACE) for e, s in chosen)  # noqa: E731
    found = fits(pairs)
    ends, starts = zip(*pairs)
    chance = [fits(zip(ends, rng.sample(starts, len(starts)))) for _ in range(NAME_DEALS)]
    return found, sum(chance) / NAME_DEALS, sum(c >= found for c in chance) / NAME_DEALS


def names():
    """do foreign names in Chinese characters join inside by the rule of the spells?"""
    from chinese_varieties import CORE, readings
    from sequence_fit import genre_text
    from weight_ring import SPELL_CHARACTERS
    rng = random.Random(SEED)
    groups = dict(line.split(": ") for line in FOREIGN_NAMES.read_text().splitlines() if line and line[0] != "#")
    groups = {group: text.split() for group, text in groups.items()}
    books = genre_text("medical") + genre_text("buddhist")
    print("in our own books: " + ", ".join(f"{group} {sum(n in books for n in found)} of {len(found)}" for group, found in groups.items()))
    groups["all names"] = sorted({n for found in groups.values() for n in found})
    plain = [run for run in re.findall("[一-鿿]+", genre_text("medical")) if len(run) >= 2]
    groups["plain medical words"] = [run[:3] for run in rng.sample(plain, 4 * len(groups["all names"]))]
    for dialect, source in CORE.items():
        known = readings(source)
        print(f"\n{dialect}: same place found / expected (deals with as many)")
        for group, found in groups.items():
            heard = [[known.get(c) or known.get(SPELL_CHARACTERS.get(c)) for c in name] for name in found]
            joints = {(x, y): (a, b) for name, sounds in zip(found, heard) for x, y, a, b in zip(name, name[1:], sounds, sounds[1:]) if a and b}
            hit, chance, share_as_good = same_place(joints.values(), rng)
            shown = [x + y for (x, y), pair in joints.items() if any(pair[0][-1] == e and pair[1][0] in PLACES["Chinese"][1][s] for e, s in SAME_PLACE)]
            print(f"  {group:20} {hit:3} / {chance:5.1f} ({share_as_good:.3f}) of {len(joints):4}  {' '.join(shown[:16])}")


def main():
    if "--names" in sys.argv:
        return names()
    if "--places" in sys.argv:
        return places()
    if "--rules" in sys.argv:
        return rules()
    if "--once" in sys.argv:
        return once()
    if "--verse" in sys.argv:
        return verse()
    rng = random.Random(SEED)
    for language in LANGUAGES:
        lines = lines_of(language)
        pages = across(lines)
        real = [p for pairs in pages.values() for p in pairs]
        deals = [dealt(pages, rng) for _ in range(DEALS)]
        inside = [(a.word, b.word) for line in lines.values() for a, b in zip(line, line[1:]) if not b.after_gap]
        chance = sorted(information(d) for d in deals)
        above = sum(c >= information(real) for c in chance) / DEALS
        print(f"language {language}: {len(real)} line ends; link across the line end {information(real) - sum(chance) / DEALS:+.3f} bits, "
              f"as high by chance in {above:.1%} of deals")
        print("  share of openings after each ending: across the line end [chance, 90 % range] | inside the line")
        for name, ending in ENDINGS.items():
            print(f"  {name} ({share(real, ending, 'qo')[1]} line ends)")
            for opening in OPENINGS:
                value = share(real, ending, opening)[0]
                spread = sorted(share(d, ending, opening)[0] for d in deals)
                low, high = (spread[int(q * DEALS)] for q in RANGE)
                mark = "  <-- outside" if not low <= value <= high else ""
                print(f"     {opening + '-':4}{value:6.1%} [{low:5.1%} -{high:6.1%}] | {share(inside, ending, opening)[0]:6.1%}{mark}")
        print()


if __name__ == "__main__":
    sys.exit(main())
