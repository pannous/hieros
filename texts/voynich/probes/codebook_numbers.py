#!/usr/bin/env python3
"""Ping-pong (partner's suggestion): one word = one whole value from a codebook. Every distinct Latin word gets a
number (by frequency rank, commonest = 1, or drawn at random from 1-9,999), the running Latin text is written as
those spelled-out numbers, compacted with ligatures to the Voynich's 5 signs per word, and measured: entropy, word
length, distinct share, start-end dependence, a one-per-word sign class like the gallows, and junction information.
Then the writing habit across the space (main session's question): a front mark (qo-, o-, y-, l-, d-, s-, r- or none) is
put before each number word, chosen by the last sign of the word before with the Voynich's own shares; as control the
same marks without looking back. A new line starts afresh."""
import random
import re
from collections import Counter, defaultdict

from entropy_languages import latin
from junction_spacing import LINE_WORDS, as_lines, junction, voynich_lines
from shared_roots import best_class
from spelled_numbers import VOWEL_LETTERS, ligatures, row, signs_as_text, spell_big, spell_semitic

SEED, LARGEST_CODE, VOYNICH_LENGTH = 13, 9999, 5.0
SPELLERS = {"Hebrew skeleton": lambda n: spell_semitic("Hebrew", n).replace(" ", "").translate(VOWEL_LETTERS),
            "German": lambda n: spell_big("German", n),
            "Italian": lambda n: spell_big("Italian", n)}

FRONT = re.compile(r"(qo|[oyldsr])(?=[ktpfcs])")  # a mark counts only before a gallows or bench
MARKED_LENGTH = 4.2  # signs of the number word itself, so that with the mark it comes to about 5
START = "^"


def front(word):
    found = FRONT.match("".join(word))
    return found.group(1) if found else ""


def mark_shares():
    """how often each front mark follows each last sign inside the Voynich lines, and at the line start"""
    after = defaultdict(Counter)
    for line in voynich_lines():
        after[START][front(line[0])] += 1
        for a, b in zip(line, line[1:]):
            after[a[-1]][front(b)] += 1
    return after


def sign_roles(words, after):
    """each last sign of the number words plays the Voynich last sign whose share is still the least filled"""
    room = {sign: sum(c.values()) for sign, c in after.items() if sign != START}
    scale = sum(room.values()) / len(words)
    roles = {}
    for sign, count in Counter(w[-1] for w in words).most_common():
        roles[sign] = max(room, key=room.get)
        room[roles[sign]] -= count * scale
    return roles


def marked(words, after, looks_back, rng):
    roles, overall = sign_roles(words, after), sum(after.values(), Counter())
    out = []
    for i, word in enumerate(words):
        before = START if i % LINE_WORDS == 0 else roles[words[i - 1][-1]]
        shares = after[before] if looks_back else overall
        out.append(list(rng.choices(list(shares), shares.values())[0]) + word)
    return out


def without_front(lines):
    """the Voynich lines with the front marks taken off"""
    return [[w[len(front(w)):] for w in line] for line in lines]


def report_marks(words, code, rng):
    after = mark_shares()
    lines = voynich_lines()
    for title, version in (("Voynich", lines), ("Voynich, front marks off", without_front(lines))):
        row(title, signs_as_text([w for line in version for w in line]))
        print(f"   junction {junction(version, rng):+.3f}")
    for language, spell in SPELLERS.items():
        compact = ligatures([spell(code[w]) for w in words if code[w] <= LARGEST_CODE], MARKED_LENGTH)
        for looks_back in (False, True):
            text = marked(compact, after, looks_back, rng)
            title = f"by rank, {language}, mark {'by last sign' if looks_back else 'at random'}"
            row(title, signs_as_text(text))
            best_class(title, text)
            print(f"   junction {junction([text[i:i + LINE_WORDS] for i in range(0, len(text), LINE_WORDS)], rng):+.3f}")


def codebooks(words, rng):
    ranked = [w for w, _ in Counter(words).most_common()]
    drawn = rng.sample(range(1, LARGEST_CODE + 1), len(ranked))
    return {"by rank": {w: i for i, w in enumerate(ranked, 1)}, "random 1-9999": dict(zip(ranked, drawn))}


def main():
    rng = random.Random(SEED)
    words = [w for w in "".join(latin()).split() if w.isalpha()]
    print(f"Latin running text: {len(words)} words, {len(set(words))} distinct")
    for book, code in codebooks(words, rng).items():
        for language, spell in SPELLERS.items():
            spelled = {w: spell(n) for w, n in code.items() if n <= LARGEST_CODE}
            text = [spelled[w] for w in words if w in spelled]
            for bound in (False, True):
                compact = ligatures(text, VOYNICH_LENGTH, bound)
                title = f"{book}, {language}, {'bound' if bound else 'count'}"
                chars = signs_as_text(compact)
                row(title, chars)
                best_class(title, compact)
                print(f"   junction {junction(as_lines(chars), rng):+.3f}")
    print("\nA front mark chosen by the last sign of the word before:")
    report_marks(words, codebooks(words, rng)["by rank"], rng)


if __name__ == "__main__":
    main()
