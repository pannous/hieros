"""Is there a dialect with -r, -l and -n side by side (chedar, chedal, chedaiin)? (user 2026-12-22)
1  the sound of 兒, the suffix of 點兒, in all tables   2  tables whose syllables end in r, l and n"""
import re
from collections import Counter

import chinese_varieties as cv

FINALS = {"r": "[rɹɻɾʐɚɝ]$", "l": "[lɭɫɬ]$", "n": "[nɲɳ]$", "ŋ": "ŋ$", "stop": "[ptkʔbdg]$"}
SUFFIX, MIN_CHARACTERS, MIN_SHARE, SHOWN = "兒", 500, .01, 14
kinds, forms, places, both = Counter(), {}, {}, []
for table in cv.tables():
    try:
        known = cv.table_readings(table)
    except (ValueError, UnicodeDecodeError, IndexError):
        continue
    if s := known.get(SUFFIX):
        kind = "l" if re.search("[lɭɫɬ]", s) else "r" if re.search("[rɹɻɾɚɝʐ]", s) else "nasal" if re.search("[nɲɳŋȵɴ]", s) else "plain vowel or other"
        kinds[kind] += 1
        forms.setdefault(kind, Counter())[s] += 1
        places.setdefault(kind, []).append(str(getattr(table, "stem", table)))
    if len(known) >= MIN_CHARACTERS:
        share = {k: sum(bool(re.search(p, s)) for s in known.values()) / len(known) for k, p in FINALS.items()}
        if min(share["r"], share["l"], share["n"]) > 0 or share["l"] >= MIN_SHARE or share["r"] >= MIN_SHARE:
            both.append((min(share["r"], share["l"], share["n"]), share, str(getattr(table, "stem", table))))
print(f"1  {SUFFIX}: " + ", ".join(f"{k} {n} ({n / kinds.total():.0%})" for k, n in kinds.most_common()))
for k in kinds:
    print(f"   {k}: " + " ".join(f"{s} {n}" for s, n in forms[k].most_common(12)), "| e.g.", ", ".join(places[k][:SHOWN]))
print(f"2  tables with -l or -r: {len(both)}; with r, l and n all present: {sum(b[0] > 0 for b in both)}")
for low, share, name in sorted(both, key=lambda b: (-b[0], -b[1]["l"] - b[1]["r"]))[:SHOWN * 2]:
    print(f"   {name}: " + ", ".join(f"-{k} {v:.1%}" for k, v in share.items()))
print("   -l and -n: " + ", ".join(f"{name} l {s['l']:.0%} n {s['n']:.0%}" for _, s, name in sorted(both, key=lambda b: -min(b[1]["l"], b[1]["n"]))[:SHOWN]))
print("   -r and -n: " + ", ".join(f"{name} r {s['r']:.0%} n {s['n']:.0%}" for _, s, name in sorted(both, key=lambda b: -min(b[1]["r"], b[1]["n"]))[:SHOWN]))
