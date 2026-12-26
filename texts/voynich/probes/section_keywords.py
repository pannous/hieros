#!/usr/bin/env python3
"""Words typical of each section, compared only with other sections of the same Currier language, so that A/B does not pass for subject.
Score = log-odds of the word against the rest of its language, shrunk by the overall frequency, in standard deviations (Monroe's 'fighting words');
a word must stand on several pages. Then qol: pages, hands, neighbours, place in the line.
First, simpler lists per section in page order (user 2026-12-23): plain counts, and tf-idf with pages as documents.
--contrast: each topic against each other topic separately (user 2026-12-23: some topics are alike, so a word is
scored by its largest gap, against the topic it differs from most); the smallest gap (against the most similar topic) beside it.
Topics are compared only within one Currier language (user 2026-12-23), so a gap is never just A against B.
usage: PYTHONPATH=. python3 section_keywords.py [--contrast]"""
import math
import re
import sys
from collections import Counter, defaultdict

from dictionary import ranked_senses, senses
from homonyms import LONG_SHOT
from homonyms import NOTE, glyphs
from read_aloud import certain_syllables, shown
from voynich_corpus import stem, stem_tokens

SECTIONS = {"H": "herbal", "P": "pharma", "S": "stars", "B": "bath", "T": "text", "C": "cosmological", "A": "sky", "Z": "zodiac"}
MIN_COUNT, MIN_PAGES, MIN_TOKENS, TOP, PRIOR = 5, 3, 500, 18, 500
PREFIXED_FORMS = ("o", "qo", "y")  # a stem or bare syllable is also looked up with these prefixes
PLAIN_TOP = 12  # words per section in the page-order lists
SECTION_PAGE = NOTE.parent.parent / "sections.md"  # our own words per section, with dictionary candidates (paper's clusters: topic-clusters.md)
TOPICS = {"herbal": "H", "pharma": "P", "recipes": "S", "bath": "B", "astronomical": "CAZ", "text": "T"}  # cosmological, sky, zodiac together
CONTRAST_TOP = 20
LANGUAGES = ("A", "B")  # zodiac and sky pages have no Currier language and drop out
PROFILE = ["qol", "ol", "sol", "lol", "chol", *map(stem, ("qokain", "qokaiin", "qokeedy", "qokedy")), "shedy", "chedy", "lchedy"]


def log_odds(own, rest):
    total, n, m = own + rest, own.total(), rest.total()
    scores = {}
    for w in own:
        prior = PRIOR * total[w] / (n + m)
        a, b = own[w] + prior, rest[w] + prior
        scores[w] = (math.log(a / (n + PRIOR - a)) - math.log(b / (m + PRIOR - b))) / math.sqrt(1 / a + 1 / b)
    return scores


def labelled(w, n):
    return f"{w} {glyphs(w)} {shown(w)} {n}"


def split_cells(w):
    """EVA and glyphs cut at the syllable breaks we trust"""
    parts = [eva for eva, _ in certain_syllables(w)]
    return "·".join(parts), "·".join(glyphs(p) for p in parts)


def all_forms(w, table):
    """dictionary entries of the stem and of its prefixed forms, each once"""
    return list(dict.fromkeys(entry for form in (w, *(p + w for p in PREFIXED_FORMS)) for entry in table.get(form, [])))


def syllable_candidates(w, ranked):
    """for a word without candidates: the best-lead and possible candidates of its syllables (long shots left out)"""
    parts = certain_syllables(w)
    def known(eva):  # the dictionary lists syllables with or without their prefix (teey as oteey)
        return next((ranked[f] for f in (eva, *(p + eva for p in PREFIXED_FORMS)) if f in ranked), [])
    found = [f"{eva}: {', '.join(g for rank, g in known(eva) if rank < LONG_SHOT)}" for eva, _ in parts if len(parts) > 1]
    found = [f for f in found if not f.endswith(": ")]
    return f"by syllable — {'; '.join(found)}" if found else "—"


def topic_gaps(words):
    """per language and topic (at least MIN_TOKENS words), in page order: (word counts, words with their largest log-odds gap
    against any single other topic of the same language and the smallest, pages)"""
    return {f"{topic} {language}": gaps for language in LANGUAGES
            for topic, gaps in gaps_within([t for t in words if t.L == language]).items()}


def gaps_within(words):
    counts, pages = defaultdict(Counter), defaultdict(set)
    topic_of = {section: topic for topic, sections in TOPICS.items() for section in sections}
    for t in words:
        if t.I in topic_of:
            counts[topic_of[t.I]][t.word] += 1  # dicts keep first-seen order = page order
            pages[topic_of[t.I], t.word].add(t.folio)
    counts = {topic: own for topic, own in counts.items() if own.total() >= MIN_TOKENS}
    out = {}
    for topic, own in counts.items():
        gaps = {other: log_odds(own, counts[other]) for other in counts if other != topic}
        rows = []
        for w in own:
            if own[w] >= MIN_COUNT and len(pages[topic, w]) >= MIN_PAGES:
                by_topic = {other: g[w] for other, g in gaps.items()}
                most, least = max(by_topic, key=by_topic.get), min(by_topic, key=by_topic.get)
                rows.append((by_topic[most], w, most, by_topic[least], least))
        pages_in_topic = len({f for (tp, _), fs in pages.items() if tp == topic for f in fs})
        out[topic] = (own, sorted(rows, reverse=True), pages_in_topic)
    return out


def page_order_lists(words):
    """each topic where it first appears: its words by largest gap against any one other topic, smallest gap beside it (user 2026-12-23)"""
    meaning, ranked = senses(with_source=False), ranked_senses(with_source=False)
    page = ["# Voynich sections: words typical of each topic",
            "Written by probes/section_keywords.py; topics compared only within one Currier language (A, then B), so a gap is never just dialect; "
            f"topics in page order, each with at least {MIN_TOKENS} words (astronomical = cosmological; zodiac and sky have no language). Words ranked by their largest gap against any single "
            "other topic of the same language (log-odds of relative frequencies, in z; some topics are alike); the smallest gap, against the most similar topic, beside it: "
            f"high in both = unique to the topic. At least {MIN_COUNT} times on {MIN_PAGES} pages. "
            "Candidates from probes/homonyms.py (all uncertain, best lead first; ✗ = the ending disagrees). "
            "The forms with qo-, o-, y- and without are counted as one word, shown by its stem (statistics.md → The prefix follows the ending before it). EVA and glyphs are cut (·) between full syllables; a bare consonant stays joined. A word without candidates shows its syllables' stronger candidates. "
            "The paper's topic clusters: topic-clusters.md.", ""]
    for topic, (own, rows, pages) in topic_gaps(words).items():
        print(f"{topic} ({own.total()} words, {pages} pages)")
        print("   count:  " + "  ".join(labelled(w, n) for w, n in own.most_common(PLAIN_TOP)))
        print("   largest gap: " + "  ".join(labelled(w, own[w]) for _, w, *_ in rows[:PLAIN_TOP]))
        page += [f"## {topic} ({pages} pages, {own.total()} words)", "",
                 "| EVA | glyphs | reading | count | largest gap | smallest gap | candidates |", "|---|---|---|---|---|---|---|"]
        page += [f"| {' | '.join(split_cells(w))} | {shown(w)} | {own[w]} | {most_z:.1f} vs {most} | {least_z:.1f} vs {least} | "
                 f"{', '.join(all_forms(w, meaning)) or syllable_candidates(w, ranked)} |" for most_z, w, most, least_z, least in rows[:CONTRAST_TOP]]
        page += ["", "most frequent overall: " + " · ".join(f"{w} {glyphs(w)} {own[w]}" for w, _ in own.most_common(PLAIN_TOP)), ""]
    SECTION_PAGE.write_text("\n".join(page) + "\n")
    print()


def contrast(words):
    """all topics' tables, as in sections.md but without candidates"""
    for topic, (own, rows, _) in topic_gaps(words).items():
        print(f"\n{topic} ({own.total()} words): largest gap against any one topic (z), and the smallest")
        print("| EVA | glyphs | reading | count | largest gap | against | smallest gap | against |\n|---|---|---|---|---|---|---|---|")
        for most_z, w, most, least_z, least in rows[:CONTRAST_TOP]:
            print(f"| {w} | {glyphs(w)} | {shown(w)} | {own[w]} | {most_z:.1f} | {most} | {least_z:.1f} | {least} |")


def main():
    words = [t for t in stem_tokens() if re.fullmatch("[a-z]+", t.word)]
    if "--contrast" in sys.argv[1:]:
        return contrast(words)
    page_order_lists(words)
    groups, pages = defaultdict(Counter), defaultdict(set)
    for t in words:
        groups[t.L, t.I][t.word] += 1
        pages[t.L, t.I, t.word].add(t.folio)
    for (language, section), own in sorted(groups.items()):
        if own.total() < MIN_TOKENS:
            continue
        rest = sum((c for (l, s), c in groups.items() if l == language and s != section), Counter())
        scores = log_odds(own, rest)
        good = [w for w in sorted(scores, key=lambda w: -scores[w]) if own[w] >= MIN_COUNT and len(pages[language, section, w]) >= MIN_PAGES]
        rate = lambda w: own[w] / own.total() / ((rest[w] + .5) / rest.total())
        print(f"{SECTIONS[section]} {language} ({own.total()} words) against the rest of {language}:")
        print("   " + "  ".join(f"{w} {own[w]}/{rest[w]} ×{rate(w):.1f}" for w in good[:TOP]))
    print("\nper 1000 words by section, language and hand")
    cells = defaultdict(Counter)
    for t in words:
        cells[t.I, t.L, t.H][t.word] += 1
    print("   " + " " * 20 + "".join(f"{w:>9}" for w in PROFILE))
    for (i, l, h), c in sorted(cells.items(), key=lambda x: -x[1].total()):
        if c.total() >= MIN_TOKENS:
            print(f"   {SECTIONS[i]:13}{l} {h:5}" + "".join(f"{1000 * c[w] / c.total():9.1f}" for w in PROFILE))
    lines = defaultdict(list)
    for t in words:
        lines[t.folio, t.line, t.locus].append(t)
    for target in ("qol", "ol"):
        before, after, place, count = Counter(), Counter(), Counter(), Counter()
        for (*_, ), line in lines.items():
            if line[0].I != "B":
                continue
            for k, t in enumerate(line):
                if t.word == target:
                    place["first" if k == 0 else "last" if k == len(line) - 1 else "middle"] += 1
                    count[t.folio] += 1
                    before[line[k - 1].word if k else "<line>"] += 1
                    after[line[k + 1].word if k + 1 < len(line) else "<end>"] += 1
        starts = lambda c: "  ".join(f"{p} {sum(n for w, n in c.items() if re.match(p, w)) / c.total():.0%}" for p in ("ch|sh", "qok", "ok|ot", "k|t", "l", "d", "a"))
        print(f"\n{target} in the baths: {dict(place)}\n   pages {dict(count.most_common())}\n   before {before.most_common(12)}\n   after {after.most_common(12)}\n   next word starts with: {starts(after)}")
    start = Counter(w for t in words if t.I == "B" for w in [t.word])
    print("   all bath words start with:", "  ".join(f"{p} {sum(n for w, n in start.items() if re.match(p, w)) / start.total():.0%}" for p in ("ch|sh", "qok", "ok|ot", "k|t", "l", "d", "a")))


if __name__ == "__main__":
    main()
