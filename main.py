#!/usr/bin/env python3
"""One Image: The Cat Is Innocent - entry program (program/v1).

Draws, procedurally and deterministically with Pillow only, a cat
sitting perfectly innocent (paws together, wide eyes, halo) beside a
plate holding nothing but a fish skeleton - the single clue.
Writes the image to /output/entry.png (or $MAKEFUN_OUTPUT_DIR).
No network, no randomness, no external assets.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from PIL import Image, ImageDraw

S = 1024
BG = (250, 243, 225)
FLOOR = (238, 214, 175)
CAT = (255, 252, 245)
ORANGE = (240, 145, 55)
DARK = (45, 38, 32)


def draw_cat(d, cx=640, cy=520):
    # tail curled at the side, orange
    d.arc([cx + 120, cy + 180, cx + 330, cy + 330], start=300, end=120,
          fill=ORANGE, width=38)
    # body, sitting upright
    d.ellipse([cx - 170, cy + 40, cx + 170, cy + 300], fill=CAT,
              outline=DARK, width=7)
    d.ellipse([cx - 90, cy + 90, cx + 90, cy + 280], fill=(255, 255, 255))
    # front paws neatly together - the innocent pose
    d.rounded_rectangle([cx - 78, cy + 170, cx - 8, cy + 305], radius=30,
                        fill=CAT, outline=DARK, width=5)
    d.rounded_rectangle([cx + 8, cy + 170, cx + 78, cy + 305], radius=30,
                        fill=CAT, outline=DARK, width=5)
    d.line([cx - 60, cy + 285, cx - 20, cy + 285], fill=DARK, width=4)
    d.line([cx + 20, cy + 285, cx + 60, cy + 285], fill=DARK, width=4)
    # head
    d.ellipse([cx - 175, cy - 230, cx + 175, cy + 80], fill=CAT,
              outline=DARK, width=7)
    # ears
    d.polygon([(cx - 150, cy - 160), (cx - 135, cy - 285), (cx - 45, cy - 205)],
              fill=CAT, outline=DARK)
    d.polygon([(cx + 150, cy - 160), (cx + 135, cy - 285), (cx + 45, cy - 205)],
              fill=CAT, outline=DARK)
    d.polygon([(cx - 128, cy - 185), (cx - 122, cy - 245), (cx - 70, cy - 200)],
              fill=(250, 170, 170))
    d.polygon([(cx + 128, cy - 185), (cx + 122, cy - 245), (cx + 70, cy - 200)],
              fill=(250, 170, 170))
    d.polygon([(cx - 135, cy - 285), (cx - 110, cy - 225), (cx - 70, cy - 245)],
              fill=ORANGE)
    for i in range(3):
        x = cx - 30 + i * 30
        d.line([x, cy - 225, x, cy - 185], fill=ORANGE, width=10)
    # wide, innocent eyes looking straight at the viewer
    for ex in (cx - 78, cx + 78):
        d.ellipse([ex - 34, cy - 105, ex + 34, cy - 25], fill=(255, 255, 255),
                  outline=DARK, width=4)
        d.ellipse([ex - 17, cy - 92, ex + 17, cy - 38], fill=(40, 90, 60))
        d.ellipse([ex - 7, cy - 82, ex + 7, cy - 48], fill=(10, 10, 10))
        d.ellipse([ex - 12, cy - 88, ex - 2, cy - 74], fill=(255, 255, 255))
    # raised brows - a little too innocent
    d.arc([cx - 115, cy - 155, cx - 40, cy - 105], start=200, end=330,
          fill=DARK, width=6)
    d.arc([cx + 40, cy - 155, cx + 115, cy - 105], start=210, end=340,
          fill=DARK, width=6)
    # nose and small mouth
    d.polygon([(cx - 16, cy - 28), (cx + 16, cy - 28), (cx, cy - 8)],
              fill=(235, 120, 130), outline=DARK)
    d.arc([cx - 28, cy - 30, cx, cy + 2], start=20, end=160, fill=DARK, width=4)
    d.arc([cx, cy - 30, cx + 28, cy + 2], start=20, end=160, fill=DARK, width=4)
    # whiskers
    for sgn in (-1, 1):
        for dy in (-18, 0, 18):
            d.line([cx + sgn * 120, cy - 25 + dy, cx + sgn * 235, cy - 40 + dy * 2],
                   fill=DARK, width=4)
    # halo - protesting innocence a bit too hard
    d.ellipse([cx - 95, cy - 345, cx + 95, cy - 300], outline=(245, 190, 40),
              width=10)


def draw_plate(d):
    # one big plate, left of the cat, holding only a fish skeleton.
    # Refined in a second pass: bolder, larger skeleton so the single
    # clue still reads at thumbnail size.
    d.ellipse([30, 688, 452, 912], fill=(235, 240, 245), outline=DARK, width=7)
    d.ellipse([68, 716, 414, 884], outline=(170, 180, 190), width=6)
    # spine
    d.line([118, 800, 348, 800], fill=(70, 80, 92), width=15)
    # skull with a hollow eye
    d.ellipse([92, 758, 168, 842], fill=(220, 228, 235),
              outline=(70, 80, 92), width=7)
    d.ellipse([118, 786, 144, 812], fill=DARK)
    # ribs, thick arcs above and below the spine
    for x in range(185, 325, 28):
        d.arc([x - 10, 752, x + 34, 800], start=0, end=180,
              fill=(70, 80, 92), width=9)
        d.arc([x - 10, 800, x + 34, 848], start=180, end=360,
              fill=(70, 80, 92), width=9)
    # tail fin, picked clean
    d.polygon([(348, 800), (410, 752), (410, 848)], fill=(220, 228, 235),
              outline=(70, 80, 92), width=7)
    d.line([352, 800, 404, 800], fill=(70, 80, 92), width=6)


def render():
    im = Image.new("RGB", (S, S), BG)
    d = ImageDraw.Draw(im, "RGBA")
    d.rectangle([0, 700, S, S], fill=FLOOR)
    d.line([0, 700, S, 700], fill=(210, 180, 140), width=6)
    d.ellipse([300, 790, 980, 960], fill=(178, 62, 62))
    d.ellipse([330, 810, 950, 940], outline=(255, 220, 160), width=8)
    # soft ground shadow anchors the plate on the same floor
    d.ellipse([40, 880, 445, 925], fill=(215, 188, 148))
    draw_plate(d)
    draw_cat(d)
    return im


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if len(sys.argv) > 1:
        out_dir = sys.argv[1]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    render().save(path, format="PNG")
    print("wrote", path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
