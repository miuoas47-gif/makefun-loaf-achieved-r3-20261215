#!/usr/bin/env python3
"""Loaf Achieved: a flour-dusted robot hoists its first lopsided sourdough.

The whole scene is drawn procedurally with PIL: warm kitchen, slipping
robot, flour cloud, and one very proud, very uneven loaf. Deterministic:
a fixed seed means every run produces a byte-identical PNG.
"""

import math
import os
import random

from PIL import Image, ImageDraw, ImageFont

W = H = 1024

# Warm kitchen palette
CREAM = (255, 243, 214)
PEACH = (255, 214, 165)
WALL_LINE = (246, 205, 155)
WOOD = (176, 106, 62)
WOOD_DARK = (140, 78, 44)
WOOD_LIGHT = (205, 140, 86)
TEAL = (63, 165, 160)
TEAL_DARK = (38, 112, 112)
TEAL_LIGHT = (139, 216, 205)
CORAL = (244, 110, 88)
CORAL_DARK = (205, 76, 62)
GOLD = (232, 164, 62)
CRUST = (196, 112, 40)
CRUST_DARK = (150, 76, 28)
CRUMB = (255, 224, 160)
FLOUR = (255, 253, 247)
INK = (58, 40, 34)
PINK = (255, 165, 158)
GREEN = (106, 168, 92)
YELLOW = (255, 201, 71)


def font(size):
    for path in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
    ):
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default(size=size)


def puff(draw, cx, cy, r, fill):
    """A soft cloud made of overlapping circles."""
    for dx, dy, rr in (
        (-0.75, 0.15, 0.62),
        (-0.35, -0.28, 0.78),
        (0.15, -0.38, 0.88),
        (0.62, -0.1, 0.7),
        (0.85, 0.22, 0.52),
        (0.0, 0.28, 0.8),
    ):
        draw.ellipse(
            [cx + (dx - rr) * r, cy + (dy - rr * 0.72) * r,
             cx + (dx + rr) * r, cy + (dy + rr * 0.72) * r],
            fill=fill,
        )


def splodge(draw, cx, cy, r, fill, rng, blobs=7):
    """Irregular flour splat: a cluster of lopsided circles."""
    for _ in range(blobs):
        a = rng.uniform(0, math.tau)
        d = rng.uniform(0, r * 0.75)
        rr = rng.uniform(r * 0.32, r * 0.62)
        x, y = cx + math.cos(a) * d, cy + math.sin(a) * d * 0.7
        draw.ellipse([x - rr, y - rr * 0.72, x + rr, y + rr * 0.72], fill=fill)


def heart(draw, cx, cy, s, fill):
    draw.ellipse([cx - s, cy - s * 0.75, cx - s * 0.05, cy + s * 0.25], fill=fill)
    draw.ellipse([cx + s * 0.05, cy - s * 0.75, cx + s, cy + s * 0.25], fill=fill)
    draw.polygon(
        [(cx - s * 0.92, cy - s * 0.05), (cx + s * 0.92, cy - s * 0.05),
         (cx, cy + s * 1.05)],
        fill=fill,
    )


def sparkle(draw, cx, cy, s, fill):
    draw.polygon(
        [(cx, cy - s), (cx + s * 0.28, cy - s * 0.28), (cx + s, cy),
         (cx + s * 0.28, cy + s * 0.28), (cx, cy + s),
         (cx - s * 0.28, cy + s * 0.28), (cx - s, cy),
         (cx - s * 0.28, cy - s * 0.28)],
        fill=fill,
    )


def thick_line(draw, pts, fill, width):
    draw.line(pts, fill=fill, width=width, joint="curve")
    for x, y in (pts[0], pts[-1]):
        r = width / 2
        draw.ellipse([x - r, y - r, x + r, y + r], fill=fill)


def draw_kitchen(draw, rng):
    # Vertical warm gradient wall
    for y in range(H):
        t = y / H
        draw.line(
            [(0, y), (W, y)],
            fill=tuple(int(CREAM[i] + (PEACH[i] - CREAM[i]) * t) for i in range(3)),
        )
    # Faint wall tiles
    for x in range(0, W + 1, 128):
        draw.line([(x, 0), (x, 760)], fill=WALL_LINE, width=3)
    for y in range(0, 761, 128):
        draw.line([(0, y), (W, y)], fill=WALL_LINE, width=3)

    # Window, top-left, with morning sun
    draw.rounded_rectangle([56, 84, 356, 404], radius=26, fill=(255, 252, 240),
                           outline=WOOD, width=14)
    draw.rectangle([76, 104, 336, 384], fill=(190, 232, 240))
    draw.ellipse([104, 128, 196, 220], fill=YELLOW)
    for a in range(0, 360, 45):
        rad = math.radians(a)
        draw.line(
            [(150 + math.cos(rad) * 58, 174 + math.sin(rad) * 58),
             (150 + math.cos(rad) * 78, 174 + math.sin(rad) * 78)],
            fill=YELLOW, width=9,
        )
    puff(draw, 268, 176, 44, FLOUR)
    puff(draw, 150, 320, 52, (214, 242, 240))
    draw.line([(206, 104), (206, 384)], fill=WOOD, width=12)
    draw.line([(76, 244), (336, 244)], fill=WOOD, width=12)
    # Curtains
    for x0, flip in ((56, 1), (356, -1)):
        for i in range(4):
            draw.polygon(
                [(x0, 84 + i * 6), (x0 + flip * (64 - i * 8), 104 + i * 10),
                 (x0 + flip * (44 - i * 6), 300), (x0, 320)],
                fill=CORAL if i % 2 == 0 else CORAL_DARK,
            )
    # Window-box herbs
    draw.rounded_rectangle([84, 384, 328, 428], radius=12, fill=WOOD)
    for x in range(112, 320, 34):
        for dx, dy in ((-12, -34), (0, -48), (12, -34)):
            draw.line([(x, 390), (x + dx, 390 + dy)], fill=GREEN, width=7)
            draw.ellipse([x + dx - 11, 378 + dy, x + dx + 11, 400 + dy], fill=GREEN)

    # Shelf, top-right, with jars and a plant
    draw.rounded_rectangle([648, 330, 976, 356], radius=10, fill=WOOD)
    draw.polygon([(676, 356), (700, 356), (676, 396)], fill=WOOD_DARK)
    draw.polygon([(948, 356), (924, 356), (948, 396)], fill=WOOD_DARK)
    jar_specs = [(676, 226, 86, 104, CORAL), (782, 196, 96, 134, TEAL),
                 (896, 240, 72, 90, GOLD)]
    for x, y, w, h, lid in jar_specs:
        draw.rounded_rectangle([x, y, x + w, y + h], radius=16,
                               fill=(255, 250, 235), outline=WOOD_LIGHT, width=5)
        draw.rounded_rectangle([x - 4, y - 22, x + w + 4, y + 4], radius=9, fill=lid)
        draw.ellipse([x + w * 0.28, y + h * 0.42, x + w * 0.72, y + h * 0.8],
                     fill=(246, 222, 178))
    # Hanging utensils under the shelf
    for x in (700, 790, 880):
        draw.line([(x, 356), (x, 412)], fill=WOOD_DARK, width=6)
        draw.ellipse([x - 20, 412, x + 20, 462], outline=TEAL_DARK, width=8)

    # Bunting across the top
    pts = []
    for x in range(-20, W + 21, 20):
        pts.append((x, 34 + 46 * math.sin(math.pi * (x + 20) / (W + 40))))
    draw.line(pts, fill=WOOD_DARK, width=5)
    flag_colors = [CORAL, GOLD, TEAL, PINK, GREEN]
    for i, x in enumerate(range(36, W - 40, 92)):
        y = 34 + 46 * math.sin(math.pi * (x + 20) / (W + 40))
        draw.polygon([(x, y), (x + 62, y + 4), (x + 31, y + 66)],
                     fill=flag_colors[i % len(flag_colors)])

    # Floor: warm planks
    draw.rectangle([0, 756, W, H], fill=WOOD_LIGHT)
    for y in range(756, H, 64):
        draw.line([(0, y), (W, y)], fill=WOOD, width=5)
    for i, y in enumerate(range(756, H, 64)):
        for x in range((i % 2) * 180, W, 360):
            draw.line([(x, y), (x, y + 64)], fill=WOOD, width=5)
    draw.rectangle([0, 744, W, 760], fill=WOOD_DARK)
    # Braided rug under the robot
    for rx, ry, col in ((360, 92, CORAL), (308, 74, GOLD), (252, 56, TEAL_LIGHT)):
        draw.ellipse([512 - rx, 872 - ry, 512 + rx, 872 + ry], fill=col)


def draw_loaf(base):
    """The star: a big lopsided sourdough, drawn on its own layer and tilted."""
    layer = Image.new("RGBA", (560, 420), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    # Lopsided body: fat left cheek, droopy right end
    d.ellipse([30, 90, 430, 360], fill=CRUST)
    d.ellipse([300, 140, 535, 345], fill=CRUST)
    d.ellipse([60, 105, 405, 330], fill=GOLD)
    d.ellipse([315, 155, 515, 325], fill=GOLD)
    # Pale belly highlight
    d.ellipse([110, 130, 330, 240], fill=(246, 190, 96))
    # Scoring slashes opening into pale crumb
    for cx, cy, length, tilt in ((170, 185, 130, -24), (285, 165, 140, -18),
                                 (395, 195, 110, -10)):
        rad = math.radians(tilt)
        dx, dy = math.cos(rad) * length / 2, math.sin(rad) * length / 2
        thick_line(d, [(cx - dx, cy - dy), (cx + dx, cy + dy)], CRUMB, 34)
        thick_line(d, [(cx - dx * 0.8, cy - dy * 0.8), (cx + dx * 0.8, cy + dy * 0.8)],
                   FLOUR, 15)
    # Toasted speckles and a dusting of flour on top
    rng = random.Random(7)
    for _ in range(22):
        x, y = rng.uniform(80, 490), rng.uniform(150, 320)
        r = rng.uniform(2, 4.5)
        d.ellipse([x - r, y - r, x + r, y + r], fill=CRUST)
    splodge(d, 230, 128, 66, (255, 248, 230), rng, blobs=9)
    splodge(d, 400, 160, 42, (255, 248, 230), rng, blobs=6)
    # One heroic ear of crust sticking up
    d.polygon([(158, 122), (222, 62), (262, 120)], fill=CRUST)
    d.polygon([(180, 114), (220, 82), (244, 112)], fill=GOLD)
    tilted = layer.rotate(11, resample=Image.BICUBIC, expand=True)
    tilted = tilted.resize((470, int(470 * tilted.height / tilted.width)),
                           Image.LANCZOS)
    base.paste(tilted, (348, 26), tilted)


def draw_robot(draw, rng):
    cx = 470  # robot centre; leaning into the slip

    # Arms first (behind body), both hoisting up-right toward the loaf
    thick_line(draw, [(cx - 118, 560), (cx - 196, 452), (cx - 128, 338)],
               TEAL_DARK, 46)
    thick_line(draw, [(cx + 118, 548), (cx + 232, 452), (cx + 282, 338)],
               TEAL_DARK, 46)
    # Oven mitts gripping the loaf
    for mx, my in ((cx - 124, 330), (cx + 288, 330)):
        draw.ellipse([mx - 52, my - 46, mx + 52, my + 52], fill=CORAL)
        draw.ellipse([mx - 52, my - 46, mx + 52, my + 52], outline=CORAL_DARK, width=7)
        draw.ellipse([mx - 20, my - 66, mx + 34, my - 18], fill=CORAL)
        for i in range(-1, 2):
            draw.arc([mx - 34 + i * 26, my - 30, mx + 2 + i * 26, my + 34],
                     start=300, end=90, fill=CORAL_DARK, width=6)
        splodge(draw, mx, my - 8, 30, FLOUR, rng, blobs=5)

    # Legs: one planted, one skidding out on the flour
    thick_line(draw, [(cx - 62, 724), (cx - 84, 824)], TEAL_DARK, 44)
    thick_line(draw, [(cx + 62, 724), (cx + 196, 800)], TEAL_DARK, 44)
    # Planted shoe
    draw.rounded_rectangle([cx - 152, 818, cx - 28, 868], radius=24, fill=CORAL)
    draw.rectangle([cx - 152, 852, cx - 28, 868], fill=CORAL_DARK)
    # Skidding shoe, toe up
    draw.polygon([(cx + 168, 772), (cx + 296, 742), (cx + 316, 792),
                  (cx + 196, 826)], fill=CORAL)
    draw.polygon([(cx + 196, 812), (cx + 312, 780), (cx + 316, 792),
                  (cx + 196, 826)], fill=CORAL_DARK)
    # Skid marks in the flour
    for i in range(3):
        draw.arc([cx + 120, 812 + i * 16, cx + 330, 880 + i * 16],
                 start=195, end=330, fill=FLOUR, width=9)

    # Body: rounded teal torso with a cream apron
    draw.rounded_rectangle([cx - 150, 512, cx + 150, 756], radius=64,
                           fill=TEAL, outline=TEAL_DARK, width=9)
    draw.rounded_rectangle([cx - 104, 560, cx + 104, 742], radius=44, fill=CREAM)
    draw.line([(cx - 104, 612), (cx + 104, 612)], fill=PINK, width=10)
    heart(draw, cx, 668, 34, CORAL)
    # Apron pocket with a wheat stalk poking out
    draw.rounded_rectangle([cx + 34, 686, cx + 92, 736], radius=12,
                           outline=WOOD_LIGHT, width=6)
    draw.line([(cx + 63, 700), (cx + 78, 640)], fill=GOLD, width=6)
    for i in range(4):
        y = 648 + i * 13
        draw.ellipse([cx + 58, y, cx + 80, y + 16], fill=GOLD)
        draw.ellipse([cx + 74, y, cx + 96, y + 16], fill=YELLOW)
    # Chest dial and buttons
    draw.ellipse([cx - 88, 528, cx - 40, 576], fill=FLOUR, outline=TEAL_DARK, width=6)
    draw.line([(cx - 64, 552), (cx - 48, 536)], fill=CORAL_DARK, width=7)
    for i, col in enumerate((CORAL, GOLD, GREEN)):
        x = cx + 48 + i * 36
        draw.ellipse([x - 12, 540, x + 12, 564], fill=col, outline=TEAL_DARK, width=4)
    # Flour handprints and dust all over the apron
    splodge(draw, cx - 58, 646, 40, FLOUR, rng, blobs=8)
    splodge(draw, cx + 66, 596, 30, FLOUR, rng, blobs=6)
    splodge(draw, cx - 118, 716, 34, FLOUR, rng, blobs=6)

    # Neck and head, tilted with effort and joy
    draw.rectangle([cx - 34, 478, cx + 34, 530], fill=TEAL_DARK)
    hx, hy = cx - 6, 392
    draw.rounded_rectangle([hx - 138, hy - 118, hx + 138, hy + 118], radius=76,
                           fill=TEAL_LIGHT, outline=TEAL_DARK, width=9)
    # Ears / dials
    for ex in (hx - 150, hx + 150):
        draw.ellipse([ex - 26, hy - 30, ex + 26, hy + 30], fill=GOLD,
                     outline=TEAL_DARK, width=6)
        draw.ellipse([ex - 9, hy - 9, ex + 9, hy + 9], fill=CORAL_DARK)
    # Face screen
    draw.rounded_rectangle([hx - 106, hy - 82, hx + 106, hy + 84], radius=58,
                           fill=(44, 62, 74))
    # One huge eye, pupil straining up at the loaf
    draw.ellipse([hx - 66, hy - 66, hx + 30, hy + 42], fill=FLOUR)
    draw.ellipse([hx - 34, hy - 62, hx + 24, hy + 2], fill=INK)
    draw.ellipse([hx - 24, hy - 54, hx - 2, hy - 32], fill=FLOUR)
    draw.ellipse([hx + 2, hy - 26, hx + 14, hy - 14], fill=FLOUR)
    # Raised eyebrow arc
    draw.arc([hx - 78, hy - 104, hx + 42, hy - 30], start=200, end=335,
             fill=INK, width=11)
    # Small second eye, squeezed shut with delight
    draw.arc([hx + 44, hy - 34, hx + 94, hy + 8], start=15, end=165,
             fill=FLOUR, width=10)
    # Open grin with a tongue
    draw.pieslice([hx - 46, hy + 18, hx + 58, hy + 92], start=8, end=172, fill=FLOUR)
    draw.pieslice([hx - 30, hy + 44, hx + 42, hy + 92], start=15, end=165, fill=PINK)
    draw.arc([hx - 46, hy + 18, hx + 58, hy + 92], start=8, end=172,
             fill=INK, width=7)
    # Rosy cheeks, one floury
    draw.ellipse([hx - 100, hy + 26, hx - 56, hy + 58], fill=PINK)
    splodge(draw, hx + 82, hy + 44, 24, FLOUR, rng, blobs=5)
    # Flour cap on top of the head, plus a stray dollop on the antenna
    splodge(draw, hx - 30, hy - 112, 74, FLOUR, rng, blobs=10)
    splodge(draw, hx + 66, hy - 96, 44, FLOUR, rng, blobs=7)
    draw.line([(hx + 96, hy - 104), (hx + 128, hy - 168)], fill=TEAL_DARK, width=10)
    draw.ellipse([hx + 108, hy - 196, hx + 152, hy - 152], fill=CORAL)
    splodge(draw, hx + 130, hy - 182, 20, FLOUR, rng, blobs=4)
    # Sweat / effort drops flying off
    for dx, dy, s in ((-168, -96, 17), (-190, -30, 13), (176, -120, 14)):
        x, y = hx + dx, hy + dy
        draw.polygon([(x, y - s * 1.5), (x - s * 0.8, y + s * 0.5),
                      (x + s * 0.8, y + s * 0.5)], fill=(120, 205, 235))
        draw.ellipse([x - s * 0.8, y, x + s * 0.8, y + s * 1.1],
                     fill=(120, 205, 235))


def draw_chaos(draw, rng):
    # Tipped-over flour sack, bottom-right, still spilling
    draw.polygon([(824, 712), (948, 672), (982, 786), (862, 834)], fill=(226, 196, 150))
    draw.polygon([(824, 712), (948, 672), (962, 714), (844, 756)], fill=(240, 216, 175))
    draw.ellipse([800, 694, 876, 752], fill=FLOUR)
    draw.text((902, 748), "FLOUR", font=font(28), fill=WOOD_DARK, anchor="mm")
    splodge(draw, 796, 820, 62, FLOUR, rng, blobs=10)
    # Flour cloud bursting around the robot's feet (shoes stay visible)
    puff(draw, 252, 884, 62, FLOUR)
    puff(draw, 712, 888, 66, FLOUR)
    puff(draw, 470, 902, 54, (255, 250, 238))
    puff(draw, 150, 842, 42, FLOUR)
    # Airborne flour motes and stray puffs mid-air
    for _ in range(90):
        x, y = rng.uniform(60, 970), rng.uniform(120, 880)
        r = rng.uniform(2.5, 7)
        draw.ellipse([x - r, y - r, x + r, y + r], fill=FLOUR)
    puff(draw, 238, 520, 40, FLOUR)
    puff(draw, 792, 540, 46, FLOUR)
    puff(draw, 700, 428, 34, FLOUR)
    # Steam curls and hearts rising off the loaf
    for x, y in ((520, 118), (632, 96), (736, 122)):
        pts = [(x + 16 * math.sin(t / 9.0), y - t) for t in range(0, 62, 6)]
        thick_line(draw, pts, (168, 198, 204), 11)
    heart(draw, 664, 150, 20, CORAL)
    heart(draw, 884, 196, 16, PINK)
    heart(draw, 452, 120, 14, PINK)
    # Celebration sparkles
    for x, y, s in ((392, 150, 26), (934, 470, 24), (128, 520, 22),
                    (852, 640, 20), (196, 660, 18), (612, 300, 18)):
        sparkle(draw, x, y, s, YELLOW)
    # Motion arcs around the skidding foot
    for i in range(3):
        draw.arc([618 + i * 24, 712 - i * 8, 806 + i * 24, 872],
                 start=300, end=55, fill=CORAL, width=8)


def draw_banner(draw):
    # Ribbon banner along the bottom
    draw.polygon([(96, 916), (168, 916), (150, 958), (168, 1000), (96, 1000),
                  (122, 958)], fill=CORAL_DARK)
    draw.polygon([(928, 916), (856, 916), (874, 958), (856, 1000), (928, 1000),
                  (902, 958)], fill=CORAL_DARK)
    draw.rounded_rectangle([150, 902, 874, 1006], radius=26, fill=CORAL,
                           outline=CORAL_DARK, width=7)
    draw.text((512, 954), "MY FIRST LOAF!", font=font(62), fill=FLOUR, anchor="mm")


def main():
    rng = random.Random(20261215)
    img = Image.new("RGB", (W, H), CREAM)
    draw = ImageDraw.Draw(img)
    draw_kitchen(draw, rng)
    draw_robot(draw, rng)
    draw_loaf(img)
    draw = ImageDraw.Draw(img)
    draw_chaos(draw, rng)
    draw_banner(draw)

    out = "/output/entry.png"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        img.save(out, format="PNG", optimize=True)
    except OSError:
        os.makedirs("output", exist_ok=True)
        img.save(os.path.join("output", "entry.png"), format="PNG", optimize=True)


if __name__ == "__main__":
    main()
