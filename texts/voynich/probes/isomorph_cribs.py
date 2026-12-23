"""Dialect-free crib search: does a stretch of Voynich words repeat in the same pattern as a stretch of a known Chinese text?
A window becomes its repetition pattern (each word → index of its first occurrence: daiin chol daiin shy → 0 1 0 2),
so no sound key is involved. One Voynich word is compared with one Chinese character (as in genre_patterns.py).
Voynich windows run along a paragraph; Chinese windows along each text with punctuation removed.
Nulls: Voynich words shuffled within the paragraph, line order shuffled within the paragraph, and the Chinese characters shuffled within each text.
usage: PYTHONPATH=. python3 isomorph_cribs.py   (writes isomorph_cribs.out)"""
import random
import statistics
from collections import defaultdict
from pathlib import Path

import grammar as g
from chinese_varieties import CORE, readings
from freq_candidates import VARIETIES
from read_aloud import eva_to_unicode, shown
from sequence_fit import HAN, DEFAULT_GENRE, GENRES, genre_text

LENGTHS = range(8, 17)
MIN_REPEATS = 3  # window length minus distinct words
SHUFFLES = 10
SHOWN_MATCHES = 12
SOUND_TABLES = {"Hakka": readings(CORE["Hakka (Meixian, 1900s)"]), "Min": readings(VARIETIES["N"]), "Dunhuang": readings(VARIETIES["D"])}
OUT = Path(__file__).with_suffix(".out")
random.seed(5)


def pattern(window):
    first = {}
    return tuple(first.setdefault(w, len(first)) for w in window)


def windows(streams):
    """(length, pattern) → [(stream index, start)] for every window with enough repeats"""
    found = defaultdict(list)
    for s, stream in enumerate(streams):
        for length in LENGTHS:
            for i in range(len(stream) - length + 1):
                window = stream[i:i + length]
                if length - len(set(window)) >= MIN_REPEATS:
                    found[length, pattern(window)].append((s, i))
    return found


def matched_starts(voynich_streams, index):
    """Voynich (stream, start, length) whose pattern occurs in the Chinese index; the longest per start"""
    found = {}
    for (length, p), places in windows(voynich_streams).items():
        if (length, p) in index:
            for s, i in places:
                found[s, i] = max(found.get((s, i), 0), length)
    return found


def by_length(found):
    return [sum(length >= n for length in found.values()) for n in LENGTHS]


def paragraphs():
    """[[line, …] per paragraph], each line a list of words"""
    units, _ = g.voynich()
    paras, lines = [], defaultdict(list)
    for u in units:
        if u["para_start"] and lines:
            paras.append(list(lines.values()))
            lines = defaultdict(list)
        lines[u["line"]].append(u["word"])
    return [*paras, list(lines.values())]


def flat(paras):
    return [[w for line in para for w in line] for para in paras]


def word_shuffled(paras):
    return [random.sample(stream, len(stream)) for stream in flat(paras)]


def line_shuffled(paras):
    return flat([random.sample(para, len(para)) for para in paras])


def chinese(genre):
    """one stream per genre: windows crossing the few text boundaries are negligible"""
    return ["".join(HAN.findall(genre_text(genre)))]


def aligned(streams, found, index, texts):
    """(Voynich word, character) at the repeated positions of every match, each against the first Chinese place with its pattern"""
    pairs = []
    for (s, i), length in found.items():
        window = streams[s][i:i + length]
        t, j = index[length, pattern(window)][0]
        pairs += [(w, c) for w, c in zip(window, texts[t][j:j + length]) if window.count(w) > 1]
    return pairs


def consistency(pairs):
    """share of alignments that repeat the word's most frequent character: a real crib keeps one word on one character"""
    counts = defaultdict(lambda: defaultdict(int))
    for w, c in pairs:
        counts[w][c] += 1
    return sum(max(cs.values()) for cs in counts.values()) / max(len(pairs), 1)


def z(real, controls):
    spread = statistics.pstdev(controls) or 1
    return (real - statistics.mean(controls)) / spread


def glyphs(word, table):
    return "".join(table.get(c, c) for c in word)


def described(voynich_window, chinese_window, table):
    rows = []
    for word, character in zip(voynich_window, chinese_window):
        sounds = " / ".join(t.get(character, "–") for t in SOUND_TABLES.values())
        rows.append(f"{word} {glyphs(word, table)} {shown(word)} = {character} ({sounds})")
    return rows


def equations(pairs):
    """a Voynich word aligned with one character in two different matches: a sound equation"""
    seen = defaultdict(set)
    for word, character in pairs:
        seen[word].add(character)
    return seen


def main():
    paras = paragraphs()
    voynich = flat(paras)
    table = eva_to_unicode()
    out = [__doc__.split("\n")[0], "", f"windows of {LENGTHS.start}–{LENGTHS.stop - 1} words with ≥{MIN_REPEATS} repeats; "
           f"counts are Voynich window starts whose pattern occurs, at ≥ each length", ""]
    header = "genre | test | " + " | ".join(f"≥{n}" for n in LENGTHS)
    out += [header, "|".join(["---"] * (len(LENGTHS) + 2))]
    pairs, shown_matches = [], []
    agreement = ["", "## does a word keep its character? share of aligned repeats on the word's commonest character",
                 "genre | real | lines shuffled | z", "---|---|---|---"]
    for genre in [DEFAULT_GENRE, *GENRES]:
        if genre == "all":
            continue
        texts = chinese(genre)
        index = windows(texts)
        real = matched_starts(voynich, index)
        nulls = {"words shuffled": [by_length(matched_starts(word_shuffled(paras), index)) for _ in range(SHUFFLES)],
                 "lines shuffled": [by_length(matched_starts(line_shuffled(paras), index)) for _ in range(SHUFFLES)],
                 "Chinese shuffled": [by_length(matched_starts(voynich, windows([random.sample(t, len(t)) for t in texts])))
                                      for _ in range(SHUFFLES)]}
        out.append(f"{genre} | real | " + " | ".join(map(str, by_length(real))))
        real_consistency = consistency(aligned(voynich, real, index, texts))
        null_consistency = [consistency(aligned(stream, matched_starts(stream, index), index, texts))
                            for stream in (line_shuffled(paras) for _ in range(SHUFFLES))]
        agreement.append(f"{genre} | {real_consistency:.3f} | {statistics.mean(null_consistency):.3f} | {z(real_consistency, null_consistency):+.1f}")
        for name, runs in nulls.items():
            cells = [f"{statistics.mean(c):.0f} (z {z(r, c):+.1f})" for r, c in zip(by_length(real), zip(*runs))]
            out.append(f"{genre} | {name} | " + " | ".join(cells))
        for (s, i), length in sorted(real.items(), key=lambda item: -item[1])[:SHOWN_MATCHES]:
            window = voynich[s][i:i + length]
            t, j = index[length, pattern(window)][0]
            shown_matches.append((genre, length, window, texts[t][j:j + length]))
            pairs += [(w, c) for w, c in zip(window, texts[t][j:j + length]) if window.count(w) > 1]
    out += agreement
    out += ["", "## longest matches (repeated words only feed the equations)"]
    for genre, length, window, characters in shown_matches:
        out += ["", f"### {genre}, {length} words: {' '.join(window)} = {characters}", *described(window, characters, table)]
    out += ["", "## Voynich words aligned with characters (repeated positions only)"]
    for word, characters in sorted(equations(pairs).items(), key=lambda item: -len(item[1])):
        out.append(f"{word} {glyphs(word, table)} {shown(word)}: {' '.join(sorted(characters))}")
    OUT.write_text("\n".join(out) + "\n")
    print("\n".join(out[:20]))


if __name__ == "__main__":
    main()
