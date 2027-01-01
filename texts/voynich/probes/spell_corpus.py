#!/usr/bin/env python3
"""The Chinese spells (dhāraṇī) of the Buddhist canon, volumes T19 to T21, as plain text: one spell a line, file <tab> author <tab> spell.
Source: CBETA XML (github.com/cbeta-org/xml-p5, non-commercial use, local only), passages marked cb:type="dharani", in data/dharani_cbeta/xml.
In a spell: 。 = end of a numbered group (or a comma), space = gap left by the edition, ² = the note 二合, two characters read as one sound (娑嚩 = sva),
□ = a character without Unicode. Variant readings and Siddham letters are left out.
usage: python3 -I spell_corpus.py   (-I: the files are foreign) → data/dharani_cbeta/spells.tsv"""
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

FOLDER = Path(__file__).parent / "data" / "dharani_cbeta"
TEI, CB, XML = "{http://www.tei-c.org/ns/1.0}", "{http://www.cbeta.org/ns/1.0}", "{http://www.w3.org/XML/1998/namespace}"
GROUP_NUMBER = re.compile(r"[第一二三四五六七八九十廿卅百句]+")
JOINED, GROUP_END, UNKNOWN = "²", "。", "□"
HAN = re.compile(r"[㐀-鿿\U00020000-\U0003ffff]")


def rare_characters(root):
    """id of a rare character -> its Unicode sign, if it has one"""
    signs = {}
    for char in root.iter(TEI + "char"):
        for mapping in char.iter(TEI + "mapping"):
            if "unicode" in mapping.get("type", "") and mapping.text:
                signs["#" + char.get(XML + "id")] = chr(int(mapping.text[2:], 16))
    return signs


def from_note(note):
    words = "".join(HAN.findall("".join(note.itertext())))
    return GROUP_END if GROUP_NUMBER.fullmatch(words) else JOINED if "合" in words else ""


def written(element, rare):
    out = [element.text or ""]
    for child in element:
        foreign = child.tag == CB + "t" and not child.get(XML + "lang", "zh").startswith("zh")
        if child.tag == TEI + "note":
            out.append(from_note(child) if child.get("place") == "inline" else "")
        elif child.tag == TEI + "g":
            out.append(rare.get(child.get("ref"), UNKNOWN))
        elif child.tag != TEI + "rdg" and not foreign:
            out.append(written(child, rare))
        out.append(child.tail or "")
    return "".join(out)


def tidy(text):
    text = re.sub(r"[，。、；：！？,.;]", GROUP_END, re.sub(r"[\n\r\t]", "", text))
    text = "".join(c if HAN.match(c) or c in JOINED + GROUP_END + UNKNOWN else " " if c.isspace() else "" for c in text)
    return re.sub(r" *。[ 。]*", GROUP_END, re.sub(" +", " ", text)).strip(" 。")


def main():
    rows, files = [], sorted((FOLDER / "xml").glob("*.xml"))
    for path in files:
        root = ET.parse(path).getroot()
        rare = rare_characters(root)
        author = next((a.text for a in root.iter(TEI + "author") if a.text), "?").strip()
        rows += [(path.stem, author, spell) for p in root.iter(TEI + "p") if p.get(CB + "type") == "dharani" and (spell := tidy(written(p, rare)))]
    (FOLDER / "spells.tsv").write_text("".join("\t".join(row) + "\n" for row in rows), encoding="utf8")
    text = "".join(spell for *_, spell in rows)
    print(f"{len(files)} files, {len({r[0] for r in rows})} with spells, {len(rows)} spells, {len(HAN.findall(text))} characters, "
          f"{text.count(GROUP_END)} group ends, {text.count(JOINED)} joined pairs, {text.count(UNKNOWN)} unknown characters")
    print("authors:", Counter(author for _, author, _ in rows).most_common(12))


if __name__ == "__main__":
    sys.exit(main())
