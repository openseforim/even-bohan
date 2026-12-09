"""Crops of a page for reading: py -3.13 crop.py p017 [strips] [scale]  -> pilot/p017_s1.png ...; 'whole' makes a small view."""
import sys
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
PAGES = HERE.parents[1] / "pages"
stem = sys.argv[1]
im = Image.open(PAGES / f"{stem}.png")
if len(sys.argv) > 2 and sys.argv[2] == "whole":
    w = 800
    im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(HERE / f"{stem}_whole.png")
    print(im.size)
    sys.exit()
n = int(sys.argv[2]) if len(sys.argv) > 2 else 5
scale = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
top = float(sys.argv[4]) if len(sys.argv) > 4 else 0.05
bot = float(sys.argv[5]) if len(sys.argv) > 5 else 0.97
y0, y1 = int(im.height * top), int(im.height * bot)
h = (y1 - y0) / n
for k in range(n):
    a = max(0, int(y0 + k * h - 25))
    b = min(im.height, int(y0 + (k + 1) * h + 25))
    c = im.crop((0, a, im.width, b))
    if scale != 1.0:
        c = c.resize((round(c.width * scale), round(c.height * scale)), Image.LANCZOS)
    c.save(HERE / f"{stem}_s{k + 1}.png")
print(im.size, n, "strips")
