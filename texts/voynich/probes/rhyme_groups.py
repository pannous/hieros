"""Do Voynich word endings behave like the 16 Chinese rhyme groups (十六攝)? (user 2026-12-22)
Every character of five Chinese texts gets its Middle Chinese first sound and rhyme group. Every one-syllable Voynich word gets
its first sound by our key and its ending. An ending and a group match when the same first sounds are over- or under-used before them.
Controls: the first sounds of our key dealt out at random; the groups dealt to the endings at random; a Chinese text disguised with noise.
usage: PYTHONPATH=. python3 rhyme_groups.py > rhyme_groups.out"""
import re
import sqlite3
from collections import Counter

import numpy as np

from bath_homophones import TEXTS
from chinese_varieties import DATABASE
from entropy_languages import body
from homonyms import glyphs
from sound_classes import eva_syllable
from voynich_corpus import tokens

GROUPS = "通江宕梗曾臻山深咸止遇蟹效果假流"
STOPPED = {g: g + "ʔ" for g in "通江宕梗曾臻山深咸"}  # the same group with -k -t -p
ONSETS = ["P", "T", "K", "N", "S", "TS", "L", "R", "NG", "0"]
INITIALS = {"P": "p ph b", "T": "t th d", "K": "k kh g h gh", "N": "n nr m", "S": "s sr sj zj", "TS": "c ch z cj chj zsj cr chr zr zsr tr thr dr",
            "L": "l lr", "R": "nj", "NG": "ng", "0": "q j"}
INITIAL_CLASS = {i: c for c, spelled in INITIALS.items() for i in spelled.split()} | {"": "0"}
OUR_KEY = {"edy": "曾梗", "eedy": "宕", "ody": "通曾梗", "dy": "宕", "ain": "山", "aiin": "山", "am": "咸", "ey": "止", "eey": "止"}  # beliefs.md rhymes
UNPLACED = ["ol", "or", "al", "ar"]
LIKENESS = [("al", "ar"), ("al", "am"), ("ar", "am"), ("ar", "aiin"), ("ol", "or"), ("eol", "eor"), ("ol", "al"), ("or", "ar"), ("edy", "ey"), ("eedy", "eey")]
SAME_VOWEL = [("宕", "山"), ("山", "咸"), ("宕", "咸"), ("山", "蟹"), ("山", "效"), ("宕", "果"), ("臻", "曾"), ("臻", "深"), ("山", "山ʔ"), ("臻", "臻ʔ"), ("宕", "宕ʔ")]
BARE_ENDING = re.compile(r"q?(o?(?:dy|i+n|[lrmysdg])|o)")
MIN_WORDS = 150
DEALS = 5000
NOISY_DEALS = 400
NOISES = [0, 0.2, 0.4, 0.6]
NOISY_COPIES = 40
CH_AS_BREATH = {"kh": "TS", "gh": "TS", "h": "TS", "c": "K", "cj": "K", "z": "K"}  # our other reading: ch = h and aspirates, k = k and plain affricates
SEED = 1


def rhyme_group(final):
    """group of a Middle Chinese final in Polyhedron spelling, medial r and j still on it"""
    retroflex, core = final.startswith("r"), final.lstrip("r")
    if core.endswith(("ng", "k")):
        vowel = re.sub("ng$|k$", "", core)
        if "o" in vowel or vowel.lstrip("jy").endswith("i") or vowel == "y":
            group = "曾"
        elif "e" in vowel or retroflex and vowel in ("a", "ua"):
            group = "梗"
        elif "a" in vowel:
            group = "宕"
        else:
            group = "江" if retroflex and vowel == "u" else "通"
        return group if core.endswith("ng") else STOPPED[group]
    if core[-1] in "nt":
        group = "山" if re.search("[ae]", core) else "臻"
        return group if core[-1] == "n" else STOPPED[group]
    if core[-1] in "mp":
        group = "咸" if re.search("[aeo]|^ym", core) else "深"
        return group if core[-1] == "m" else STOPPED[group]
    if core.endswith("d") or core.endswith("ai"):
        return "蟹"
    if core.endswith("i"):
        return "止"
    if core.endswith(("au", "eu")):
        return "效"
    if core.endswith("u") or core == "y":
        return "流"
    if core.endswith("o"):
        return "遇"
    if core.endswith("e"):
        return "蟹" if core in ("e", "ue") else "止"
    return "果" if core in ("a", "ua", "ya") and not retroflex else "假"


def middle_chinese(changed={}):
    out = {}
    for code, reading in sqlite3.connect(DATABASE).execute("select unicode, mc from mcpdict where mc != ''"):
        syllable = re.sub(r"[hx]$", "", reading.split(",")[0].strip())
        initial = max((i for i in INITIAL_CLASS if syllable.startswith(i)), key=len)
        final = syllable[len(initial):]
        if initial == "j" or initial.endswith("j"):
            final = "j" + final
        if re.search("[^z]r$|^nr$", initial):
            final = "r" + final
        out[chr(int(code, 16))] = (changed.get(initial, INITIAL_CLASS[initial]), rhyme_group(final))
    return out


def voynich_pair(word):
    """first sound and ending of a one-syllable word; ol, or, dy, qol are endings without a first sound, not o- + l"""
    if bare := BARE_ENDING.fullmatch(word):
        return "0", bare[1]
    found = eva_syllable(word)
    return found and (found[0], found[1].replace("∅", "") + found[3] or "-")


def pairs_matrix(counts, rows):
    return np.array([[counts[o, r] for o in ONSETS] for r in rows], float)


def leaning(matrix, base=None):
    """how far each row prefers or avoids each first sound, scaled to unit length"""
    matrix = matrix + 0.5
    base = matrix.sum(axis=0) / matrix.sum() if base is None else base
    lean = (matrix / matrix.sum(axis=1, keepdims=True) - base) / np.sqrt(base)
    return lean / np.linalg.norm(lean, axis=1, keepdims=True)


def onset_test(title, cipher, chinese, weights, rng, deals=DEALS):
    """does the best group of each ending match better than with the first sounds dealt at random?"""
    real = weights @ (cipher @ chinese.T).max(axis=1)
    deals = np.array([weights @ (cipher[:, rng.permutation(len(ONSETS))] @ chinese.T).max(axis=1) for _ in range(deals)])
    if title:
        print(f"{title}: mean match {real:.2f}; first sounds dealt at random {deals.mean():.2f}, at least as good {np.mean(deals >= real):.1%}")
    return np.mean(deals >= real)


def main():
    rng = np.random.default_rng(SEED)
    known = middle_chinese()
    print("check:", " ".join(f"{c}{known[c][0]}{known[c][1]}" for c in "江東冬鍾陽唐庚清青蒸登真文魂元寒山先侵覃鹽之支微魚虞模齊祭灰咍蕭豪歌戈麻尤侯幽學木白石直北日月八十葉"))
    by_text = {name: Counter(known[c] for c in body(file) if c in known) for name, file in TEXTS.items()}
    chinese = sum(by_text.values(), Counter())
    total = sum(chinese.values())
    groups = [g for g in (*GROUPS, *STOPPED.values()) if sum(chinese[o, g] for o in ONSETS) > total / 500]
    share = {g: sum(chinese[o, g] for o in ONSETS) / total for g in groups}

    syllables, other, parts = Counter(), 0, {"A": Counter(), "B": Counter()}
    for t in tokens():
        pair = voynich_pair(t.word)
        if not pair:
            other += 1
            continue
        syllables[pair] += 1
        if t.L in parts:
            parts[t.L][pair] += 1
    words = sum(syllables.values())
    size = Counter()
    for (_, ending), n in syllables.items():
        size[ending] += n
    endings = [e for e, n in size.most_common() if n >= MIN_WORDS]
    print(f"\n{words} one-syllable words, {other} longer ones left out; {len(endings)} endings with {MIN_WORDS}+ words cover {sum(size[e] for e in endings) / words:.0%}")

    print("\n## 1 sizes, largest first")
    sizes = sorted((sum(share.get(x, 0) for x in (g, STOPPED.get(g))) for g in GROUPS), reverse=True)
    print("  16 groups  ", " ".join(f"{s:.1%}" for s in sizes))
    print("  16 endings ", " ".join(f"{size[e] / words:.1%}" for e in endings[:16]))
    for name, counts in by_text.items():
        n = sum(counts.values())
        print(f"  {name}: " + " ".join(f"{g}{sum(counts[o, g] for o in ONSETS) / n:.1%}" for g in groups))

    vm, cm = pairs_matrix(syllables, endings), pairs_matrix(chinese, groups)
    v, c = leaning(vm), leaning(cm)
    weights = vm.sum(axis=1) / vm.sum()
    print("\n## 2 do first sounds and endings go together as in Chinese?")
    onset_test("Voynich", v, c, weights, rng)
    for name, counts in parts.items():
        m = pairs_matrix(counts, endings)
        onset_test(f"Voynich {name}", leaning(m), c, m.sum(axis=1) / m.sum(), rng)
    breath = middle_chinese(CH_AS_BREATH)
    other_key = Counter(breath[c] for file in TEXTS.values() for c in body(file) if c in breath)
    onset_test("Voynich, ch = h and aspirates, k also plain affricates", v, leaning(pairs_matrix(other_key, groups)), weights, rng)
    one = pairs_matrix(by_text["傷寒論"], groups)
    rest = leaning(pairs_matrix(chinese - by_text["傷寒論"], groups))
    for noise in NOISES:
        passed, found = [], []
        for _ in range(NOISY_COPIES):
            noisy = leaning((1 - noise) * one + noise * one.sum(axis=1, keepdims=True) * rng.dirichlet(np.ones(len(ONSETS)), len(groups)))
            passed.append(onset_test("", noisy, rest, one.sum(axis=1) / one.sum(), rng, NOISY_DEALS) < 0.05)
            found.append(np.mean((noisy @ rest.T).argmax(axis=1) == np.arange(len(groups))))
        print(f"  control 傷寒論, {noise:.0%} noise: passes the 5 % line in {np.mean(passed):.0%} of copies, {np.mean(found):.0%} of its groups found again")

    print("\n## 3 best groups per ending (-1 … 1), * = our key; A and B = best group in each half")
    match = v @ c.T
    halves = {n: leaning(pairs_matrix(k, endings)) @ c.T for n, k in parts.items()}
    for i, e in enumerate(endings):
        best = np.argsort(-match[i])[:4]
        ours = "".join(OUR_KEY.get(e, ""))
        sound = " ".join(f"{o}{x:+.1f}" for x, o in sorted(zip(v[i], ONSETS), reverse=True)[:2])
        print(f"  {e:5} {glyphs(e) if e != '-' else '-'} {size[e] / words:5.1%}  " + "  ".join(f"{groups[j]}{'*' if groups[j] in ours else ''} {match[i, j]:+.2f}" for j in best)
              + f"   key {ours or '–'} " + " ".join(f"{g}{match[i, groups.index(g)]:+.2f}(rank {1 + int((match[i] > match[i, groups.index(g)]).sum())})" for g in ours)
              + "   " + " ".join(f"{n}:{groups[h[i].argmax()]}" for n, h in halves.items()) + f"   after {sound}")
    placed = [(i, [groups.index(g) for g in OUR_KEY[e]]) for i, e in enumerate(endings) if e in OUR_KEY]
    real = sum(weights[i] * match[i, js].max() for i, js in placed) / sum(weights[i] for i, _ in placed)
    deals = []
    for _ in range(DEALS):
        p = rng.permutation(len(groups))
        deals.append(sum(weights[i] * match[i, p[js]].max() for i, js in placed) / sum(weights[i] for i, _ in placed))
    print(f"  our key {real:+.2f}; groups dealt at random {np.mean(deals):+.2f}, at least as good {np.mean(np.array(deals) >= real):.1%}")

    print("\n## 4 do -l and -r endings lean like open groups or like old -k -t -p?")
    kinds = {"open": [j for j, g in enumerate(groups) if g in "止遇蟹效果假流"], "stop": [j for j, g in enumerate(groups) if "ʔ" in g], "nasal": [j for j, g in enumerate(groups) if g in STOPPED]}
    kind_lean = leaning(np.array([cm[js].sum(axis=0) for js in kinds.values()]))
    for e in [*UNPLACED, "eol", "eor", "y", "ey", "eey", "o", "edy", "eedy", "dy", "ody", "aiin", "ain", "am"]:
        if e in endings:
            print(f"  {e:5}", "  ".join(f"{k} {x:+.2f}" for k, x in zip(kinds, v[endings.index(e)] @ kind_lean.T)))

    print("\n## 5 a or o? share of a before the same last letter, by first sound (e-less endings and eo together)")
    for last in "lr":
        cells = []
        for o in ONSETS:
            a, with_o = syllables[o, "a" + last], syllables[o, "o" + last] + syllables[o, "eo" + last]
            if a + with_o >= 20:
                cells.append(f"{o} {a / (a + with_o):.0%} ({a + with_o})")
        print(f"  -{last}: " + ", ".join(cells))
    print("  likeness of the first sounds (1 = same):", ", ".join(f"{a}–{b} {v[endings.index(a)] @ v[endings.index(b)]:+.2f}" for a, b in LIKENESS))
    apart = [cm_i @ cm_j for i, cm_i in enumerate(c) for cm_j in c[:i]]
    print("  Chinese groups with the same vowel:", ", ".join(f"{a}–{b} {c[groups.index(a)] @ c[groups.index(b)]:+.2f}" for a, b in SAME_VOWEL))
    print(f"  Chinese groups with each other: median {np.median(apart):+.2f}, above 0.8 in {np.mean(np.array(apart) > 0.8):.0%} of pairs")
    alike = [x @ y for i, x in enumerate(v) for y in v[:i]]
    print(f"  Voynich endings with each other: median {np.median(alike):+.2f}, above 0.8 in {np.mean(np.array(alike) > 0.8):.0%} of pairs")


if __name__ == "__main__":
    main()
