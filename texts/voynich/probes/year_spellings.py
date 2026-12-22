"""年 from the other side (user 2026-12-22): all dialect sounds of a character, spelled with our key and similar keys,
and whether those spellings live on the calendar pages. Control: the same for the common characters.
usage: PYTHONPATH=. python3 year_spellings.py"""
import json
import re
from collections import Counter, defaultdict
from itertools import product

import numpy as np

import chinese_varieties as cv
from bath_homophones import TEXTS
from entropy_languages import HAN, body
from homonyms import DATA, glyphs
from voynich_corpus import tokens
from weak_nasal import tilde_kept

CACHE = DATA / "character_sounds.json"
COMMON, MIN_TABLES, MIN_USES, SHOWN_FORMS = 500, 200, 20, 22
ANIMALS = "鼠牛虎兔龍蛇馬羊猴雞狗豬"
CALENDAR_WORDS = "年月日春夏秋冬歲時星天正閏朔望旦夜"
CALENDAR_FOLIOS = re.compile(r"f(67|68|69|70|71|72|73)")  # sky, Moon, seasons, zodiac
PREFIXES = ["", "o", "qo"]
NASAL = "q"  # mark of a nasalised vowel, see weak_nasal.tilde_kept
# sound → spellings; "ours" = notes/beliefs.md, the others change one thing
ONSETS = [("[mnɱȵɲɳ]", "d"), ("ŋ|ɴ", "y"), ("[lɭɺɾ]", "l r"), ("[rɹɻʐʑzʒ]+", "r"), ("(ts|tʂ|tɕ|tʃ|dz|dʐ|dʑ|dʒ|c)[hʰ]", "ch"), ("(ts|tʂ|tɕ|tʃ|dz|dʐ|dʑ|dʒ|c)", "k"),
          ("t[hʰ]", "cth tch"), ("k[hʰ]", "ckh kch"), ("p[hʰ]", "cph pch"), ("[tdʈɖ]", "t"), ("[kgɡ]", "k"), ("[pb]", "p"), ("[fɸ]", "f"), ("[sʂɕʃ]", "sh s"), ("[hxχħɦʁ]", "ch"), ("", "")]
KEYS = {"ours: n = d": {}, "n heard as l": {"d": "l r"}, "n = y (ŋ, as Hakka)": {"d": "y"}, "n = t (Dunhuang nd)": {"d": "t"}}
AFTER_N = {"narrow": "eein ein eeiin eiin iin in", "a": "aiin ain", "ia": "aiin", "ua": "ain aiin", "round": "oiin oin"}


def spelled_rime(rime):
    """our key's spellings of a rime as heard by a European"""
    nasal, stop, ng = re.search(r"[nɲɳ]$", rime), re.search(r"[ptkʔbdgrɡ]$", rime), re.search(r"[ŋɴ]$", rime)
    core = cv.european_ear(re.sub(r"[nɲɳŋɴmptkʔbdgrɡ]+$", "", rime.replace(NASAL, ""))) or "i"
    kind = "a" if re.fullmatch("a+", core) else "ia" if re.fullmatch("[iyj]+[ea]+", core) else "ua" if re.fullmatch("[uwo]+a", core) else "round" if re.fullmatch("[ouw]+", core) else "narrow"
    if nasal:
        return AFTER_N["ia"].split() + (AFTER_N["narrow"].split() if "e" in core else []) if kind == "ia" else AFTER_N[kind].split()
    if rime.endswith("m"):
        return ["am"] if "a" in core else ["m", "eem"]
    if ng:
        return {"a": ["dy"], "ia": ["dy", "edy"], "ua": ["eedy"], "round": ["ody", "eody"], "narrow": ["edy", "eedy"]}[kind]
    if stop:
        return {"a": ["al", "ar"], "ia": ["al", "ar", "eel"], "ua": ["al"], "round": ["ol", "eol"], "narrow": ["eel", "el"]}[kind]
    return {"a": ["a", "ar", "al"], "ia": ["eey", "ey"] if core.endswith("e") else ["ar", "al"], "ua": ["ar", "al"], "round": ["o", "eo", "ol", "or"], "narrow": ["y", "ey", "eey"]}[kind]


def spellings(sound, change):
    pattern, onset = next((p, o) for p, o in ONSETS if re.match(p, sound))
    rime = sound[re.match(pattern, sound).end():]
    onset = " ".join(change.get(o, o) for o in onset.split()) or ""
    return {p + o + r for p, o, r in product(PREFIXES, onset.split() or [""], spelled_rime(rime))}


def collect():
    """character → {sound: number of tables}, with nasalised vowels kept; slow once, then cached"""
    if CACHE.exists():
        return json.loads(CACHE.read_text())
    cv.without_tone, cv.SYLLABLE = tilde_kept, re.compile(r"^[^\W\d_]{1,9}$")
    frequent = Counter("".join("".join(HAN.findall(body(f))) for f in TEXTS.values()))
    wanted = {c for c, _ in frequent.most_common(COMMON)} | set(CALENDAR_WORDS + ANIMALS)
    sounds = defaultdict(Counter)
    for table in cv.tables():
        try:
            known = cv.table_readings(table)
        except (ValueError, UnicodeDecodeError, IndexError):
            continue
        for c in wanted & known.keys():
            sounds[c][known[c]] += 1
    CACHE.write_text(json.dumps(sounds, ensure_ascii=False))
    return sounds


def main():
    sounds = collect()
    words = list(tokens())
    here, all_ = Counter(t.word for t in words if CALENDAR_FOLIOS.match(t.folio)), Counter(t.word for t in words)
    share = here.total() / all_.total()
    uses = lambda s: (sum(here[w] for w in s), sum(all_[w] for w in s))
    year = Counter(sounds["年"])
    print(f"calendar pages f67–f73: {here.total()} of {all_.total()} words ({share:.1%})\n\n年 in {year.total()} tables, {len(year)} forms ({NASAL} = nasalised vowel)")
    for form, n in year.most_common(SHOWN_FORMS):
        s = spellings(form, {})
        h, a = uses(s)
        print(f"  {form:8}{n:4}  {h:3}/{a:<4} expected {a * share:5.1f}  " + ", ".join(f"{w} {glyphs(w)} {here[w]}/{all_[w]}" for w in sorted(s, key=lambda w: -all_[w])[:6] if all_[w]))
    print("\nhow far the spellings gather on the calendar pages (observed / expected, mean over the tables), and rank among the characters")
    for label, change in KEYS.items():
        score = {}
        for c, forms in sounds.items():
            total, tables = 0, 0
            for form, n in forms.items():
                h, a = uses(spellings(form, change))
                if a >= MIN_USES:
                    total, tables = total + n * (h + 1) / (a * share + 1), tables + n
            if tables >= MIN_TABLES:
                score[c] = total / tables
        order = sorted(score, key=score.get, reverse=True)
        print(f"  {label:24} 年 {score.get('年', 0):.2f} rank {order.index('年') + 1 if '年' in score else '-'} of {len(order)}; calendar words: "
              + " ".join(f"{c} {score[c]:.2f} ({order.index(c) + 1})" for c in CALENDAR_WORDS if c in score) + f"; top: {''.join(order[:15])}")
    print("\nevery word on the calendar pages that could be 年 by one of the keys")
    lines = defaultdict(list)
    for t in words:
        lines[t.folio, t.line].append(t)
    for label, change in KEYS.items():
        fit = Counter()
        for form, n in year.items():
            for w in spellings(form, change):
                fit[w] += n / year.total()
        found = sorted((w for w in fit if here[w]), key=lambda w: -here[w] / (all_[w] * share + 1))
        print(f"  {label}: " + ", ".join(f"{w} {glyphs(w)} {here[w]}/{all_[w]} (×{here[w] / (all_[w] * share):.1f}, {fit[w]:.0%} of tables)" for w in found[:14]))


if __name__ == "__main__":
    main()
