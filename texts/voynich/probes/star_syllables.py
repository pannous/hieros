#!/usr/bin/env python3
"""f67v1: do the numbers of stars between the 17 rays follow the syllables of 17 letter names? Every turn and both
directions; chance: star counts dealt again, best placing each time. Star counts read by eye twice (two sessions)."""
import random

STARS = [3, 3, 2, 2, 2, 2, 3, 2, 1, 2, 2, 2, 2, 3, 4, 2, 2]
NAMES = {
    "classical alpha-rho": [2, 2, 2, 2, 3, 2, 2, 2, 3, 2, 2, 1, 1, 1, 3, 1, 1],
    # Isidore's 17 of Cadmus: A B G D E Z I K L M N O P R S T Ph
    "Isidore's 17, epsilon omicron": [2, 2, 2, 2, 3, 2, 3, 2, 2, 1, 1, 3, 1, 1, 2, 1, 1],
    "Isidore's 17, plain e o, jota": [2, 2, 2, 2, 1, 2, 2, 2, 2, 1, 1, 1, 1, 1, 2, 1, 1],
    "Latin a be ce de e ef ...": [1] * 17,
}
DEALS = 20000
SEED = 17


def placings(stars):
    for direction in (1, -1):
        row = stars[::direction]
        for turn in range(len(row)):
            yield row[turn:] + row[:turn], turn, direction


def best(stars, names):
    return max((sum(a == b for a, b in zip(row, names)), turn, direction) for row, turn, direction in placings(stars))


def main():
    print(f"{sum(STARS)} stars in {len(STARS)} gaps")
    for name, syllables in NAMES.items():
        found = best(STARS, syllables)
        dealer = random.Random(SEED)
        hits = sum(best(dealer.sample(STARS, len(STARS)), syllables)[0] >= found[0] for _ in range(DEALS))
        print(f"{name:32} {sum(syllables):3} syllables  best {found[0]:2} of 17 (turn {found[1]}, "
              f"{'clockwise' if found[2] == 1 else 'backwards'})  as good by chance {hits / DEALS:.0%}")


if __name__ == "__main__":
    main()
