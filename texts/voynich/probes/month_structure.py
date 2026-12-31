#!/usr/bin/env python3
"""Structural match of the 12 f67r1 sector labels with month-name sets of many calendars (no sound values).
For a calendar, the 12×12 matrix of name-to-name similarity (shared pieces: -ber, Rabīʿ I/II, -zuki, X+月 …) is its
fingerprint. The labels' own similarity matrix is compared with it under all 12 starts × 2 directions (Pearson r
over the 66 pairs); the best r is judged against random 12-label sets from other pages.
Month names are standard romanizations, written from memory (2026-12-20)."""
import random
import sys
from difflib import SequenceMatcher
from pathlib import Path
from statistics import correlation
from month_isomorph import MONTHS, PAGE, labels_by_page
from voynich_corpus import glyphs

NULL_SETS = 2000
LENGTHS_OUT = Path(__file__).with_name("month_lengths.out")  # written by --lengths
LENGTHS_NULLS = 10_000
MONTH_LENGTHS = dict(zip("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)))
RIM_LABELS = {"f67v1": "damamm dairkal okalary darechkalal okolaldy dchesykchy ykeodar deeeoskol ockhosam kochardy ochodare olsaiiny".split(),
              "f67r1": "otaldy otoky seeaiir ykeesary sosaiir oteeydar ytodaiir sheosam ykeeody okeolsal okeeysar dalary".split(),
              "f67r2 rim, red": "ykshysaram ykecholseesydy cheyshsokar shekchysykos ykeodyokchy dchetay ykchykcheyykchys chkchdar ykarykaly lkshykchyokar chkychykchschy ykeesykchos".split(),
              "f67r2 faces": "qotoear dchdar ysaldal ytodal toldaiin otardy chodalg ytchodly octhys ytokar otolor okodar".split(),
              "f68v2": "oteydalar otoseysary yshesasarshy socthschety oteoysorasaly yteodychetey oteeosalamchy otchdychetal adairchdyaiin dchedaldaiin ykeeepolypchy choteeydary".split()}
CALENDARS = {
    "Chinese numeral": "zheng yue|er yue|san yue|si yue|wu yue|liu yue|qi yue|ba yue|jiu yue|shi yue|shi yi yue|shi er yue",
    "Chinese numeral bare": "zheng|er|san|si|wu|liu|qi|ba|jiu|shi|shi yi|shi er",
    "Chinese literary": "duan yue|hua yue|tong yue|mei yue|pu yue|he yue|qiao yue|gui yue|ju yue|yang yue|dong yue|la yue",
    "Chinese branches": "yin|mao|chen|si|wu|wei|shen|you|xu|hai|zi|chou",
    "Korean": "jeong wol|i wol|sam wol|sa wol|o wol|yu wol|chil wol|pal wol|gu wol|si wol|sib il wol|sib i wol",
    "Vietnamese": "thang gieng|thang hai|thang ba|thang tu|thang nam|thang sau|thang bay|thang tam|thang chin|thang muoi|thang mot|thang chap",
    "Tibetan ordinal": "zla ba dang po|zla ba gnyis pa|zla ba gsum pa|zla ba bzhi pa|zla ba lnga pa|zla ba drug pa|zla ba bdun pa|"
                       "zla ba brgyad pa|zla ba dgu pa|zla ba bcu pa|zla ba bcu gcig pa|zla ba bcu gnyis pa",
    "Tibetan ordinal bare": "dang po|gnyis pa|gsum pa|bzhi pa|lnga pa|drug pa|bdun pa|brgyad pa|dgu pa|bcu pa|bcu gcig pa|bcu gnyis pa",
    "Tibetan mansions": "mchu zla|dbo zla|nag zla|sa ga zla|snron zla|chu stod zla|gro bzhin zla|khrums stod zla|tha skar zla|"
                        "smin drug zla|mgo zla|rgyal zla",
    "Mongolian numeral": "negdugeer sar|khoyordugaar sar|guravdugaar sar|dorovdugeer sar|tavdugaar sar|zurgaadugaar sar|"
                         "doloodugaar sar|naimdugaar sar|yesdugeer sar|aravdugaar sar|arvan negdugeer sar|arvan khoyordugaar sar",
    "Mongolian animals": "bar|tuulai|luu|mogoi|mori|khoni|bich|takhia|nokhoi|gakhai|khulgana|ukher",
    "Japanese wafu": "mutsuki|kisaragi|yayoi|uzuki|satsuki|minazuki|fumizuki|hazuki|nagatsuki|kannazuki|shimotsuki|shiwasu",
    "Persian": "farvardin|ordibehesht|khordad|tir|mordad|shahrivar|mehr|aban|azar|dey|bahman|esfand",
    "Arabic Hijri": "muharram|safar|rabi al awwal|rabi al thani|jumada al ula|jumada al akhira|rajab|shaban|ramadan|shawwal|"
                    "dhu al qada|dhu al hijja",
    "Syriac": "tishrin qdim|tishrin hray|kanun qdim|kanun hray|shbat|adar|nisan|iyar|hziran|tammuz|ab|ilul",
    "Babylonian": "nisannu|ayyaru|simanu|duuzu|abu|ululu|tashritu|arahsamna|kislimu|tebetu|shabatu|addaru",
    "Hebrew": "nisan|iyyar|sivan|tammuz|av|elul|tishrei|cheshvan|kislev|tevet|shevat|adar",
    "Latin": "ianuarius|februarius|martius|aprilis|maius|iunius|iulius|augustus|september|october|november|december",
    "Voynich zodiac Romance": "ienvier|fevrier|mars|aberil|may|iong|iollet|augst|septembre|octembre|novembre|decembre",
    "Coptic": "thout|paopi|hathor|koiak|tobi|meshir|paremhat|parmouti|pashons|paoni|epip|mesori",
}


def matrix(items):
    return [SequenceMatcher(None, a, b).ratio() for i, a in enumerate(items) for b in items[i + 1:]]


def best_fit(label_glyphs, fingerprint):
    best = (-1.0, 0, 1)
    for direction in (1, -1):
        for start in range(MONTHS):
            order = [label_glyphs[(start + direction * k) % MONTHS] for k in range(MONTHS)]
            best = max(best, (correlation(matrix(order), fingerprint), start, direction))
    return best


def length_fit(labels, first_month, step):
    """labels that agree with the month lengths: by first sign (d = 31 days, o = 30, any other = February), by last sign (y = 30 days, no y = longer or February)"""
    days = [list(MONTH_LENGTHS.values())[(first_month + step * i) % 12] for i in range(12)]
    starts = sum({"d": 31, "o": 30}.get(w[0], 28) == n for w, n in zip(labels, days))
    return starts, sum((w[-1] == "y") == (n == 30) for w, n in zip(labels, days))


def month_lengths():
    """do the rim labels follow the lengths of the months? whole labels dealt again, best of all 24 turns each time"""
    turns = [(first, step) for first in range(12) for step in (1, -1)]
    rng, out = random.Random(1), []
    for page, labels in RIM_LABELS.items():
        def best(order, score=sum):
            return max(score(length_fit(order, *turn)) for turn in turns)
        ranked = sorted(turns, key=lambda turn: -sum(length_fit(labels, *turn)))[:3]
        deals = [rng.sample(labels, 12) for _ in range(LENGTHS_NULLS)]
        chance = [sum(best(d, score) >= best(labels, score) for d in deals) / LENGTHS_NULLS for score in (sum, lambda x: x[0], lambda x: x[1])]
        out += [f"{page}: chance of the best turn, starts and ends together {chance[0]:.3f}, starts alone {chance[1]:.3f}, ends alone {chance[2]:.3f}"]
        out += [f"  label 1 = {list(MONTH_LENGTHS)[first]}, {'clockwise' if step == 1 else 'reverse'}: starts {length_fit(labels, first, step)[0]}, ends {length_fit(labels, first, step)[1]} of 12" for first, step in ranked]
    LENGTHS_OUT.write_text("\n".join(out) + "\n", encoding="utf8")
    print("\n".join(out))


def main():
    pages = labels_by_page()
    circle = [w for w in pages[PAGE] if glyphs(w)][-MONTHS:]
    labels = [glyphs(w) for w in circle]
    pool = [glyphs(w) for p, ws in pages.items() if p != PAGE for w in ws if len(glyphs(w)) > 1]
    nulls = [random.sample(pool, MONTHS) for _ in range(NULL_SETS)]
    print(f"{'calendar':24} best r   p     month 1 = label")
    for name, names in CALENDARS.items():
        fingerprint = matrix(names.split("|"))
        r, start, direction = best_fit(labels, fingerprint)
        p = sum(best_fit(n, fingerprint)[0] >= r for n in nulls) / NULL_SETS
        print(f"{name:24} {r:6.3f} {p:6.3f}   {circle[start]} ({'clockwise' if direction == 1 else 'reverse'})")


if __name__ == "__main__":
    month_lengths() if "--lengths" in sys.argv else main()
