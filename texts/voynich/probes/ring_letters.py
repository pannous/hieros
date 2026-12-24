"""f57v ring 2: straighten the ring and cut each of its 17 x 4 signs, so that shapes can be compared
across copies and shown without context (blind look). Sign centres were read by eye from the ticked strips."""
import json
import os
import random
import numpy as np
from PIL import Image, ImageDraw
from ring_gaps import CENTER, SCAN

OUT = "data/ring_letters/"
RADII = np.arange(1015, 845, -0.5)
COLUMNS = 12000
SIGNS = "o l d r1 v x k m f/p L9v t r2 @170 @171 y c @172".split()
HALF_WIDTHS = [50, 60, 50, 60, 60, 65, 65, 100, 95, 90, 75, 60, 85, 125, 55, 60, 60]
CENTRES = [  # one line per copy, clockwise from the ring's start at 10:30
    [10310, 10470, 10640, 10830, 11000, 11200, 11380, 11510, 11690, 11900, 130, 355, 555, 780, 1005, 1190, 1400],
    [1580, 1725, 1905, 2045, 2180, 2375, 2540, 2650, 2835, 3015, 3180, 3340, 3545, 3805, 4030, 4210, 4375],
    [4535, 4665, 4870, 5020, 5155, 5335, 5520, 5620, 5830, 6010, 6200, 6340, 6490, 6685, 6890, 7040, 7210],
    [7350, 7425, 7545, 7690, 7835, 7970, 8140, 8250, 8480, 8685, 8890, 9100, 9285, 9485, 9700, 9825, 9960]]
START_MARK = (10040, 10260)
LINES = "AΑ BΒ CΓ DΔ EΕ FΖ GΙ IΚ LΛ MΜ NΝ OΟ PΠ RΡ SC TΤ UΦ".split()  # Isidore I.iii-iv, Latin + Greek
COMPOUNDS = [12, 5, 9, 13, 11]  # slots shown for the parts question, in this order
JUDGES = 4  # each blind judge sees the signs in another random order


def straight_ring():
    image = np.asarray(Image.open(SCAN).convert("RGB")).astype(float)
    angles = np.linspace(0, 2 * np.pi, COLUMNS, endpoint=False)
    x = CENTER[0] + np.outer(RADII, np.sin(angles))
    y = CENTER[1] - np.outer(RADII, np.cos(angles))
    x0, y0 = x.astype(int), y.astype(int)
    fx, fy = (x - x0)[..., None], (y - y0)[..., None]
    return (image[y0, x0] * (1 - fx) * (1 - fy) + image[y0, x0 + 1] * fx * (1 - fy)
            + image[y0 + 1, x0] * (1 - fx) * fy + image[y0 + 1, x0 + 1] * fx * fy).astype(np.uint8)


def strips(band, count=8):
    width = COLUMNS // count
    for i in range(count):
        strip = Image.fromarray(np.roll(band, -i * width, axis=1)[:, :width + 150])
        draw = ImageDraw.Draw(strip)
        for tick in range(0, width + 150, 50):
            draw.line([(tick, 0), (tick, 14 if tick % 100 == 0 else 7)], fill="red")
            if tick % 100 == 0:
                draw.text((tick + 2, 12), str((i * width + tick) % COLUMNS), fill="red")
        strip.save(f"{OUT}strip{i}.png")


def crop(band, centre, half):
    return Image.fromarray(np.roll(band, half - centre, axis=1)[:, :2 * half])


def sign_table(band, order, names, path):
    """One row per sign, its four copies side by side; two blocks of rows."""
    cell_width, cell_height, label = 270, band.shape[0] + 6, 70
    rows = (len(order) + 1) // 2
    sheet = Image.new("RGB", (2 * (label + 4 * cell_width), rows * cell_height), "white")
    draw = ImageDraw.Draw(sheet)
    for i, slot in enumerate(order):
        left, top = (i // rows) * (label + 4 * cell_width), (i % rows) * cell_height
        draw.text((left + 8, top + 150), names[i], fill="blue", font_size=30)
        for copy, centres in enumerate(CENTRES):
            sheet.paste(crop(band, centres[slot], HALF_WIDTHS[slot]), (left + label + copy * cell_width, top))
    sheet.save(path)


def blind_sheets(band):
    orders = {}
    for judge in range(JUDGES):
        order = list(range(len(SIGNS)))
        random.Random(judge + 100).shuffle(order)
        folder = OUT + f"blind{judge}"
        os.makedirs(folder, exist_ok=True)
        sign_table(band, order, [f"S{i + 1}" for i in range(len(order))], folder + "/signs.png")
        orders[judge] = order
    json.dump(orders, open(OUT + "blind_orders.json", "w"))


def matching_task():
    """Judges pair the shuffled signs with the shuffled lines of the list, one to one."""
    for judge in range(JUDGES):
        lines = LINES[:]
        random.Random(judge + 200).shuffle(lines)
        pairs = "\n".join(f"P{LINES.index(x) * 7 % 17 + 1}: {x[0]} + {x[1]}" for x in lines)
        open(OUT + f"blind{judge}/pairs.txt", "w").write(pairs + "\n")


def compound_sheet(band):
    """The signs that may consist of several characters, enlarged, for the blind question 'which parts?'"""
    os.makedirs(OUT + "parts", exist_ok=True)
    rows = []
    for slot in COMPOUNDS:
        cells = [crop(band, centres[slot], HALF_WIDTHS[slot]) for centres in CENTRES]
        rows.append([c.resize((c.width * 2, c.height * 2), Image.BICUBIC) for c in cells])
    height = rows[0][0].height
    sheet = Image.new("RGB", (4 * 510, len(rows) * (height + 10)), "white")
    for r, cells in enumerate(rows):
        for c, cell in enumerate(cells):
            sheet.paste(cell, (c * 510, r * (height + 10)))
        ImageDraw.Draw(sheet).text((8, r * (height + 10) + 8), f"T{r + 1}", fill="blue", font_size=40)
    sheet.save(OUT + "parts/parts.png")


def start_mark(band):
    grey = band[:, slice(*START_MARK)].astype(float).mean(2)
    low, high = np.percentile(grey, [0.5, 90])
    stretched = np.clip((grey - low) / (high - low), 0, 1) * 255
    Image.fromarray(stretched.astype(np.uint8)).resize((880, 1360), Image.BICUBIC).save(OUT + "start_mark.png")


if __name__ == "__main__":
    ring = straight_ring()
    strips(ring)
    sign_table(ring, range(len(SIGNS)), SIGNS, OUT + "signs_in_order.png")
    blind_sheets(ring)
    matching_task()
    compound_sheet(ring)
    start_mark(ring)
