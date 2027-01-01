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
"--values": which place in the mouth would each Voynich ending and start need, if its joints were those of the spells?
"--spelling": when a word is exchanged in the same frame (爍皤囉 / 室皤囉), does the start of the syllable stay or its ending?
"--groups": is the link of the spells only inside a group of Indian words or also across the 。 between two groups?
"--breaks": could a Voynich line hide breaks where the next word starts freely, and is the link even along the line?
"--strays": the few joints that break the rules, with their words, places and pages, to be read by eye.
"--canon": the same for the 8,545 spells of the Buddhist canon: link inside double sounds, side by side, over gaps, over group ends.
"--fillers": old Chinese songs with their filler sounds written in: do they link, do their pairs return?
"--spoken": Min of Matsu written as it is spoken, with the changed first sounds: how strong is the link, do pairs return?
usage: PYTHONPATH=. python3 across_lines.py [--verse|--once|--rules|--places|--names|--values|--spelling|--groups|--breaks|--strays|--canon|--fillers|--spoken] > across_lines[_verse|_once|...].out"""
import html
import json
import random
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from itertools import combinations, groupby, product
from math import exp, lgamma, log, log2
from pathlib import Path

from edge_by_hand import information
from place_tables import bits
from repeat_pool import SEED
import numpy as np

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
ENDING_CLASSES, VOYNICH_ENDS, VOYNICH_STARTS = ("ŋ", "n", "m", "t", "k", "p", "vowel"), "ynlrso", "qktCSsdlr"
FEWEST_ENDINGS, SMOOTH, STIRRED_KEYS = 3, 3, 40  # different ending sounds a key must have; added to counts of small tables
PLACES = {  # endings, and starts by place in the mouth; Voynich signs as one_sign writes them: C = ch, S = sh, capitals = benched tall signs
    "Chinese": ("ŋnmt", {"back k g": "kgɡqŋ", "teeth t d n": "tdnʈɖɳ", "s ts": "sʃɕʂczʑ", "lips p b m": "pbmfv", "l": "l"}),
    "Voynich": ("ynlr", {"q": "q", "k t": "kt", "ch": "C", "sh s": "Ss", "d": "d", "l r": "lr", "o a y": "oay"})}
SPELL_JOINTS = {"inside": r"(?=([㐀-鿿])([㐀-鿿]))", "across": r"([㐀-鿿])[。，、]\s*(?=([㐀-鿿]))"}
CLOSING_SOUNDS = "ŋnmtkpʔh"
LINE_END_WORDS = {"am", "ary", "aly", "dam", "arom"}
STRAY = 0.25  # a joint found this seldom against chance breaks a rule
BREAK_FLOOR, PLACES_SHOWN = 25, 7  # expected joints an avoided start needs; joints of the line measured one by one
CANON, CANON_SIZE = Path(__file__).parent / "data" / "dharani_cbeta" / "spells.tsv", 1900
CANON_TWINS = dict(zip("嚩嚕儞抳隷曩鉢吒誐拏毘謨弭哆攞覩訶㘑㗚囕娜埵唎囉蘖抧", "縛魯你尼隸囊缽咤我拿毗模米多羅睹呵隸栗覽那朵利羅糵支"))  # spell characters = a plain one with a mark
SONGS = Path(__file__).parent / "data" / "chant" / "china_songs"  # 樂府詩集 54 and 19, zh.wikisource raw pages, fetched 2027-01-01
PRIMER = Path(__file__).parent / "data" / "matsu" / "primer.txt"  # 馬祖福州話口語速成, 2013, www.matsu.idv.tw, pdftotext -layout
ESSAYS = Path(__file__).parent / "data" / "matsu" / "voice" / "posts.json"  # voiceofmatsu.com, its own posts interface, fetched 2027-01-01
ESSAY_TITLES = ("冬至", "霜降", "寒露", "秋分", "老艄你去點所囉？")
PRIMER_LETTERS = {"tsh": "C", "ts": "Z", "ph": "P", "th": "T", "kh": "K", "ng": "ŋ"}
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


def sound_of(source, more_twins=()):
    """character -> syllable in one dialect; a rare spell character by its common twin"""
    from chinese_varieties import readings
    from weight_ring import SPELL_CHARACTERS
    known, twins = readings(source), {**dict(more_twins), **SPELL_CHARACTERS}
    return lambda c: known.get(c) or known.get(twins.get(c))


def canon_spells():
    """author, spell: the marked spells of the canon (spell_corpus.py)"""
    return [line.split("\t")[1:] for line in CANON.read_text(encoding="utf8").splitlines()]


def canon():
    """the spells of the canon, a hundred times as many as above: how strong is the link inside a double sound (娑嚩²), between characters without a gap,
    over a gap, over the end of a numbered group? Every pair once, each kind measured on CANON_SIZE pairs; the Voynich beside it"""
    from chinese_varieties import CORE
    from word_edges import voynich
    rng = random.Random(SEED)
    joints = defaultdict(set)
    for _, spell in canon_spells():
        signs = [(m[1], m[2]) for m in re.finditer(r"(.)([² 。□]*)", spell)]
        for (a, gap), (b, after) in zip(signs, signs[1:]):
            kind = "group end" if "。" in gap else "gap" if " " in gap else "double sound" if "²" in after else "side by side"
            if "□" not in a + gap + b:
                joints[kind].add((a, b))

    def measured(pairs):
        draws = [tie([rng.sample(pairs, CANON_SIZE)], rng) for _ in range(SAMPLES)] if len(pairs) >= CANON_SIZE else [float("nan")]
        return f"{sum(draws) / len(draws):6.0f} [{min(draws):4.0f} {max(draws):4.0f}] of {len(pairs):6}"
    print(f"millibits above chance, every pair once, {SAMPLES} draws of {CANON_SIZE} pairs [lowest highest] of all pairs\n")
    for dialect, source in CORE.items():
        sound = sound_of(source, CANON_TWINS)
        heard = {kind: [(sound(a)[-1], sound(b)[0]) for a, b in sorted(pairs) if sound(a) and sound(b)] for kind, pairs in joints.items()}
        print(f"{dialect:24}" + "   ".join(f"{kind}: {measured(heard[kind])}" for kind in ("double sound", "side by side", "gap", "group end")), flush=True)
    for name, lines in voynich().items():
        pairs = sorted({pair for line in lines for pair in zip(line, line[1:])})
        print(f"{name:24}between words: {measured([(a[-1], b[0]) for a, b in pairs])}")


def chinese():
    from chinese_varieties import CORE
    from sequence_fit import HAN, genre_text
    for name, source in CORE.items():
        sound = sound_of(source)
        for kind, genre in (("verse", "verse"), ("spells", "dharani"), ("medical prose, ends at the commas", "medical")):
            runs = [[sound(c) for c in run] for run in HAN.findall(genre_text(genre))]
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


def class_table(lines):
    """(ending class, start class) -> found, every pair of neighbours once"""
    classes = PLACES["Chinese"][1]
    start_class = {sign: title for title, signs in classes.items() for sign in signs}
    pairs = {pair for line in lines for pair in zip(line, line[1:])}
    return Counter((a[-1] if a[-1] in ENDING_CLASSES else ENDING_CLASSES[-1], start_class[b[0]]) for a, b in pairs if b[0] in start_class)


def expected(table):
    ends, starts, size = Counter(), Counter(), sum(table.values())
    for (e, s), n in table.items():
        ends[e] += n
        starts[s] += n
    return {(e, s): ends[e] * starts[s] / size for e in ends for s in starts}


def best_values(found, leaning):
    """every way to give the endings a class; each start then takes the class that suits best. -> [(millibits per joint, endings, starts)], best first"""
    ends, starts = sorted({e for e, _ in found}), sorted({s for _, s in found})
    sounds, openings = sorted({e for e, _ in leaning}), sorted({s for _, s in leaning})
    chance = expected(found)  # only what goes beyond chance counts, else every sign becomes the strongest pair (m before lips)
    counts = np.array([[found[e, s] - chance[e, s] for s in starts] for e in ends], float)
    lean = np.array([[leaning[sound, opening] for opening in openings] for sound in sounds])
    given = np.array([way for way in product(range(len(sounds)), repeat=len(ends)) if len(set(way)) >= FEWEST_ENDINGS])
    gain = sum(np.einsum("s,wo->wso", counts[e], lean[given[:, e]]) for e in range(len(ends)))  # way, start, opening
    score, chosen = 1000 * gain.max(2).sum(1) / sum(found.values()), gain.argmax(2)
    return [(score[w], {e: sounds[g] for e, g in zip(ends, given[w])}, {s: openings[o] for s, o in zip(starts, chosen[w])}) for w in np.argsort(-score)]


def values():
    """which place in the mouth would every Voynich ending and start need, if its joints were those of the spells?"""
    texts = dict(verse_texts())
    spells = {name.split(", ", 1)[1]: class_table(lines) for name, lines in texts.items() if "spells" in name and "Wu" not in name}
    rng = random.Random(SEED)
    leanings = {}
    for dialect, table in spells.items():
        chance = expected(table)
        leanings[dialect] = {pair: log2((table[pair] + SMOOTH) / (chance[pair] + SMOOTH)) for pair in chance}
    print("Check: sounds of one dialect hidden, looked for with the table of another (right endings, right starts)")
    for hidden, reader in (("Hakka (Meixian, 1900s)", "Tang"), ("Tang", "Cantonese"), ("Min (Taiwan)", "Hakka (Meixian, 1900s)")):
        score, ends, starts = best_values(spells[hidden], leanings[reader])[0]
        print(f"  {hidden} read with {reader}: {score:.0f} millibits, endings {sum(k == v for k, v in ends.items())} of {len(ends)}, "
              f"starts {sum(k == v for k, v in starts.items())} of {len(starts)}  {ends} {starts}")
    for name in ("Voynich, Currier A", "Voynich, Currier B"):
        pairs = {pair for line in texts[name] for pair in zip(line, line[1:])}
        found = Counter((a[-1], b[0]) for a, b in pairs if a[-1] in VOYNICH_ENDS and b[0] in VOYNICH_STARTS)
        chance = expected(found)
        for dialect, leaning in leanings.items():
            ways = best_values(found, leaning)
            stirred = []
            for _ in range(STIRRED_KEYS):
                mixed = Counter()
                for s in VOYNICH_STARTS:
                    order = rng.sample(VOYNICH_ENDS, len(VOYNICH_ENDS))
                    for e, other in zip(VOYNICH_ENDS, order):
                        mixed[e, s] = chance[e, s] * found[other, s] / chance[other, s]
                stirred.append(best_values(mixed, leaning)[0][0])
            old = next(i for i, (_, ends, _) in enumerate(ways) if ends["y"] == "ŋ" and ends["n"] == "n")
            print(f"\n{name}, {dialect}: best {ways[0][0]:.0f} millibits, stirred joints as good {sum(x >= ways[0][0] for x in stirred)} of {STIRRED_KEYS} "
                  f"(mean {sum(stirred) / STIRRED_KEYS:.0f}); best with -y = ŋ, -n = n: {ways[old][0]:.0f}, place {old + 1} of {len(ways)}")
            for score, ends, starts in (*ways[:3], ways[old]):
                print(f"  {score:4.0f}  " + " ".join(f"-{e}={v}" for e, v in ends.items()) + "  |  " + " ".join(f"{s}-={v.split()[0]}" for s, v in starts.items()))


def exchanges(lines, before, after):
    """two different words that stand in one and the same frame (so many words before and after), each pair once"""
    frames = defaultdict(set)
    for line in lines:
        for i in range(before, len(line) - after):
            frames[tuple(line[i - before:i]), tuple(line[i + 1:i + 1 + after])].add(line[i])
    return {pair for words in frames.values() for pair in combinations(sorted(words), 2)}


def exchanges_with_rules_held(lines):
    """share of exchanged words with the same first / last sign, against words exchanged in other frames whose neighbours touch with the same
    two signs: what the joining rules alone would give."""
    rng = random.Random(SEED)
    frames = defaultdict(set)
    for line in lines:
        for before, word, after in zip(line, line[1:], line[2:]):
            frames[before, after].add(word)
    by_touch = defaultdict(list)
    for (before, after), words in frames.items():
        by_touch[before[-1], after[0]] += [(pair, (before, after)) for pair in combinations(sorted(words), 2)]
    found, chance, total = [0, 0], [0.0, 0.0], 0
    for exchanged in by_touch.values():
        for pair, frame in exchanged:
            elsewhere = [word for other, place in exchanged if place != frame for word in other]
            if not elsewhere:
                continue
            for word, partner in (pair, pair[::-1]):
                others = [w for w in rng.choices(elsewhere, k=NAME_DEALS // 10) if w != word]
                if not others:
                    continue
                total += 1
                for i, sign in enumerate((0, -1)):
                    found[i] += word[sign] == partner[sign]
                    chance[i] += sum(w[sign] == word[sign] for w in others) / len(others)
    return [n / total for n in found], [n / total for n in chance]


def spelling():
    """a foreign word written with other characters: does the start of the syllable stay, or its ending? Words exchanged in the same frame
    against any two words of the text (each word counted as often as it is exchanged)"""
    from chinese_varieties import CORE
    from sequence_fit import HAN, genre_text
    from word_edges import voynich
    rng = random.Random(SEED)
    place = {sign: title for title, signs in PLACES["Chinese"][1].items() for sign in signs}

    def report(name, pairs, start, ending, shown):
        left, right = zip(*pairs)
        found = [sum(part(a) == part(b) for a, b in pairs) for part in (start, ending)]
        deals = [[p for p in zip(left, rng.sample(right, len(right))) if p[0] != p[1]] for _ in range(NAME_DEALS // 10)]
        chance = [sum(sum(part(a) == part(b) for a, b in d) / len(d) for d in deals) / len(deals) for part in (start, ending)]
        print(f"{name:34} {len(pairs):6} exchanges  same start {found[0] / len(pairs):4.0%} (chance {chance[0]:4.0%})  "
              f"same ending {found[1] / len(pairs):4.0%} (chance {chance[1]:4.0%})   {shown}")
    for kind, genre in (("spells", "dharani"), ("medical", "medical"), ("sutras", "buddhist")):
        runs = [list(run) for run in dict.fromkeys(HAN.findall(genre_text(genre)))]
        pairs = exchanges(runs, 2, 1) | exchanges(runs, 1, 2)
        for dialect, source in CORE.items():
            sound = sound_of(source)
            heard = sorted(p for p in pairs if sound(p[0]) and sound(p[1]))
            alike = [a + b for a, b in heard if place.get(sound(a)[0], sound(a)[0]) == place.get(sound(b)[0], sound(b)[0])]
            report(f"{kind}, {dialect}", heard, lambda c, sound=sound: place.get(sound(c)[0], sound(c)[0]),
                   lambda c, sound=sound: sound(c)[-1] if sound(c)[-1] in CLOSING_SOUNDS else "open", " ".join(alike[:14]) if kind == "spells" else "")
    for name, lines in voynich().items():
        pairs = sorted(exchanges(lines, 1, 1))
        report(f"Voynich, {name}", pairs, lambda w: w[0], lambda w: w[-1], "frame of one word on each side")
        found, chance = exchanges_with_rules_held(lines)
        print(f"{'   joining rules held':34} same start {found[0]:4.0%} (chance {chance[0]:4.0%})  same ending {found[1]:4.0%} (chance {chance[1]:4.0%})")


def groups():
    """the spells set a 。 after every one to three Indian words: is the link only inside such a group (man-tra), or also from group to group?
    Every pair of neighbours once; inside is measured on as many pairs as there are across, mean of SAMPLES draws"""
    from chinese_varieties import CORE
    from sequence_fit import genre_text
    rng = random.Random(SEED)
    text = genre_text("dharani")
    neighbours = {title: sorted({(m[1], m[2]) for m in re.finditer(pattern, text)}) for title, pattern in SPELL_JOINTS.items()}
    print("millibits from the last sound to the next first one, above chance; closed = the first of the two ends in a consonant\n")
    for dialect, source in CORE.items():
        sound = sound_of(source)
        pairs = {title: [(sound(a), sound(b)) for a, b in found if sound(a) and sound(b)] for title, found in neighbours.items()}
        size = len(pairs["across"])
        inside = sorted(tie([[(a[-1], b[0]) for a, b in rng.sample(pairs["inside"], size)]], rng) for _ in range(SAMPLES))
        across_groups = tie([[(a[-1], b[0]) for a, b in pairs["across"]]], rng)
        closed = {title: sum(a[-1] in CLOSING_SOUNDS for a, _ in found) / len(found) for title, found in pairs.items()}
        print(f"{dialect:24} pairs {len(pairs['inside']):5} inside {size:4} across   link inside {sum(inside) / SAMPLES:6.1f} "
              f"[{inside[0]:6.1f} - {inside[-1]:6.1f}]  across {across_groups:6.1f}   closed inside {closed['inside']:4.0%}  across {closed['across']:4.0%}",
              flush=True)


def most_free(found, expected_count):
    """the largest true share of the expected joints that still gives so few in one of twenty cases (Poisson)"""
    share_free = found / expected_count
    while sum(exp(k * log(share_free * expected_count) - share_free * expected_count - lgamma(k + 1)) if share_free else 1.0
              for k in range(found + 1)) > 0.05:
        share_free += 0.005
    return share_free


def stretches(language):
    """the lines of running text, cut at the drawings"""
    out = []
    for line in lines_of(language).values():
        for i, t in enumerate(line):
            if not i or t.after_gap:
                out.append([])
            out[-1].append(t)
    return out


def strays():
    """the joints that break the rules (at most STRAY of what is expected): with which words, at which place of the line, on which pages?"""
    from free_spellings import one_sign
    for language in LANGUAGES:
        joints = [(a, b, i, len(line) - 1, line) for line in stretches(language) for i, (a, b) in enumerate(zip(line, line[1:]))]
        touch = [(one_sign(a.word)[-1], one_sign(b.word)[0]) for a, b, *_ in joints]
        found, ends, starts = Counter(touch), Counter(e for e, _ in touch), Counter(s for _, s in touch)
        avoided = {pair for pair in product(ends, starts) if ends[pair[0]] * starts[pair[1]] / len(touch) >= BREAK_FLOOR
                   and found[pair] <= STRAY * ends[pair[0]] * starts[pair[1]] / len(touch)}
        odd = [joint for joint, pair in zip(joints, touch) if pair in avoided]
        print(f"\nCurrier {language}: {len(joints)} joints, {len(odd)} break a rule: "
              + ", ".join(f"-{e} {s}- {found[e, s]}/{ends[e] * starts[s] / len(touch):.0f}" for e, s in sorted(avoided, key=found.get, reverse=True)))
        kinds = {"first joint of the line": lambda j: j[2] == 0, "last joint": lambda j: j[2] == j[3] - 1,
                 "first line of a paragraph": lambda j: j[0].para_start, "word before has 1-2 signs": lambda j: len(one_sign(j[0].word)) <= 2,
                 "word after has 1-2 signs": lambda j: len(one_sign(j[1].word)) <= 2}
        for title, kind in kinds.items():
            print(f"  {title:28} {sum(map(kind, odd)) / len(odd):4.0%} of them, {sum(map(kind, joints)) / len(joints):4.0%} of all joints")
        groups_of_joints = {"first joint": lambda j: j[2] == 0 < j[3] - 1, "in between": lambda j: 0 < j[2] < j[3] - 1, "last joint": lambda j: j[2] == j[3] - 1,
                            "last joint without am, ary, aly …": lambda j: j[2] == j[3] - 1 and j[1].word not in LINE_END_WORDS,
                            **{f"pages {title}": lambda j, sign=sign: j[0].I == sign for title, sign in (("stars", "S"), ("bath", "B"), ("herbal", "H"))}}
        print("  each place against its own endings and starts, found/expected:")
        for title, kind in groups_of_joints.items():
            here = [pair for joint, pair in zip(joints, touch) if kind(joint)]
            e_here, s_here = Counter(e for e, _ in here), Counter(s for _, s in here)
            if here:
                print(f"    {title:32} {sum(pair in avoided for pair in here):3}/{sum(e_here[e] * s_here[s] / len(here) for e, s in avoided):.0f}   "
                      + ", ".join(f"-{e} {s}- {here.count((e, s))}/{e_here[e] * s_here[s] / len(here):.0f}" for e, s in sorted(avoided, key=found.get, reverse=True)[:4]))
        for title, side in (("before", 0), ("after", 1)):
            everywhere = Counter(j[side].word for j in joints)
            print(f"  words {title}: " + ", ".join(f"{w} {n} (of {everywhere[w]})" for w, n in Counter(j[side].word for j in odd).most_common(14)))
        pages = Counter(j[0].folio for j in joints)
        crowded = sorted(((n, len(odd) * pages[f] / len(joints), f) for f, n in Counter(j[0].folio for j in odd).items()), key=lambda x: x[1] - x[0])
        print("  pages: " + ", ".join(f"{f} {n} (expected {e:.1f})" for n, e, f in crowded[:10]))
        own = defaultdict(list)
        for joint, pair in zip(joints, touch):
            own[joint[0].folio].append(pair)
        rows = []
        for folio, here in own.items():
            e_here, s_here = Counter(e for e, _ in here), Counter(s for _, s in here)
            rows.append((sum(pair in avoided for pair in here), sum(e_here[e] * s_here[s] / len(here) for e, s in avoided), folio))
        usual = sum(n for n, *_ in rows) / sum(e for _, e, _ in rows)
        spread = sum((n - usual * e) ** 2 / (usual * e) for n, e, _ in rows if usual * e >= 1)
        print(f"  against the page's own endings and starts: usual share {usual:.0%}; spread over {sum(usual * e >= 1 for _, e, _ in rows)} pages {spread:.0f} (even rule: as many as pages); "
              "most: " + ", ".join(f"{f} {n}/{e:.0f}" for n, e, f in sorted(rows, key=lambda r: usual * r[1] - r[0])[:8])
              + "; fewest: " + ", ".join(f"{f} {n}/{e:.0f}" for n, e, f in sorted(rows, key=lambda r: r[0] - usual * r[1])[:6]))
        for a, b, i, _, line in odd[::max(len(odd) // 25, 1)]:
            print(f"    {a.folio}.{a.line}: " + " ".join(t.word for t in line[:i + 1]) + " | " + " ".join(t.word for t in line[i + 1:]))


def breaks():
    """could the line hide breaks, as the 。 of the spells? After a break the next word starts freely, so the start that an ending avoids most
    limits the share of its words that can stand before a break. And: is the link equally strong at every place in the line?"""
    from free_spellings import one_sign
    rng = random.Random(SEED)
    for language in LANGUAGES:
        name, lines = f"Currier {language}", [[one_sign(t.word) for t in line] for line in stretches(language)]
        joints = [(a[-1], b[0]) for line in lines for a, b in zip(line, line[1:])]
        found, ends, starts = Counter(joints), Counter(a for a, _ in joints), Counter(b for _, b in joints)
        openers = Counter(line[0][0] for line in lines if line[0][0] not in "pf")  # p and f open paragraphs, not lines
        total = Counter()
        print(f"\n{name}: {len(joints)} joints. Ending: its share of the joints; most avoided starts found/expected; most of its words that can stand before a break")
        for e in VOYNICH_ENDS:
            shares = []
            for title, base in (("next words start as inside the line", starts), ("as at the line start", openers)):
                cells = {s: ends[e] * n / base.total() for s, n in base.items()}
                limits = sorted((most_free(found[e, s], n), s) for s, n in cells.items() if n >= BREAK_FLOOR)
                total[title] += ends[e] / len(joints) * (min(limits[0][0], 1) if limits else 1)
                if limits:
                    shares.append(f"{title}: {limits[0][0]:4.0%}  " + " ".join(f"{s} {found[e, s]}/{cells[s]:.0f}" for _, s in limits[:3]))
            print(f"  -{e} {ends[e] / len(joints):4.0%}   " + "   | ".join(shares))
        print("  all words that can stand before a break, at most (endings not listed left out): "
              + ", ".join(f"{title} {part:.0%}" for title, part in total.items()) + f"; joints in a line {len(joints) / len(lines):.1f}")
        for title, order in (("from the line start", 1), ("from the line end", -1)):
            at = defaultdict(list)
            for line in lines:
                for i, joint in enumerate([(a[-1], b[0]) for a, b in zip(line, line[1:])][::order]):
                    at[i].append(joint)
            size = min(len(at[i]) for i in range(PLACES_SHOWN))
            print(f"  link by place {title}, {size} joints each: "
                  + " ".join(f"{sum(tie([rng.sample(at[i], size)], rng) for _ in range(5)) / 5:.0f}" for i in range(PLACES_SHOWN)), flush=True)


def filler_songs():
    """the dance song 公莫舞 and the three court songs 上邪 晚芝 艾如張 (樂府詩集 54 and 19): old songs whose filler sounds were written in with the words"""
    dance, court = ((SONGS / f"{name}.raw").read_text(encoding="utf8") for name in ("yuefu54", "yuefu19"))
    court = court.split("==宋鼓吹鐃歌三首==")[1].split("==[[宋鼓吹鐃歌]]")[0]
    rows = [line for line in dance.splitlines() if line.startswith("吾不見公莫時吾何嬰")] + [line for line in court.splitlines() if line and line[0] not in ":="]
    return [run for row in rows for run in re.findall("[㐀-鿿]+", re.sub(r"-\{(.*?)\}-", r"\1", row))]


def pieces(lines, size, rng):
    """link of pieces with as many neighbours, every pair once: mean [lowest highest]; pairs that return 5 times; share of the commonest word"""
    joints, out = [pair for line in lines for pair in zip(line, line[1:])], []
    for _ in range(SAMPLES):
        at = rng.randrange(max(len(joints) - size, 1))
        piece = joints[at:at + size]
        out.append((tie([[(a[-1], b[0]) for a, b in sorted(set(piece))]], rng), sum(n >= 5 for n in Counter(piece).values()),
                    Counter(a for a, _ in piece).most_common(1)[0][1] / len(piece)))
    links, returning, top = zip(*out)
    return f"link {sum(links) / SAMPLES:5.0f} [{min(links):4.0f} {max(links):4.0f}]  returning pairs {sum(returning) / SAMPLES:4.1f}  commonest {sum(top) / SAMPLES:4.0%}"


def fillers():
    """songs with written filler sounds: which characters fill, which pairs return, how strong is the link? Verse and Voynich in pieces of the same size"""
    from chinese_varieties import CORE
    from word_edges import voynich
    rng = random.Random(SEED)
    songs = filler_songs()
    signs, pairs = Counter("".join(songs)), Counter(a + b for song in songs for a, b in zip(song, song[1:]))
    print(f"{len(songs)} stanzas, {signs.total()} characters, {len(signs)} different")
    print("commonest: " + " ".join(f"{c} {n / signs.total():.1%}" for c, n in signs.most_common(12)))
    print("pairs at least 5 times (chance): " + ", ".join(f"{p} {n} ({signs[p[0]] * signs[p[1]] / signs.total():.1f})" for p, n in pairs.most_common() if n >= 5))

    size = pairs.total()
    verse = {name.split(", ")[1]: rows for name, rows in chinese() if "verse" in name}
    for dialect, source in CORE.items():
        sound = sound_of(source)
        heard = [[s for s in map(sound, song) if s] for song in songs]
        print(f"{dialect:24} songs: {pieces(heard, size, rng)}   verse: {pieces(verse[dialect.split(', ')[0]], size, rng)}")
    for name, lines in voynich().items():
        print(f"{name:24} {pieces(lines, size, rng)}")


def primer_sentences():
    """the 200 everyday sentences of the Matsu primer: (Chinese, syllables as spoken, one letter for first and last sound, 0 = none; split at , ? ! .)"""
    text = PRIMER.read_text(encoding="utf8").split("第四章 常用句型\n")[1]
    text = re.sub(r"\n *\d+\n|Print to PDF.*\n|\f", "\n", text)
    for number, entry in re.findall(r"\n *(\d+)\. ((?:.*\n)+?) *-{20}", text):
        rows = [row.strip() for row in entry.splitlines() if row.strip()]
        spoken = " ".join(row for row in rows[1:] if not re.search("[㐀-鿿]", row))
        yield rows[0], spoken, spoken_phrases(spoken)


def spoken_phrases(text):
    """phrases between the stops, each a list of syllables"""
    phrases = re.split(r"[,.．?!;:；：，。？！、﹑·~()（）【】《》…–]+", unicodedata.normalize("NFD", text.lower()))
    return [[spelled for word in re.split(r"[\s-]+", phrase) if word and (spelled := one_letter_edges(word))] for phrase in phrases if phrase.strip()]


def one_letter_edges(syllable):
    plain = re.sub(r"[^a-z]", "", syllable)
    parts = re.fullmatch(r"(tsh|ts|ph|th|kh|ng|[ptkhbmnljsw]|)([aeiouy]+)(ng|h|k|)", plain)
    if not parts:
        return print("not a syllable:", syllable) if plain else None
    first, vowels, last = parts.groups()
    return PRIMER_LETTERS.get(first, first or "0") + vowels + PRIMER_LETTERS.get(last, last)


def essay_sentences():
    """the essays on the seasons of the site 攀講馬祖: runs of Latin lines as spoken syllables, with the Chinese lines above them"""
    for post in json.loads(ESSAYS.read_text(encoding="utf8")):
        if post["title"]["rendered"] in ESSAY_TITLES:
            lines = [line.strip() for line in re.sub(r"<[^>]+>", "\n", html.unescape(post["content"]["rendered"])).splitlines() if line.strip()]
            above = ""
            for latin, run in groupby(lines, lambda line: not re.search("[㐀-鿿]", line)):
                text = " ".join(run)
                if latin:
                    yield above, text, spoken_phrases(text)
                above = text


def spoken():
    """Min of Matsu, written with the changed first sounds by two writers: link, returning pairs, and place in the phrase, beside Voynich pieces of the same size"""
    from word_edges import FUZHOU, one_letter_initial, voynich
    rng = random.Random(SEED)
    sound = sound_of(FUZHOU)
    kinds = {"vowel": "aeiouy", "ŋ": "ŋ", "h": "h", "k": "k"}
    for source, sentences in {"primer, everyday sentences": list(primer_sentences()), "essays on the seasons": list(essay_sentences())}.items():
        phrases = [phrase for _, _, parts in sentences for phrase in parts if phrase]
        joints = [pair for phrase in phrases for pair in zip(phrase, phrase[1:])]
        print(f"\n{source}: {len(sentences)} sentences, {len(phrases)} phrases, {sum(map(len, phrases))} syllables, {len({w for p in phrases for w in p})} different, {len(joints)} joints")
        print("returning pairs: " + ", ".join(f"{a} {b} {n}" for (a, b), n in Counter(joints).most_common(20)))
        print(f"{'as spoken':24} {pieces(phrases, len(joints), rng)}")
        plain = [[one_letter_initial(sound(c)) for c in run] for text, _, _ in sentences for part in re.findall("[㐀-鿿]+", text) for run in re.findall(r"[^ ]+", "".join(c if sound(c) else " " for c in part))]
        print(f"{'same, dictionary sounds':24} {pieces(plain, len(joints), rng)}   ({sum(map(len, plain))} characters with a reading)")
        for name, lines in voynich().items():
            print(f"{name:24} {pieces(lines, len(joints), rng)}")
        for place in range(5):
            block = [(p[place][-1], p[place + 1][0]) for p in phrases if len(p) > place + 1]
            print(f"joint {place + 1} of the phrase: {len(block)} joints, link {tie([block], rng):.0f}")
        totals = Counter(b[0] for _, b in joints)
        starts = [c for c, _ in totals.most_common()]
        print("found / chance, by ending and next start\n" + " " * 8 + "".join(f"{c:>6}" for c in starts))
        for kind, letters in kinds.items():
            found = Counter(b[0] for a, b in joints if a[-1] in letters)
            if found:
                print(f"{kind:8}" + "".join(f"{found[c] * len(joints) / totals[c] / found.total():6.2f}" for c in starts))
        print("\n".join(f"{chinese_text}\n    {latin}" for chinese_text, latin, _ in sentences[:12]))


def main():
    if "--spoken" in sys.argv:
        return spoken()
    if "--fillers" in sys.argv:
        return fillers()
    if "--canon" in sys.argv:
        return canon()
    if "--strays" in sys.argv:
        return strays()
    if "--breaks" in sys.argv:
        return breaks()
    if "--groups" in sys.argv:
        return groups()
    if "--spelling" in sys.argv:
        return spelling()
    if "--values" in sys.argv:
        return values()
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
