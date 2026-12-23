#!/usr/bin/env python3
"""Outcome checks for sound_similarity: known fits stay high, known misfits stay low.
usage: PYTHONPATH=. python3 test_sound_similarity.py"""
from freq_candidates import setup
from sound_similarity import MIN_SIMILARITY, similarity

FITS = [("Šeng", "生", "O"), ("Kian", "見", "O"), ("Kian", "見", "n"), ("ᴵˡ", "浴", "C"), ("HUʳ", "花", "N"), ("ng", "五", "C"), ("Kuan", "灌", "N"),
        ("Šəⁿ", "身", "T"), ("Šəⁿ", "水", "T"), ("Koˡ", "各", "K")]
MISFITS = [("Kian", "干", "O"), ("ᴵˡ", "浴", "O"), ("Kuan", "灌", "C"), ("Kian", "見", "C")]


def main():
    sounds = setup()[1]
    score = lambda sound, c, v: similarity(sound, v, *sounds[c][v])
    failed = [f"{s} {c} {v}: {score(s, c, v):.2f} should fit" for s, c, v in FITS if score(s, c, v) < MIN_SIMILARITY]
    failed += [f"{s} {c} {v}: {score(s, c, v):.2f} should not fit" for s, c, v in MISFITS if score(s, c, v) >= MIN_SIMILARITY]
    print("\n".join(failed) or f"all {len(FITS) + len(MISFITS)} pairs as expected")
    raise SystemExit(bool(failed))


if __name__ == "__main__":
    main()
