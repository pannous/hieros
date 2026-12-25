#!/usr/bin/env python3
"""Build the plain transcription files from the default transcription voynich.eva.txt (a link to ZL 3b).

  voynich.eva.pure.txt / .tsv      every line in EVA, comments and marks as in the source
  voynich.unicode.pure.txt / .tsv  every line in Voynich glyphs, without comments
  voynich.unicode.txt              annotated by hand: only the readings are replaced, every note stays
  voynich.sound.txt                through eva_to_sound.py

usage: parse_voynich_to_unicode.py"""
import re
import subprocess
import sys
from pathlib import Path

eva_to_unicode={'a':'󿐐', 'b':'󿐈', 'c':'󿐌', 'd':'󿐉', 'e':'󿐆', 'f':'󿐠', 'g':'󿐋', 'h':'󿐏', 'i':'󿐀', 'j':'󿐂', 'k':'󿐢', 'l':'󿐚', 'm':'󿐄', 'n':'󿐁', 'o':'󿐔', 'p':'󿐡', 'q':'󿐝', 'r':'󿐃', 's':'󿐊', 't':'󿐣', 'u':'󿐑', 'v':'󿐛', 'x':'󿐜', 'y':'󿐗', 'z':'󿐞', 'A':'󿐒', 'E':'󿐇', 'F':'󿐨', 'H':'󿐎', 'I':'󿐅', 'K':'󿐪', 'O':'󿐕', 'P':'󿐩', 'S':'󿐍', 'T':'󿐫', 'Y':'󿐘', '"':'󿐱', '\'':'󿐰', '*':'󿐿', '+':'󿐲','.':' '}
# rare signs of the f57v ring, chosen by hand; the other @NNN; codes stay as they are
rare_to_unicode = {'@169;': '󿑩', '@170;': '󿑪', '@171;': '󿑫', '@172;': '󿑀'}

# lines=open("voynich_v101.txt").readlines()
FOLDER = Path(__file__).resolve().parent
SOURCE = FOLDER / "voynich.eva.txt"
ANNOTATED = FOLDER / "voynich.unicode.txt"
TABLE_HEAD = "folio\tside\tline\ttext"
SIDES = {"r": "front", "v": "back"}
LINE = re.compile(r"^<f(\w+)\.(\w+),[^>]*>\s*(.*)$")
FOLIO = re.compile(r"(\d+)([rv])(\d*)")
GAP = re.compile(r"\.?<[-~]>\.?")  # a drawing interrupts the line: a word break
TAG = re.compile(r"<[^>]*>")
ANNOTATED_LINE = re.compile(r"^(?:f\w+ )?folio (?:(\d+) ([rv]\d*)|(Ros))\.(\w+)(?: (.*))?$")
NOTE = re.compile(r"\s*((?:#\s*\S|[⭐⭑]|[A-Za-z]{3,}).*)$")
OWN_READING = "≈"  # a line with this sign holds a reading made by hand


def source_lines():
    return [m.groups() for raw in SOURCE.read_text().splitlines() if (m := LINE.match(raw))]


def to_unicode(text):
    text = TAG.sub("", GAP.sub(".", text))
    for code, sign in rare_to_unicode.items():
        text = text.replace(code, sign)
    return "".join(eva_to_unicode.get(c, c) for c in text).strip()


def place(folio):
    """67v1 → ("67", "back 1"), 1r → ("1", "front"), Ros → ("Ros", "")"""
    if not (m := FOLIO.fullmatch(folio)):
        return folio, ""
    return m[1], f"{SIDES[m[2]]} {m[3]}".strip()


def write_plain(name, lines):
    rows = [(*place(folio), number, text) for folio, number, text in lines]
    (FOLDER / f"{name}.txt").write_text("".join(
        f"folio {' '.join(filter(None, (folio, side)))}, line {number}\t{text}\n" for folio, side, number, text in rows))
    (FOLDER / f"{name}.tsv").write_text("\n".join([TABLE_HEAD, *("\t".join(row) for row in rows)]) + "\n")


def annotated_prefix(folio, number):
    if not (m := FOLIO.fullmatch(folio)):
        return f"folio {folio}.{number}"
    return f"f{folio}{'' if m[3] else number} folio {m[1]} {m[2]}{m[3]}.{number}"


def update_annotated(lines):
    readings = {(folio, number): to_unicode(text) for folio, number, text in lines}
    order = list(readings)
    out, done = [], set()
    present = {(m[3] or m[1] + m[2], m[4]) for raw in ANNOTATED.read_text().splitlines() if (m := ANNOTATED_LINE.match(raw))}
    for raw in ANNOTATED.read_text().splitlines():
        if not (m := ANNOTATED_LINE.match(raw)):
            out.append(raw)
            continue
        key = (m[3] or m[1] + m[2], m[4])
        if key not in readings:
            print(f"not in {SOURCE.resolve().name}, removed: {raw}")
            continue
        if OWN_READING in raw:
            print(f"own reading kept: {raw}")
            out.append(raw)
        else:
            note = NOTE.search(m[5] or "")
            out.append(" ".join(filter(None, (annotated_prefix(*key), readings[key], note and note[1]))))
        done.add(key)
        for following in order[order.index(key) + 1:]:  # lines the old conversion had swallowed
            if following in present or following in done:
                break
            out.append(f"{annotated_prefix(*following)} {readings[following]}")
            done.add(following)
    if missing := [key for key in order if key not in done]:
        sys.exit(f"no place found in {ANNOTATED.name} for {missing}")
    ANNOTATED.write_text("\n".join(out) + "\n")


if __name__ == "__main__":
    lines = source_lines()
    write_plain("voynich.eva.pure", lines)
    write_plain("voynich.unicode.pure", [(folio, number, to_unicode(text)) for folio, number, text in lines])
    update_annotated(lines)
    subprocess.run([sys.executable, FOLDER / "eva_to_sound.py"], cwd=FOLDER, check=True, stdout=subprocess.DEVNULL)
    print(f"{len(lines)} lines from {SOURCE.resolve().name}")
