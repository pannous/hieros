#!/usr/bin/env python3
"""Checks the user's ring notes on the text (notes/theories/seventeen_europe.md):
which sign follows which, r against s, b against y at the word end, words qo/qol, and the share
of words that can be written once the signs missing from the ring are given a home in it."""
from collections import Counter

from ring_mapping import GLYPH, RING
from voynich_corpus import tokens

HOMES = {"a": 1, "s": 12, "i": 14, "n": 14, "e": 16, "h": 16, "q": 17}  # user's notes: missing sign -> ring slot
FOLLOWED = ["q", "o", "l", "c", "s", "r"]
TOP = 5


def share(part, whole):
    return f"{part} of {whole} ({100 * part / max(whole, 1):.0f} %)"


words = [GLYPH.findall(t.word) for t in tokens()]
followers = {sign: Counter() for sign in FOLLOWED}
for word in words:
    for sign, after in zip(word, word[1:] + ["END"]):
        if sign in followers:
            followers[sign][after] += 1
for sign, counts in followers.items():
    total = counts.total()
    print(f"after {sign} ({total}):", ", ".join(f"{a} {100 * n / total:.0f} %" for a, n in counts.most_common(TOP)))

spelled = Counter("".join(w) for w in words)
print("words:", {w: spelled[w] for w in ["qo", "qol", "ol", "chol", "or", "os", "ar", "as", "dar", "das"]})
for sign in "rs":
    before = Counter(a for w in words for a, b in zip(["START"] + w, w) if b == sign)
    print(f"before {sign}:", ", ".join(f"{a} {100 * n / before.total():.0f} %" for a, n in before.most_common(TOP)))
for body in ["e", "ee", "eee"]:
    ends = Counter(w[-1] for w in words if len(w) > len(body) and "".join(w[:-1]).endswith(body)
                   and not "".join(w[:-1]).endswith(body + "e"))
    print(f"last sign after exactly {body}:", ends.most_common(TOP))
print("all b:", sum(w.count("b") for w in words), " b at word end:", sum(w[-1] == "b" for w in words if w))
print("words starting with q:", share(sum(w[0] == "q" for w in words if w), len(words)))

ring_signs = set("fp") | set(RING)
print("words in ring signs only:", share(sum(set(w) <= ring_signs for w in words), len(words)))
print("with the homes added:", share(sum(set(w) <= ring_signs | set(HOMES) for w in words), len(words)))
