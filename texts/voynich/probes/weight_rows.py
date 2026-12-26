"""Do weight systems line up with the inner f57v ring (17.md: numbers by place in the outer ring)? For each system: which
numbers are there, do they stand in order, and how often does the same row, stirred, do as well?"""
import random
import sys

SEED, SHUFFLES = 1, 100_000
AIIN = (32, 30, 10)  # the three readings of aiin kept open in 17.md
# Chinese weight names with their size in the next smaller unit
NAMES = {"銖": 1, "兩": 24, "斤": 16, "鈞": 30, "石": 4, "錢": 10, "分": 10}
ROW = [1, 5, 2, 4, 8, "aiin", 3, 13, 16, 9, 12, 15, 2, 7, 6, 2, 4, 14]
SYSTEMS = {"doubling 1 2 4 8 16 (兩 up to 1 斤; Lot up to 1 Mark)": [1, 2, 4, 8, 16],
           "Lot doubling with the pound, 1 2 4 8 16 32": [1, 2, 4, 8, 16, 32],
           "small to large: 24 銖 = 兩, 16 兩 = 斤, 30 斤 = 鈞, 4 鈞 = 石": [(2, 4), 16, 30, 4],
           "large to small: 4 鈞, 30 斤, 16 兩, 24 銖": [4, 30, 16, (2, 4)],
           "same without the 24": [4, 30, 16],
           "銖 weights 1 2 3 6 12": [1, 2, 3, 6, 12],
           "兩 = 10 錢, 斤 = 16 兩": [10, 16],
           "2 4 8 side by side": [(2, 4, 8)],
           "apothecary 3 scruples, 8 drams, 12 ounces": [3, 8, 12]}


def in_order(row, parts):
    """parts as a subsequence; a pair such as (2, 4) must stand side by side (24 written as two digits)"""
    at = 0
    for part in parts:
        size = len(part) if isinstance(part, tuple) else 1
        want = list(part) if isinstance(part, tuple) else [part]
        at = next((i + size for i in range(at, len(row) - size + 1) if row[i:i + size] == want), None)
        if at is None:
            return False
    return True


def main():
    rng = random.Random(SEED)
    numbers = {x for x in ROW if x != "aiin"}
    print(f"numbers 1-17 in the row: {len(numbers)}; missing {sorted(set(range(1, 18)) - numbers)}")
    for name, parts in SYSTEMS.items():
        flat = [x for p in parts for x in (p if isinstance(p, tuple) else (p,))]
        for aiin in AIIN if any(x in AIIN for x in flat) else AIIN[:1]:
            row = [aiin if x == "aiin" else x for x in ROW]
            missing = [x for x in flat if x not in row]
            order, stirred_order = in_order(row, parts), 0
            stirred = row[:]
            for _ in range(SHUFFLES):
                rng.shuffle(stirred)
                stirred_order += in_order(stirred, parts)
            print(f"{name} [aiin = {aiin}]: missing {missing or 'none'}; in order {'yes' if order else 'no'}, "
                  f"stirred {stirred_order / SHUFFLES:.1%}")

    from homonyms import dialects
    print("\nweight names by dialect")
    for label, sounds in dialects().items():
        print(f"  {label:26}" + "  ".join(f"{name} {sounds.get(name, '–')!s:8}" for name in NAMES))


if __name__ == "__main__":
    sys.exit(main())
