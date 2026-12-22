"""Is m only the line-end shape of another letter? And are free ar / al / aiin tails cut off from r, s, l?"""
from collections import Counter, defaultdict
from voynich_corpus import tokens

lines = defaultdict(list)
for t in tokens():
    if t.locus == "P":
        lines[t.folio, t.line].append(t.word)
lines = list(lines.values())
last = Counter(l[-1] for l in lines)
count = Counter(w for l in lines for w in l)
pairs = Counter(p for l in lines for p in zip(l, l[1:]))
before = Counter(a for a, _ in pairs.elements())
total = sum(count.values())
print(f"words last in line: {100 * len(lines) / total:.1f} %")

print("\nstem in -a: words in -am with the same stem; share last in line of ar, al, aiin/ain, and each one added to am")
stems = [w[:-1] for w in count if w.endswith("am") and count[w] >= 4]
for stem in sorted(stems, key=lambda s: -count[s + "m"]) + ["ALL"]:
    use = stems if stem == "ALL" else [stem]
    m = [sum(c[s + "m"] for s in use) for c in (last, count)]
    cells = []
    for tail in ["r", "l", "in", "iin", "ir"]:
        x = [sum(c[s + tail] for s in use) for c in (last, count)]
        if x[1] >= 10:
            cells.append(f"a{tail} {100 * x[0] / x[1]:.0f}% → with m {100 * (x[0] + m[0]) / (x[1] + m[1]):.0f}%")
    print(f"{stem + 'm' if stem != 'ALL' else 'ALL':8}{m[1]:4} last {100 * m[0] / m[1]:3.0f}% | " + " | ".join(cells))

print("\nword before a free tail: apart, joined, expected apart")
for tail in ["aiin", "ain", "ar", "al"]:
    for word in ["s", "r", "or", "ol", "l", "ar", "d", "o", "y", "chor", "dar"]:
        print(f"{word} {tail}: {pairs[word, tail]} / {count[word + tail]} / {before[word] * count[tail] / total:.1f}", end="   ")
    print()

print("\nnext word begins with q, by last letters")
kinds = defaultdict(Counter)
for a, b in pairs.elements():
    kind = next((e for e in ("eedy", "edy", "ody", "dy", "ey", "hy", "ky", "ty", "y", "aiin", "ain", "ar", "al", "or", "ol", "s", "o") if a.endswith(e)), "other")
    kinds[kind][b[0]] += 1
for k, c in sorted(kinds.items(), key=lambda x: -x[1]["q"] / x[1].total()):
    print(k, c.total(), f"q {100 * c['q'] / c.total():.0f}%  o {100 * c['o'] / c.total():.0f}%  a {100 * c['a'] / c.total():.0f}%  c/s {100 * (c['c'] + c['s']) / c.total():.0f}%  d {100 * c['d'] / c.total():.0f}%")
print("\nfirst letter of all words", {k: round(100 * v / total) for k, v in Counter(w[0] for w in count.elements()).most_common(9)})
