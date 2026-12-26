"""Is EVA o a vowel with an n in it (Bavarian å̃ = an, ʿain read as ng)? Then n/m should be rare after o compared with a,
and o should favour the stops (nk, nt, mp). Prints what follows o, a and e/y in paragraph words."""
from collections import Counter

from voynich_corpus import tokens

VOWELS = "oaey"
NEXT = {"n, m, in, iin": ("n", "m", "in", "iin", "iiin"), "k t p f (gallows)": tuple("ktpf"), "ch sh": ("ch", "sh"),
        "l": ("l",), "r": ("r",), "d": ("d",), "s": ("s",)}

def kind(rest):
    if not rest:
        return "word end"
    name = next((k for k, starts in NEXT.items() if rest.startswith(starts) and not (k == "s" and rest.startswith("sh"))), None)
    return name or "other"


def main():
    words = [t.word for t in tokens() if t.locus == "P"]
    counts = {(v, place): Counter() for v in VOWELS for place in ("start", "inside")}
    for w in words:
        body = 1 if w.startswith("qo") else 0
        for i, sign in enumerate(w):
            if sign in VOWELS:
                counts[sign, "start" if i <= body else "inside"][kind(w[i + 1:])] += 1
    kinds = [*NEXT, "word end", "other"]
    print(f"{'':12}{'count':>7}  " + "  ".join(f"{k:>17}" for k in kinds))
    for (v, place), c in counts.items():
        total = sum(c.values())
        print(f"{v} {place:10}{total:7}  " + "  ".join(f"{c[k] / total:17.1%}" for k in kinds))


if __name__ == "__main__":
    main()
