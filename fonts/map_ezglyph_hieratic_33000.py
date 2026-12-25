#!/usr/bin/env python3
"""Map EZGlyph Hieratic glyphs to an experimental U+33000 range."""

from __future__ import annotations

import argparse
import re
from collections import defaultdict
from statistics import median
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._c_m_a_p import cmap_format_12


SOURCE_START = 0x13000
SOURCE_END = 0x1342E
TARGET_OFFSET = 0x20000
ORIGINAL_APPEND_START = 0x34000
METRIC_FIX_START = 0x33000
FONT_FAMILY = "Egyptian Hieratic 33000"
FONT_SUBFAMILY = "Regular"
POSTSCRIPT_NAME = "EgyptianHieratic33000-Regular"
TRAY_SEPARATOR = 0xF861
DEFAULT_FONT_TRAY_PATHS = (
    Path("fonts/Font Tray - EZGlyph.docx"),
    Path("/tmp/ezdocmac/Font Tray - EZGlyph.docx"),
)
VISUAL_REJECTED_TRAY_MAPPINGS = {
    0x13042,  # A57: tray placeholder is not a standing king/offering figure.
    0x13046,  # A61: tray placeholder is horizontal, not a standing man.
    0x13049,  # A64: tray alias is standing, not seated with a bowl.
    0x13058,  # B8: tray placeholder renders as a dash, not a woman.
    0x130C6,  # D64: tray placeholder renders as a dash.
    0x130C7,  # D65: tray placeholder does not match the looped sign.
    0x130C8,  # D66: tray placeholder does not match the slanted sign.
    0x131A2,  # K8: tray placeholder renders as a dash, not a fish.
    0x132CD,  # R26: tray placeholder renders as a dash.
    0x13306,  # S46: tray placeholder renders as a dash.
    0x13332,  # T36: tray placeholder renders as a dash.
}

# What the Font Tray DOCX yielded before it was lost: used whenever the DOCX is not there.
RECORDED_TRAY_MAPPINGS = {
    0x13022: "uniE0DB", 0x13041: "uniE106", 0x13047: "uniE161", 0x13048: "uniE162", 0x1304A: "A59a",
    0x1304B: "uniE165", 0x1304C: "uniE166", 0x13059: "B8a", 0x130FB: "uniE741", 0x130FC: "uniE742",
    0x130FD: "uniE743", 0x1313E: "uniE8D4", 0x13197: "uniEB86", 0x13198: "uniEB87", 0x13199: "uniEB88",
    0x1319A: "uniEB8A", 0x131AC: "uniEC79", 0x132CE: "uniF231", 0x132CF: "uniF232", 0x132D0: "uniF233",
    0x133F7: "uniF770", 0x133F8: "Z1a", 0x133F9: "Z2a", 0x13404: "Z3a",
}  # fmt: skip
# EZGlyph's own glyph of these names is an empty stub; the drawing sits under another name.
DRAWN_ELSEWHERE = {
    0x13000: "F22",  # A1
    0x13076: "uniE521",  # D1
    0x13077: "uniE522",  # D2
    0x13079: "uniE524",  # D4
    0x13212: "uniEE63",  # N33
    0x13213: "uniEE64",  # N33a
    0x133DB: "uniF721",  # Y1
    0x133E4: "D37",  # Z1
    0x133E5: "D40",  # Z2
    0x133EA: "uniF763",  # Z3
}
# EZGlyph numbers some signs differently from Gardiner: the drawing of the first hieroglyph is filed under the second.
# Paired by eye in docs/hieratic.md.
MISFILED_DRAWINGS = {
    0x13116: 0x13117, 0x13119: 0x1311A, 0x1311B: 0x1311C, 0x13124: 0x13125, 0x13125: 0x13126, 0x13126: 0x13128,
    0x13130: 0x13132, 0x13131: 0x13134, 0x1313D: 0x1313E, 0x13186: 0x13187, 0x131A7: 0x131A8, 0x131A8: 0x131A9,
    0x131AB: 0x131AC, 0x131E4: 0x131E6, 0x131E6: 0x131E9, 0x131F3: 0x131F4, 0x131F4: 0x131F5, 0x131F5: 0x131F7,
    0x131F6: 0x131F8, 0x131FB: 0x131FE, 0x131FC: 0x131FF, 0x131FE: 0x13203, 0x131FF: 0x13204, 0x13204: 0x13206,
    0x13205: 0x13206, 0x1320C: 0x1320D, 0x13257: 0x13358, 0x13285: 0x1328A, 0x1328A: 0x1328B, 0x132E2: 0x132E3,
    0x132E3: 0x132E4, 0x132E4: 0x132E5, 0x132E5: 0x132E7, 0x132E7: 0x132E8, 0x1331D: 0x1331F, 0x1331E: 0x13320,
    0x1333C: 0x1333D, 0x13343: 0x13344, 0x13344: 0x13345, 0x13345: 0x13347, 0x1334C: 0x1334D, 0x1334D: 0x1334E,
    0x1334E: 0x1334F, 0x1334F: 0x13350, 0x13355: 0x13356, 0x1335B: 0x1335C, 0x1335C: 0x1335D, 0x1335D: 0x1335E,
    0x1335E: 0x1335F, 0x13361: 0x13362, 0x13372: 0x13375, 0x13373: 0x13376, 0x13374: 0x13377, 0x13375: 0x13378,
    0x13383: 0x13384, 0x13384: 0x13385, 0x13385: 0x13386, 0x133AF: 0x133B1, 0x133B5: 0x133B6, 0x133B7: 0x133B8,
    0x133D4: 0x133D5,
}  # fmt: skip
KEPT_WHERE_FILED = {0x1311C, 0x13128, 0x132E8, 0x1335F}  # paired with both hieroglyphs
# EZGlyph classes 140 signs as combining marks, which text engines draw with zero width.
MARK_TABLES = ("GDEF", "GPOS", "GSUB")
NUMERAL_GLYPHS_START = 0xF8B1  # EZGlyph's 1; + 0x10 per power of ten
HIEROGLYPHIC_UNITS = (0x133FA, 0x13386, 0x13362, 0x131BC)  # 1, 10, 100, 1000; the multiples follow each


def numeral_mappings() -> dict[int, str]:
    return {
        unit + index: f"uni{NUMERAL_GLYPHS_START + 0x10 * power + index:X}"
        for power, unit in enumerate(HIEROGLYPHIC_UNITS)
        for index in range(9)
    }


def move_misfiled_drawings(cmap: dict[int, str], matched: dict[int, tuple[str, str]]) -> None:
    drawings = {hieroglyph: matched[filed][1] for hieroglyph, filed in MISFILED_DRAWINGS.items()}
    for filed in set(MISFILED_DRAWINGS.values()) - KEPT_WHERE_FILED:
        del matched[filed], cmap[filed + TARGET_OFFSET]
    for hieroglyph, glyph_name in drawings.items():
        cmap[hieroglyph + TARGET_OFFSET] = glyph_name
        matched[hieroglyph] = (hieroglyph + TARGET_OFFSET, glyph_name)


def normalized_sign_code(value: str) -> str:
    match = re.fullmatch(r"([A-Z][a-z]?)(\d+)([A-Za-z]*)", value)
    if not match:
        return value.upper()

    prefix, number, suffix = match.groups()
    return f"{prefix}{int(number)}{suffix}".upper()


def sign_parts(value: str) -> tuple[str, int, str] | None:
    match = re.fullmatch(r"([A-Z][a-z]?)(\d+)([A-Za-z]*)", value)
    if not match:
        return None

    prefix, number, suffix = match.groups()
    return prefix.upper(), int(number), suffix.upper()


def read_unikemet_sign_names(path: Path) -> dict[int, list[str]]:
    names_by_codepoint: dict[int, list[str]] = {}

    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("U+"):
            continue

        parts = line.split("\t")
        if len(parts) < 3:
            continue

        codepoint = int(parts[0].split()[0][2:], 16)
        if not SOURCE_START <= codepoint <= SOURCE_END:
            continue

        property_name = parts[1]
        value = parts[2].strip()
        if property_name != "kEH_UniK":
            continue

        candidates = names_by_codepoint.setdefault(codepoint, [])
        candidates.append(value)
        candidates.append(normalized_sign_code(value))

    return names_by_codepoint


def read_unikemet_primary_names(path: Path) -> tuple[dict[int, str], dict[str, int]]:
    primary_by_codepoint: dict[int, str] = {}
    codepoint_by_name: dict[str, int] = {}

    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("U+"):
            continue

        parts = line.split("\t")
        if len(parts) < 3:
            continue

        codepoint = int(parts[0].split()[0][2:], 16)
        if not SOURCE_START <= codepoint <= SOURCE_END:
            continue
        if parts[1] != "kEH_UniK":
            continue

        name = normalized_sign_code(parts[2].strip())
        primary_by_codepoint[codepoint] = name
        codepoint_by_name[name] = codepoint

    return primary_by_codepoint, codepoint_by_name


def read_docx_tray_chunks(path: Path, font: TTFont) -> list[list[tuple[int, str]]]:
    cmap = {}
    for table in font["cmap"].tables:
        cmap.update(table.cmap)

    namespaces = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
    with ZipFile(path) as docx:
        root = ET.fromstring(docx.read("word/document.xml"))

    chunks: list[list[tuple[int, str]]] = []
    current: list[tuple[int, str]] = []

    for paragraph in root.findall(".//w:p", namespaces):
        text = "".join(
            node.text or "" for node in paragraph.findall(".//w:t", namespaces)
        )
        codepoints = [ord(char) for char in text if 0xE000 <= ord(char) <= 0xF8FF]
        if not codepoints:
            continue

        if all(codepoint == TRAY_SEPARATOR for codepoint in codepoints):
            if current:
                chunks.append(current)
                current = []
            continue

        for codepoint in codepoints:
            if codepoint == TRAY_SEPARATOR:
                continue
            current.append((codepoint, cmap.get(codepoint, "")))

    if current:
        chunks.append(current)

    return chunks


def infer_tray_mappings(
    font: TTFont, tray_path: Path, unikemet_path: Path
) -> dict[int, str]:
    primary_by_codepoint, codepoint_by_name = read_unikemet_primary_names(unikemet_path)
    codepoint_by_prefix_number: dict[tuple[str, int], int] = {}
    for codepoint, name in primary_by_codepoint.items():
        parts = sign_parts(name)
        if parts is None:
            continue
        prefix, number, suffix = parts
        if not suffix:
            codepoint_by_prefix_number[(prefix, number)] = codepoint

    tray_mappings: dict[int, str] = {}
    filled_from_placeholders: dict[int, str] = {}

    for chunk in read_docx_tray_chunks(tray_path, font):
        chunk_parts = [sign_parts(normalized_sign_code(name)) for _, name in chunk]
        prefix_counts: dict[str, int] = defaultdict(int)
        for parts in chunk_parts:
            if parts is None:
                continue
            prefix, _, _ = parts
            prefix_counts[prefix] += 1

        if not prefix_counts:
            continue

        chunk_prefix = max(prefix_counts, key=prefix_counts.get)
        if prefix_counts[chunk_prefix] < 2:
            continue

        explicit_positions: list[tuple[int, int]] = []
        for index, ((_, glyph_name), parts) in enumerate(zip(chunk, chunk_parts)):
            if parts is None:
                continue
            prefix, number, suffix = parts
            if prefix != chunk_prefix:
                continue

            codepoint = codepoint_by_name.get(normalized_sign_code(glyph_name))
            if codepoint is not None:
                tray_mappings[codepoint] = glyph_name

            if not suffix:
                explicit_positions.append((index, number))

        explicit_positions.sort()
        for (left_index, left_number), (right_index, right_number) in zip(
            explicit_positions, explicit_positions[1:]
        ):
            if right_number <= left_number + 1:
                continue

            missing_numbers = list(range(left_number + 1, right_number))
            candidate_slots = [
                index
                for index in range(left_index + 1, right_index)
                if chunk_parts[index] is None
                or (
                    chunk_parts[index][0] == chunk_prefix
                    and chunk_parts[index][2]
                )
            ]

            for number, slot_index in zip(missing_numbers, candidate_slots):
                codepoint = codepoint_by_prefix_number.get((chunk_prefix, number))
                if codepoint is None:
                    continue
                glyph_name = chunk[slot_index][1]
                if glyph_name:
                    filled_from_placeholders[codepoint] = glyph_name

        first_index, first_number = explicit_positions[0] if explicit_positions else (-1, 0)
        if first_number > 1:
            leading_slots = [
                index
                for index in range(first_index)
                if chunk_parts[index] is None
            ]
            missing_numbers = list(
                range(max(1, first_number - len(leading_slots)), first_number)
            )
            for number, slot_index in zip(missing_numbers, leading_slots[-len(missing_numbers) :]):
                codepoint = codepoint_by_prefix_number.get((chunk_prefix, number))
                if codepoint is None:
                    continue
                glyph_name = chunk[slot_index][1]
                if glyph_name:
                    filled_from_placeholders[codepoint] = glyph_name

    tray_mappings.update(filled_from_placeholders)
    return tray_mappings


def set_font_names(font: TTFont) -> None:
    name_table = font["name"]
    full_name = f"{FONT_FAMILY} {FONT_SUBFAMILY}"
    unique_id = f"{POSTSCRIPT_NAME}; EZGlyph Hieratic remapped to U+33000"
    names = {
        1: FONT_FAMILY,
        2: FONT_SUBFAMILY,
        3: unique_id,
        4: full_name,
        6: POSTSCRIPT_NAME,
        16: FONT_FAMILY,
        17: FONT_SUBFAMILY,
    }

    for name_id, value in names.items():
        name_table.setName(value, name_id, 1, 0, 0)
        name_table.setName(value, name_id, 3, 1, 0x409)
        name_table.setName(value, name_id, 3, 10, 0x409)

    if "CFF " in font:
        top_dict = font["CFF "].cff.topDictIndex[0]
        top_dict.FamilyName = FONT_FAMILY
        top_dict.FullName = full_name
        top_dict.FontName = POSTSCRIPT_NAME
        top_dict.Weight = FONT_SUBFAMILY


def make_format_12_cmap(mappings: dict[int, str]):
    table = cmap_format_12(12)
    table.platformID = 3
    table.platEncID = 10
    table.language = 0
    table.cmap = mappings
    return table


def read_font_cmap(font: TTFont) -> dict[int, str]:
    cmap: dict[int, str] = {}
    for table in font["cmap"].tables:
        cmap.update(table.cmap)
    return cmap


def add_original_append_mappings(font: TTFont, cmap: dict[int, str]) -> int:
    original_cmap = read_font_cmap(font)
    append_codepoint = ORIGINAL_APPEND_START

    for _, glyph_name in sorted(original_cmap.items()):
        cmap[append_codepoint] = glyph_name
        append_codepoint += 1

    encoded_glyphs = set(original_cmap.values())
    for glyph_name in font.getGlyphOrder():
        if glyph_name == ".notdef" or glyph_name in encoded_glyphs:
            continue
        cmap[append_codepoint] = glyph_name
        append_codepoint += 1

    return append_codepoint - ORIGINAL_APPEND_START


def fix_zero_width_encoded_glyphs(font: TTFont, cmap: dict[int, str]) -> int:
    hmtx = font["hmtx"]
    control_glyphs = {".null", "nonmarkingreturn"}
    encoded_glyphs = {
        glyph_name
        for codepoint, glyph_name in cmap.items()
        if codepoint >= METRIC_FIX_START and glyph_name not in control_glyphs
    }
    positive_widths = [
        hmtx.metrics[glyph_name][0]
        for glyph_name in encoded_glyphs
        if glyph_name in hmtx.metrics and hmtx.metrics[glyph_name][0] > 0
    ]
    if not positive_widths:
        return 0

    replacement_width = int(median(positive_widths))
    fixed_count = 0
    for glyph_name in sorted(encoded_glyphs):
        if glyph_name not in hmtx.metrics:
            continue
        advance_width, left_side_bearing = hmtx.metrics[glyph_name]
        if advance_width != 0:
            continue
        hmtx.metrics[glyph_name] = (replacement_width, left_side_bearing)
        fixed_count += 1

    return fixed_count


def resolve_font_tray_path(value: Path | None) -> Path | None:
    if value is not None:
        if str(value).lower() == "none":
            return None
        return value

    for path in DEFAULT_FONT_TRAY_PATHS:
        if path.exists():
            return path

    return None


def map_font(
    input_path: Path, unikemet_path: Path, output_path: Path, tray_path: Path | None
) -> tuple[dict[int, tuple[str, str]], int]:
    font = TTFont(input_path, lazy=False)
    source_glyphs = {
        glyph_name.upper(): glyph_name
        for glyph_name in font.getGlyphOrder()
        if font["glyf"][glyph_name].numberOfContours
    }
    candidates_by_codepoint = read_unikemet_sign_names(unikemet_path)
    tray_mappings = (
        infer_tray_mappings(font, tray_path, unikemet_path)
        if tray_path is not None
        else RECORDED_TRAY_MAPPINGS
    )

    matched: dict[int, tuple[str, str]] = {}
    cmap: dict[int, str] = {
        0x0000: ".null",
        0x0008: ".null",
        0x0009: "nonmarkingreturn",
        0x000D: "nonmarkingreturn",
        0x001D: ".null",
        0x0020: "space",
    }
    original_append_count = add_original_append_mappings(font, cmap)

    for codepoint, candidates in sorted(candidates_by_codepoint.items()):
        for candidate in candidates:
            glyph_name = source_glyphs.get(candidate.upper())
            if glyph_name is None:
                glyph_name = source_glyphs.get(normalized_sign_code(candidate))
            if glyph_name is None:
                continue

            target = codepoint + TARGET_OFFSET
            cmap[target] = glyph_name
            matched[codepoint] = (target, glyph_name)
            break

        if codepoint in matched:
            continue

        tray_glyph = tray_mappings.get(codepoint)
        if tray_glyph is not None:
            if codepoint in VISUAL_REJECTED_TRAY_MAPPINGS:
                continue
            target = codepoint + TARGET_OFFSET
            cmap[target] = tray_glyph
            matched[codepoint] = (target, tray_glyph)
            continue

    move_misfiled_drawings(cmap, matched)
    # The lotus drawing (M12) keeps the place of 1000.
    for codepoint, glyph_name in {**numeral_mappings(), **DRAWN_ELSEWHERE}.items():
        if codepoint in matched:
            continue
        target = codepoint + TARGET_OFFSET
        cmap[target] = glyph_name
        matched[codepoint] = (target, glyph_name)

    zero_width_fix_count = fix_zero_width_encoded_glyphs(font, cmap)
    font["cmap"].tables = [make_format_12_cmap(cmap)]
    for table in MARK_TABLES:
        del font[table]
    set_font_names(font)
    font.save(output_path)
    return matched, original_append_count, zero_width_fix_count


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Input EZGlyph Hieratic OTF")
    parser.add_argument(
        "output",
        nargs="?",
        type=Path,
        default=Path("fonts/EgyptianHieratic33000.ttf"),
        help="Output mapped font",
    )
    parser.add_argument(
        "--unikemet",
        type=Path,
        default=Path("abc/UCD/Unikemet.txt"),
        help="Unicode Unikemet.txt source",
    )
    parser.add_argument(
        "--font-tray",
        type=Path,
        default=None,
        help="EZGlyph Font Tray DOCX. Use 'none' to disable tray-order mapping.",
    )
    args = parser.parse_args()

    tray_path = resolve_font_tray_path(args.font_tray)
    matched, original_append_count, zero_width_fix_count = map_font(
        args.input, args.unikemet, args.output, tray_path
    )
    if tray_path is None:
        print("Font Tray DOCX not found; used its recorded mappings")
    else:
        print(f"Used Font Tray order: {tray_path}")
    print(f"Mapped {len(matched)} EZGlyph Hieratic glyphs")
    print(
        f"Appended {original_append_count} original glyph entries starting at "
        f"U+{ORIGINAL_APPEND_START:05X}"
    )
    print(f"Fixed {zero_width_fix_count} zero-width encoded glyph metrics")
    print(f"Saved to: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
