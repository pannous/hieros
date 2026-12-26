#!/usr/bin/env python3
"""f116v line 4, oror sheey, as Chinese numbers (user 2026-12-26): or or sheey = 二 二 三 "er er san"?
Our unchanged keys read or = vowel + r and sheey = S + e/i + weak nasal. In which dialect tables is 二 a vowel + r (or l) and 三 = s + e/i + nasal?
usage: python3 er_er_san.py > er_er_san.out"""
import re

from chinese_varieties import CORE, FOLDER, HISTORICAL, european_ear, readings

RHOTIC = re.compile(r"^([aeiou]*(ɚ|r|l|ɭ)|r)$")  # 二 as or: er, ɚ, ir, əl
OPEN_TWO = re.compile(r"^[jyv]?i+$")  # 二 as or in the strict key, where final r only marks an open syllable: ji, i
WEAK_THREE = re.compile(r"^s[ei]+(ŋ|n|m|ⁿ)$")  # 三 as sheey
OPEN_THREE = re.compile(r"^s[ei]+$")  # the same with the nasal lost
AN_THREE = re.compile(r"^s(a|ia)+(ŋ|n|m|ⁿ)$")  # 三 as saiin
SHOWN = "一二三四十"


def heard(table):
    try:
        return {c: european_ear(s) for c, s in readings(table).items() if c in SHOWN}
    except (ValueError, IndexError, TypeError) as problem:
        print("unreadable table:", table, problem)
        return {}


def main():
    for name, table in {**CORE, **HISTORICAL}.items():
        print(name, heard(table))
    tables = {p.name: heard(p.name) for p in sorted(FOLDER.glob("*.tsv"))}
    tables = {name: t for name, t in tables.items() if t.get("二") and t.get("三")}
    er = {name for name, t in tables.items() if RHOTIC.match(t["二"])}
    ji = {name for name, t in tables.items() if OPEN_TWO.match(t["二"])}
    print(f"\n{len(tables)} tables, 二 = vowel + r/l in {len(er)}, 二 = ji/i in {len(ji)}")
    for label, form in (("s + e/i + nasal (sheey)", WEAK_THREE), ("s + e/i, open", OPEN_THREE), ("s + a + nasal (saiin)", AN_THREE)):
        three = {name for name, t in tables.items() if form.match(t["三"])}
        print(f"三 = {label}: {len(three)}, together with er: {len(three & er)} (by chance {len(three) * len(er) / len(tables):.0f}), with ji: {len(three & ji)} (by chance {len(three) * len(ji) / len(tables):.0f})")
        if form is not AN_THREE:
            for name in sorted(three & (er | ji)):
                print("   ", name, tables[name])


if __name__ == "__main__":
    main()
