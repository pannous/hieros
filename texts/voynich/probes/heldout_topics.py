#!/usr/bin/env python3
"""Held-out topic prediction (user 2026-12-23: "held-out prediction", after the calibration showed the frequency test is blind).
Odd folios train, even folios test; Currier A and B scored apart (topic and language are confounded).
1. Chinese side only: topic characters fixed from the old texts (本草 over the other classics = herbal; 傷寒論 over the others =
   pharma and recipes), plus the hand list of notes/topic_readings.md (semi-blind: written looking at all pages; the Voynich
   words it was written for are left out, so only transfer to other words counts).
2. A Voynich word is predicted for a topic when the top candidates of one of its syllables (similarity matrix, six old
   varieties, frequency rank, no section shares) include a topic character. The prediction is frozen in the output first.
3. Even pages: share of the predicted words' tokens in their topic against the base share. Controls: random words of matched
   frequency; predictions with each variety's readings shuffled over its characters. Plus: among the words most typical of a
   topic on the odd pages, do the Chinese-predicted ones hold up better on the even pages?
4. Calibration: 本草, 傷寒論, 黃帝內經 as three topics, cut into pages, read in Hakka and written with our key (and with noise):
   does the same pipeline find the topic there?
usage: PYTHONPATH=. python3 heldout_topics.py   (writes heldout_topics.out)"""
import math
import random
import re
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

from bath_homophones import TEXTS
from entropy_languages import HAN, body
from freq_candidates import TESTED_NAMES, setup
from homonyms import glyphs
from read_aloud import O_SOUND, certain_syllables, is_foreign
from section_keywords import MIN_TOKENS, log_odds
from sound_similarity import MIN_SIMILARITY, ours, prefix_confidence, similarity
from voynich_corpus import stem, stem_tokens

OLD_VARIETIES = "NnWTCKDUSJZL"  # Old Mandarin left out: it lost the stop endings
TOPICS = {"herbal": "H", "pharma": "P", "recipes": "S", "bath": "B", "astronomical": "CAZ"}
LANGUAGES = ("A", "B")
TOPIC_TEXTS = {"herbal": "本草", "pharma": "傷寒論", "recipes": "傷寒論"}  # topic → the classic whose own characters define it
CLASSICS = ["本草", "傷寒論", "黃帝內經"]
TOPIC_CHARACTERS = 60  # most over-represented characters per classic
MIN_CHARACTER_COUNT = 20
CHARACTER_POOL = 3000  # most frequent old-text characters considered as candidates
CANDIDATES = 3  # per syllable and variety
MIN_WORD_COUNT = 5  # Voynich word types predicted: at least this frequent in the whole text
HAND_LIST = Path(__file__).resolve().parent.parent / "notes" / "topic_readings.md"
HAND_TOPICS = {"Bath": "bath", "Herbal": "herbal", "Pharma": "pharma", "Recipes": "recipes"}
RANDOM_DRAWS, SHUFFLE_DRAWS, SEED = 200, 30, 3
FREQUENCY_BAND = (2 / 3, 3 / 2)  # matched-frequency control: a random word within this factor of the predicted word's count
TRAIN_TOP = 30  # words most typical of a topic on the odd pages
CALIBRATION_PAGE = 300  # characters per pseudo-page
CALIBRATION_VARIETY = "K"
CALIBRATION_NOISE = (0, .3, .6)
SHOWN = 12
UNNUMBERED_FOLIOS = {"fRos": 86}  # the Rosettes foldout spans f85–f86
OUT = Path(__file__).with_suffix(".out")


def is_odd(folio):
    number = UNNUMBERED_FOLIOS.get(folio) or int(re.search(r"\d+", folio).group())
    return number % 2 == 1


def core_syllables(word):
    split = [s for _, s in certain_syllables(word)]
    return [s.strip("·") for s in split if s != O_SOUND and not s.startswith("(") and ours(s.strip("·"))], prefix_confidence(split)


class Matcher:
    """top candidate characters per syllable and variety, as matrices so shuffled readings are cheap"""

    def __init__(self, syllables, sounds, old_counts):
        self.syllables = sorted(syllables)
        self.row = {s: k for k, s in enumerate(self.syllables)}
        ranked = [c for c, _ in old_counts.most_common(CHARACTER_POOL)]
        self.tables = {}
        for v in OLD_VARIETIES:
            chars = [c for c in ranked if v in sounds.get(c, {})]
            readings = sorted({sounds[c][v] for c in chars})
            column = {r: k for k, r in enumerate(readings)}
            fit = np.array([[similarity(s, v, *r) for r in readings] for s in self.syllables])
            fit[fit < MIN_SIMILARITY] = 0
            weight = np.log10(CHARACTER_POOL / (1 + np.arange(len(chars))))
            self.tables[v] = (chars, np.array([column[sounds[c][v]] for c in chars]), fit, weight)

    def top(self, shuffle_rng=None):
        """syllable → set of top characters over all varieties"""
        found = defaultdict(set)
        for v, (chars, reading_of, fit, weight) in self.tables.items():
            if shuffle_rng:
                reading_of = shuffle_rng.permutation(reading_of)
            scores = fit[:, reading_of] * weight
            best = np.argpartition(-scores, CANDIDATES, axis=1)[:, :CANDIDATES]
            for k, row in enumerate(best):
                found[self.syllables[k]].update(chars[j] for j in row if scores[k, j] > 0)
        return found

    def best_syllables(self, variety):
        """character → the syllable our key would most likely write for its reading in `variety`"""
        chars, reading_of, fit, _ = self.tables[variety]
        return {c: self.syllables[int(np.argmax(fit[:, j]))] for c, j in zip(chars, reading_of) if fit[:, j].max() > 0}


def classic_counts(texts):
    return {name: Counter("".join(HAN.findall(body(TEXTS[name])))) for name in texts}


def topic_characters(counts):
    """classic → its most over-represented characters against the other classics"""
    out = {}
    for name, own in counts.items():
        rest = sum((c for n, c in counts.items() if n != name), Counter())
        scores = log_odds(own, rest)
        out[name] = {c for c, _ in sorted(scores.items(), key=lambda x: -x[1]) if own[c] >= MIN_CHARACTER_COUNT}
        out[name] = set(sorted(out[name], key=lambda c: -scores[c])[:TOPIC_CHARACTERS])
    return out


def hand_list():
    """topic → (characters, the Voynich words they were written for)"""
    chars, words, topic = defaultdict(set), set(), None
    for line in HAND_LIST.read_text().splitlines():
        if line.startswith("## "):
            topic = next((t for key, t in HAND_TOPICS.items() if line[3:].startswith(key)), None)
        elif topic and line.startswith("| ") and not line.startswith("| EVA") and not line.startswith("|---"):
            cells = [c.strip() for c in line.strip("| ").split("|")]
            words.update(stem(w.strip()) for w in cells[0].split(","))
            if len(cells) > 3:
                chars[topic].update("".join(HAN.findall(cells[3])))
    return chars, words


def predictions(word_syllables, top, topic_chars, excluded=frozenset()):
    """topic → predicted Voynich words"""
    out = {}
    for topic, chars in topic_chars.items():
        out[topic] = {w for w, sylls in word_syllables.items() if w not in excluded and any(top.get(s, set()) & chars for s in sylls)}
    return out


def enrichment(words, counts_by_topic, letters, total_by_topic):
    """(share of the words' tokens in the topic / base share, tokens, tokens in topic)"""
    n = sum(sum(c[w] for c in counts_by_topic.values()) for w in words)
    hit = sum(counts_by_topic[t][w] for t in letters for w in words)
    base = sum(total_by_topic.get(t, 0) for t in letters) / sum(total_by_topic.values())
    return (hit / n / base if n else float("nan")), n, hit


def binomial_tail(k, n, p):
    """P(X ≥ k) for X ~ Bin(n, p), in log space"""
    if n == 0:
        return 1.0
    logs = [math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1) + i * math.log(p) + (n - i) * math.log1p(-p) for i in range(k, n + 1)]
    top = max(logs)
    return min(1.0, math.exp(top) * sum(math.exp(x - top) for x in logs))


def matched_random(words, counts, pool, rng):
    """one random word per predicted word, of similar frequency, not itself predicted"""
    chosen = set()
    for w in words:
        lo, hi = counts[w] * FREQUENCY_BAND[0], counts[w] * FREQUENCY_BAND[1]
        options = [x for x in pool if lo <= counts[x] <= hi and x not in words]
        if options:
            chosen.add(rng.choice(options))
    return chosen


def score(predicted, test, rng, shuffled_predictions=()):
    """lines: per topic and language, enrichment of predicted words on the test half against the controls"""
    lines = [f"{'topic':13} {'lang':4} {'words':>5} {'tokens':>6} {'ratio':>6} {'binom p':>8} {'random pct':>10} {'shuffled pct':>12}"]
    summary = []
    for language, (counts_by_topic, totals) in test.items():
        counts = sum(counts_by_topic.values(), Counter())
        pool = [w for w in counts if counts[w] >= 1]
        for topic, letters in TOPICS.items():
            if sum(totals.get(t, 0) for t in letters) < MIN_TOKENS or topic not in predicted:
                continue
            words = {w for w in predicted[topic] if counts[w]}
            ratio, n, hit = enrichment(words, counts_by_topic, letters, totals)
            base = sum(totals.get(t, 0) for t in letters) / sum(totals.values())
            p = binomial_tail(hit, n, base)
            randoms = [enrichment(matched_random(words, counts, pool, rng), counts_by_topic, letters, totals)[0] for _ in range(RANDOM_DRAWS)]
            random_pct = sum(r < ratio for r in randoms if not math.isnan(r)) / RANDOM_DRAWS
            shuffled = [enrichment({w for w in s.get(topic, ()) if counts[w]}, counts_by_topic, letters, totals)[0] for s in shuffled_predictions]
            shuffled_pct = sum(r < ratio for r in shuffled if not math.isnan(r)) / len(shuffled) if shuffled else float("nan")
            lines.append(f"{topic:13} {language:4} {len(words):5} {n:6} {ratio:6.2f} {p:8.1e} {random_pct:10.0%} {shuffled_pct:12.0%}")
            summary.append((topic, language, ratio, random_pct, shuffled_pct))
    return lines, summary


def halves(word_tokens):
    """[(word, topic letter, language, odd?)] → {half: {language: (topic letter → Counter, topic letter → tokens)}}"""
    out = {}
    for odd in (True, False):
        out[odd] = {}
        for language in LANGUAGES:
            by_topic = defaultdict(Counter)
            for w, letter, lang, o in word_tokens:
                if o == odd and lang == language:
                    by_topic[letter][w] += 1
            out[odd][language] = (by_topic, {t: c.total() for t, c in by_topic.items()})
    return out


def train_check(train, test, predicted):
    """among the words most typical of a topic on the odd pages, test-half ratio of Chinese-predicted vs not"""
    lines = [f"{'topic':13} {'lang':4} {'predicted: n ratio':>20} {'not predicted: n ratio':>24}"]
    for language in LANGUAGES:
        by_topic, totals = train[language]
        test_topic, test_totals = test[language]
        for topic, letters in TOPICS.items():
            if sum(totals.get(t, 0) for t in letters) < MIN_TOKENS or topic not in predicted:
                continue
            own = sum((by_topic[t] for t in letters), Counter())
            rest = sum((c for t, c in by_topic.items() if t not in letters), Counter())
            typical = [w for w, _ in sorted(log_odds(own, rest).items(), key=lambda x: -x[1])[:TRAIN_TOP]]
            yes = [w for w in typical if w in predicted[topic]]
            no = [w for w in typical if w not in predicted[topic]]
            r_yes = enrichment(yes, test_topic, letters, test_totals)
            r_no = enrichment(no, test_topic, letters, test_totals)
            lines.append(f"{topic:13} {language:4} {len(yes):8} {r_yes[0]:11.2f} {len(no):12} {r_no[0]:11.2f}")
    return lines


def run(word_tokens, matcher, word_syllables, topic_chars, rng, np_rng, excluded=frozenset(), label=""):
    top = matcher.top()
    predicted = predictions(word_syllables, top, topic_chars, excluded)
    shuffled = [predictions(word_syllables, matcher.top(np_rng), topic_chars, excluded) for _ in range(SHUFFLE_DRAWS)]
    split = halves(word_tokens)
    frozen = [f"frozen prediction ({label}): " + "; ".join(f"{t} {len(ws)} words, e.g. " + " ".join(
        f"{w} {glyphs(w)}" if label.startswith("Voynich") else w for w in sorted(ws, key=lambda w: -sum(1 for x in word_tokens if x[0] == w))[:SHOWN // 2])
        for t, ws in predicted.items())]
    lines, summary = score(predicted, split[False], rng, shuffled)
    return frozen, lines, summary, predicted, split


def voynich_tokens():
    return [(t.word, t.I, t.L, is_odd(t.folio)) for t in stem_tokens() if re.fullmatch("[a-z]+", t.word) and not is_foreign(t.word) and t.L in LANGUAGES]


def calibration_tokens(matcher, sounds, noise, rng, real_distribution):
    """the classics cut into pages, every character written as the syllable our key would give its Hakka reading"""
    writes = matcher.best_syllables(CALIBRATION_VARIETY)
    pool, weights = list(real_distribution), list(real_distribution.values())
    letter = {"本草": "H", "傷寒論": "S", "黃帝內經": "T"}
    out = []
    for name in CLASSICS:
        text = [c for c in "".join(HAN.findall(body(TEXTS[name]))) if c in writes]
        for k, c in enumerate(text):
            syllable = rng.choices(pool, weights)[0] if rng.random() < noise else writes[c]
            out.append((syllable, letter[name], LANGUAGES[0], (k // CALIBRATION_PAGE) % 2 == 1))  # one pseudo-language
    return out


def main():
    rng, np_rng = random.Random(SEED), np.random.default_rng(SEED)
    _, sounds, _, _, _, old_counts = setup()
    word_tokens = voynich_tokens()
    counts = Counter(w for w, *_ in word_tokens)
    word_syllables = {w: core_syllables(w)[0] for w, n in counts.items() if n >= MIN_WORD_COUNT}
    syllables = {s for sylls in word_syllables.values() for s in sylls}
    real_distribution = Counter(s for w, *_ in word_tokens for s in core_syllables(w)[0])
    syllables |= {s for s, n in real_distribution.items() if n >= MIN_WORD_COUNT}
    matcher = Matcher(syllables, sounds, old_counts)
    classics = classic_counts(CLASSICS)
    by_classic = topic_characters(classics)
    automatic = {topic: by_classic[name] for topic, name in TOPIC_TEXTS.items()}
    hand_chars, hand_words = hand_list()
    lines = [__doc__.split("\n")[0], "", "varieties: " + ", ".join(f"{v} {TESTED_NAMES[v]}" for v in OLD_VARIETIES),
             "topic characters (automatic): " + "; ".join(f"{t} {''.join(sorted(c))}" for t, c in automatic.items()),
             "topic characters (hand list, semi-blind): " + "; ".join(f"{t} {''.join(sorted(c))}" for t, c in hand_chars.items()),
             f"hand-list source words left out of its predictions: {len(hand_words)}", ""]
    summaries = {}
    for label, topic_chars, excluded in (("Voynich, automatic list", automatic, frozenset()), ("Voynich, hand list", hand_chars, frozenset(hand_words))):
        frozen, scored, summaries[label], predicted, split = run(word_tokens, matcher, word_syllables, topic_chars, rng, np_rng, excluded, label)
        lines += [f"## {label}", *frozen, "", "even pages (ratio = topic share of the predicted words' tokens / base share; pct = share of controls below)", *scored, "",
                  "among the 30 words most typical of the topic on odd pages: even-page ratio, Chinese-predicted vs not", *train_check(split[True], split[False], predicted), ""]
    lines.append("## Calibration: the classics written with our key as Hakka, pages of 300 characters, topics herbal = 本草, recipes = 傷寒論 (text = 黃帝內經)")
    lines.append("topic characters come from all of each classic (an upper bound: the same texts)")
    for noise in CALIBRATION_NOISE:
        fake = calibration_tokens(matcher, sounds, noise, rng, real_distribution)
        fake_counts = Counter(w for w, *_ in fake)
        fake_syllables = {w: [w] for w, n in fake_counts.items() if n >= MIN_WORD_COUNT}
        topics = {"herbal": automatic["herbal"], "recipes": automatic["recipes"]}
        _, scored, _, _, _ = run(fake, matcher, fake_syllables, topics, rng, np_rng, label=f"calibration noise {noise:.0%}")
        lines += [f"noise {noise:.0%}", *scored]
    OUT.write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
