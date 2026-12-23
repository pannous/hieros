"""f57v ring 2: ink darkness and spacing of slots 12-17 and the next quarter's start,
to test whether @172 (slot 17) and the slot-14 join were added later.
The ring is unrolled into a flat band; slot column ranges were read by eye from band ticks."""
import numpy as np
from PIL import Image

SCAN = "data/yale/f57v.jpg"
OUT = "data/yale/ring/"
CENTER, RADII = (1722, 1458), range(1000, 850, -1)  # circle fitted to ring 2
COLUMNS = 6000  # angular samples, about 1 px each at this radius
ROWS = slice(20, 140)
DARKEST_SHARE = 6  # percentile of pixels that counts as the ink core
INK_BELOW_BACKGROUND = 45
SLOTS = ["r", "s13", "s14", "y", "c", "s17", "o", "l", "d"]
QUARTERS = {  # column range per slot, quarters clockwise from 12 o'clock
    1: [(140, 205), (250, 310), (335, 450), (470, 525), (560, 630), (660, 730), (770, 810), (835, 885), (930, 975)],
    2: [(1640, 1700), (1720, 1800), (1840, 1970), (1990, 2040), (2075, 2130), (2150, 2220), (2240, 2290), (2295, 2365), (2400, 2450)],
    3: [(3140, 3185), (3200, 3280), (3280, 3410), (3420, 3470), (3490, 3545), (3570, 3640), (3645, 3690), (3690, 3740), (3745, 3800)],
    4: [(4520, 4570), (4600, 4660), (4680, 4800), (4820, 4870), (4880, 4925), (4950, 5000), (5130, 5170), (5200, 5240), (5290, 5340)],
}


def unrolled_ring():
    image = np.asarray(Image.open(SCAN).convert("L")).astype(float)
    angles = np.linspace(0, 2 * np.pi, COLUMNS, endpoint=False)
    radii = np.array(RADII)
    x = (CENTER[0] + np.outer(radii, np.sin(angles))).astype(int)
    y = (CENTER[1] - np.outer(radii, np.cos(angles))).astype(int)
    return image[y, x]


def ink_core(band, columns):
    region = band[ROWS, slice(*columns)]
    return region[region < np.percentile(region, DARKEST_SHARE)].mean()


def ink_extent(band, columns):
    a, _ = columns
    inked = np.where((band[ROWS, slice(*columns)] < np.median(band) - INK_BELOW_BACKGROUND).any(0))[0]
    return a + inked[0], a + inked[-1]


def report(band):
    for quarter, ranges in QUARTERS.items():
        extents = [ink_extent(band, r) for r in ranges]
        gaps = [b[0] - a[1] for a, b in zip(extents, extents[1:])]
        print(f"Q{quarter} ink core (lower = darker): " + "  ".join(f"{s} {ink_core(band, r):.0f}" for s, r in zip(SLOTS, ranges)))
        print("   gaps: " + "  ".join(f"{a}→{b} {g}" for a, b, g in zip(SLOTS, SLOTS[1:], gaps)))


def montage(band):
    rows = [band[:, QUARTERS[q][0][0]:QUARTERS[q][-1][1]] for q in QUARTERS]
    width = max(r.shape[1] for r in rows)
    sheet = np.full((sum(r.shape[0] for r in rows), width), 255.0)
    top = 0
    for r in rows:
        sheet[top:top + r.shape[0], :r.shape[1]] = r
        top += r.shape[0]
    Image.fromarray(sheet.astype(np.uint8)).save(OUT + "slots12_17_four_quarters.png")


if __name__ == "__main__":
    band = unrolled_ring()
    report(band)
    montage(band)
