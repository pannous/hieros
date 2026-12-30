#!/usr/bin/env python3
"""Collection for the sky words 天 東 宮 度 星 土 木 月 and the possible 先 "first", 千 "thousand" (user 2026-12-22: "just collect words and then we see how we can maybe identify them"); nothing is tested here.
Compounds made only of these parts, words with one part and an unknown rest, neighbours used more than once, and every occurrence with its context.
Writes notes/sky_concordance.md.
usage: PYTHONPATH=. python3 sky_phrases.py"""
import re
from collections import Counter, defaultdict

from entropy_languages import DATA
from homonyms import glyphs
from voynich_corpus import tokens

NOTE = DATA.parent.parent / "notes" / "sky_concordance.md"
WORDS = {"天": "q?o?te?ey|q?otaii?n", "東": "[qoy]*te?eody", "宮": "[qoy]*ke?eody", "度": "q?ote?eo", "土": "q?oto", "木": "dol", "月": "q?okar", "星": "che?edy", "先": "she?ey", "千": "cheey"}
PARTS = {"天": "te?ey|taii?n", "東": "te?eody", "宮": "ke?eody", "度": "te?eo", "土": "to", "木": "dol", "月": "kar", "星": "che?edy"}
SECTIONS = {"H": "herbal", "P": "pharma", "S": "stars recipes", "B": "baths", "T": "text", "C": "cosmological", "A": "sun, moon, stars", "Z": "zodiac"}
CONTEXT, LISTED = 3, 14
SKY = "ZAC"


def compounds():
    one = "|".join(f"(?:{p})" for p in PARTS.values())
    found = Counter()
    for t in tokens():
        if re.fullmatch(f"(?:q?o|y)?(?:(?:{one})o?){{2,}}", t.word) and not any(re.fullmatch(p, t.word) for p in WORDS.values()):
            found[t.word] += 1
    rows = []
    for w, n in found.most_common():
        readings, stack = [], [(re.sub("^(q?o|y)", "", w), "")]
        while stack:
            rest, read = stack.pop()
            if not rest:
                readings.append(read)
            for c, p in PARTS.items():
                for end in range(1, len(rest) + 1):
                    if re.fullmatch(p, rest[:end]):
                        stack += [(rest[end:], read + c)] + ([(rest[end + 1:], read + c)] if rest[end:end + 1] == "o" and len(rest) > end + 1 else [])
        where = Counter(t.folio for t in tokens() if t.word == w)
        rows.append(f"| {w} {glyphs(w)} | {' / '.join(dict.fromkeys(readings))} | {n} | {', '.join(where)} |")
    return ["## Compounds: words made only of these parts", "| Word | Would read | Uses | Pages |", "|---|---|---|---|", *rows, ""]


def partners(lines):
    out = ["## Words with one part and an unknown rest", "★ = on the sky, zodiac or cosmological pages. The rest is what we would have to identify.  ", "| Part | Rest after it | Rest before it |", "|---|---|---|"]
    count, sky = Counter(t.word for l in lines.values() for t in l), {t.word for l in lines.values() for t in l if t.I in SKY}
    whole = lambda w: any(re.fullmatch(p, w) for p in WORDS.values())
    cell = lambda ws: ", ".join(f"{w} {glyphs(w)} {count[w]}{'★' if w in sky else ''}" for w in sorted(ws, key=lambda w: (w not in sky, -count[w]))[:LISTED]) or "–"
    for c, p in PARTS.items():
        after = [w for w in count if re.fullmatch(f"(q?o|y)?({p})[^y].+", w) and not whole(w)]
        before = [w for w in count if re.fullmatch(f".*[^qoy].*({p})", w) and not whole(w) and not re.fullmatch(f"(q?o|y)?({p})", w)]
        out.append(f"| {c} | {cell(after)} | {cell(before)} |")
    return out + [""]


def neighbours(lines):
    out = ["## Neighbours used more than once (exact spelling)", "| Word | Before it | After it |", "|---|---|---|"]
    for c, pattern in WORDS.items():
        key, found = re.compile(pattern).fullmatch, {-1: Counter(), 1: Counter()}
        for l in lines.values():
            for i, t in enumerate(l):
                for side, seen in found.items():
                    if key(t.word) and 0 <= i + side < len(l):
                        seen[l[i + side].word] += 1
        out.append(f"| {c} | " + " | ".join(", ".join(f"{w} {glyphs(w)} {n}" for w, n in found[side].most_common(LISTED) if n > 1) or "–" for side in (-1, 1)) + " |")
    return out + [""]


def concordance():
    lines = defaultdict(list)
    for t in tokens():
        if re.fullmatch("[a-z]+", t.word):
            lines[t.folio, t.line].append(t)
    out = ["# Every occurrence of the sky words", "Written by probes/sky_phrases.py; do not edit here. Three words on each side. 星 chedy only on the sky, zodiac and cosmological pages (over 500 elsewhere).  ", "", *compounds(), *partners(lines), *neighbours(lines)]
    for c, pattern in WORDS.items():
        key = re.compile(pattern).fullmatch
        rows = [(t, l, i) for l in lines.values() for i, t in enumerate(l) if key(t.word)]
        by = Counter(SECTIONS[t.I] for t, *_ in rows)
        out += [f"## {c}: {', '.join(f'{w} {glyphs(w)} {n}' for w, n in Counter(t.word for t, *_ in rows).most_common())}", f"{len(rows)} uses: " + ", ".join(f"{s} {n}" for s, n in by.most_common()) + "  ", "| Place | Before | Word | After |", "|---|---|---|---|"]
        for t, l, i in rows:
            if c != "星" or t.I in SKY:
                part = lambda ws: " ".join(f"{x.word} {glyphs(x.word)}" for x in ws)
                out.append(f"| {t.folio}.{t.line}{' label' if t.locus_type[0] == 'L' else ''} | {part(l[max(0, i - CONTEXT):i])} | **{t.word}** {glyphs(t.word)} | {part(l[i + 1:i + 1 + CONTEXT])} |")
        out.append("")
    NOTE.write_text("\n".join(out))


if __name__ == "__main__":
    concordance()
