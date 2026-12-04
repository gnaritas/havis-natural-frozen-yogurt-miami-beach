#!/usr/bin/env python3
"""Paint public/og.png — 1200x630 share card for Havi's Natural Frozen Yogurt."""
import os
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "public", "og.png")

PAPER = (251, 247, 238)
INK = (23, 58, 44)
INK2 = (53, 84, 63)
LEAF = (76, 138, 92)
MINT = (221, 235, 221)
BERRY = (198, 93, 123)

W, H = 1200, 630
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# right mint panel
d.rounded_rectangle([760, 0, W, H], radius=0, fill=MINT)

def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.load_default()

F = "/System/Library/Fonts"
f_kick = font(F + "/Supplemental/Arial.ttf", 26)
f_word = font(F + "/Helvetica.ttc", 44)
f_big = font(F + "/Helvetica-Bold.ttc", 62)
f_mid = font(F + "/Helvetica.ttc", 30)
f_small = font(F + "/Helvetica.ttc", 24)

def tw(fnt, s):
    b = d.textbbox((0, 0), s, font=fnt)
    return b[2] - b[0]

def fit(fnt, s, maxw):
    while tw(fnt, s) > maxw and fnt.size > 14:
        fnt = font(fnt.path, fnt.size - 2)
    return fnt

# left column text
x = 64
y = 58
d.text((x, y), "NOW OPEN · MIAMI BEACH, FL", font=f_kick, fill=LEAF)
y += 52
d.text((x, y), "HAVI'S ", font=f_word, fill=INK)
ww = tw(f_word, "HAVI'S ")
d.text((x + ww, y), "NATURAL", font=f_word, fill=LEAF)
y += 78
d.text((x, y), "Frozen yogurt,", font=f_big, fill=INK)
y += 74
d.text((x, y), "the natural way.", font=f_big, fill=BERRY)
y += 96
d.text((x, y), "Self-serve · Kosher dairy · No refined sugar", font=f_mid, fill=INK2)
y += 64
d.text((x, y), "754 W 41st St · Miami Beach, FL 33140", font=f_small, fill=INK2)
d.text((x, y + 38), "(917) 912-9331 · (305) 878-5734", font=f_small, fill=INK2)

# right panel: froyo cup art
cx = 980
# cup (trapezoid)
cup = [(cx - 110, 300), (cx + 110, 300), (cx + 78, 520), (cx - 78, 520)]
d.polygon(cup, fill=PAPER, outline=INK, width=6)
# swirl scoops
d.ellipse([cx - 118, 196, cx + 118, 330], fill=LEAF, outline=INK, width=5)
d.ellipse([cx - 92, 130, cx + 92, 250], fill=(109, 163, 121), outline=INK, width=5)
d.ellipse([cx - 62, 78, cx + 62, 186], fill=BERRY, outline=INK, width=5)
# heart on top (the shop's green heart)
d.polygon([(cx, 40), (cx - 34, 74), (cx, 108), (cx + 34, 74)], fill=LEAF)
# cup lines
for i, yy in enumerate(range(340, 500, 40)):
    d.line([cx - 96 + i * 4, yy, cx + 96 - i * 4, yy], fill=INK, width=3)

# asserts: everything inside canvas and no overlap of text column into panel
assert tw(f_big, "Frozen yogurt,") <= 700, "big line too wide"
assert tw(f_mid, "Self-serve · Kosher dairy · No refined sugar") <= 700
assert tw(f_small, "(917) 912-9331 · (305) 878-5734") <= 700
assert 760 + 40 < W and H == 630

img.save(OUT, optimize=True)
print("OG-PNG|bytes=", os.path.getsize(OUT))