"""The inner f57v ring as a private onomancy table? Each known sphere row cut to Isidore's 17 letters (v read as u),
laid on the outer ring unshifted and shifted (Isidore's line before); prints which ring places share a number in the
sphere beside the places that share a sign in the inner ring (3 12 15 = l, 4 16 = r). Read by eye."""
from collections import defaultdict

from sixteen_spheres import LETTERS, SPHERES

ISIDORE = "abcdefgilmnoprstv"
INNER_SHARED = [{3, 12, 15}, {4, 16}]
SHIFTS = {"unshifted": 0, "shifted": 1}


def shared_places(numbers):
    groups = defaultdict(set)
    for place, number in enumerate(numbers, 1):
        if number != "?":
            groups[number].add(place)
    return sorted((g for g in groups.values() if len(g) > 1), key=min)


for name, row in SPHERES.items():
    value = dict(zip(LETTERS, row.split()))
    for shift_name, shift in SHIFTS.items():
        numbers = [value[ISIDORE[(place - shift) % 17]] for place in range(17)]
        groups = shared_places(numbers)
        hits = [g for g in INNER_SHARED if any(g <= h for h in groups)]
        print(f"{name:28} {shift_name:9} {' '.join(map(str, numbers)):55} shared {groups}  inner groups kept: {hits}")
