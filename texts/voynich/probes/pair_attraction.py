"""Do neighbouring words follow their frequencies (observed/expected ≈ 1)?
Random frequent pairs in the Voynich (prefixes stripped) against the five Chinese texts, plus known compounds."""
import random
from collections import Counter
from voynich_corpus import tokens
from bath_homophones import TEXTS
from entropy_languages import body
from homonyms import dialects, heard

MIN_EXPECTED, SAMPLE, SEED = 5, 300, 1
COMPOUNDS = ["青龍", "白虎", "朱雀", "玄武", "北風", "東風", "南風", "西風"]
PREFIXES = ("qo", "o", "y")
BY_SOUND = ["西遊記", "紅樓夢", "黃帝內經"]
LISTENERS = ["Dunhuang", "Cantonese"]


def strip(word):
    return next((word[len(p):] for p in PREFIXES if word.startswith(p) and len(word) > len(p)), word)


def ratios(units, pairs, min_count):
    count, total = Counter(units), len(units)
    frequent = [u for u, n in count.items() if n >= min_count]
    rng, out = random.Random(SEED), []
    for _ in range(100 * SAMPLE):
        a, b = rng.sample(frequent, 2)
        expected = count[a] * count[b] / total
        if expected >= MIN_EXPECTED:
            out.append(pairs[a, b] / expected)
        if len(out) >= SAMPLE:
            break
    return sorted(out), count, total


def summary(label, r):
    n = len(r)
    print(f"{label:6} pairs {n:3}  median {r[n // 2]:.2f}  within ±10 % {sum(.9 <= x <= 1.1 for x in r) / n:4.0%}"
          f"  below half {sum(x < .5 for x in r) / n:4.0%}  above double {sum(x > 2 for x in r) / n:4.0%}")


def voynich():
    toks = list(tokens())
    for label, form in [("Voynich raw EVA", lambda w: w), ("Voynich prefixes stripped", strip)]:
        words = [form(t.word) for t in toks]
        pairs = Counter((words[i], words[i + 1]) for i in range(len(toks) - 1)
                        if (toks[i].folio, toks[i].line) == (toks[i + 1].folio, toks[i + 1].line))
        r, _, _ = ratios(words, pairs, 50)
        summary(label, r)


def chinese():
    for name, file in TEXTS.items():
        text = [c for c in body(file) if "\u4e00" <= c <= "\u9fff"]
        r, count, total = ratios(text, Counter(zip(text, text[1:])), len(text) // 2000)
        summary(name, r)
        pairs = Counter(zip(text, text[1:]))
        print("        " + "  ".join(f"{a}{b} {pairs[a, b]} vs {count[a] * count[b] / total:.2f}"
                                    for a, b in COMPOUNDS if count[a] and count[b]))


def written_by_sound():
    """The same texts with every character replaced by its sound as a European ear hears it: homophones merge."""
    sounds = dialects()
    for name in BY_SOUND:
        text = [c for c in body(TEXTS[name]) if "\u4e00" <= c <= "\u9fff"]
        for listener in LISTENERS:
            heard_text = [heard(sounds[listener][c]) for c in text if sounds[listener].get(c)]
            r, _, _ = ratios(heard_text, Counter(zip(heard_text, heard_text[1:])), len(heard_text) // 2000)
            summary(f"{name} by ear, {listener}", r)


if __name__ == "__main__":
    voynich()
    chinese()
    written_by_sound()
