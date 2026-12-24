"""The town photo with the gap, then Cherry drawn in with a marker (missed_the_photo).
python tools/make_town_photo.py <2880x1920 still of the line-up> <font.ttf> <engine>/assets/generated"""
import random, sys
from PIL import Image, ImageDraw, ImageFont
still, font, out = sys.argv[1:4]
im = Image.open(still).convert("RGB").crop((790, 630, 1960, 1410)); K = 2
im = im.resize((im.width * K, im.height * K), Image.LANCZOS)
d = ImageDraw.Draw(im); f = ImageFont.truetype(font, 58 * K); f.set_variation_by_axes([700]) if "var" in font.lower() else None
d.text((im.width / 2, 728 * K), "OUR TOWN  2026", font=f, fill="#ffffff", anchor="mm", stroke_width=5 * K, stroke_fill="#1f2937")
random.seed(5); CX, INK = 652, "#111111"


def line(pts, w=7, col=INK):                 # a wobbly marker stroke through the points
    P = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(2, int(((x1 - x0) ** 2 + (y1 - y0) ** 2) ** .5 / 9))
        P += [(x0 + (x1 - x0) * i / n + random.uniform(-1.3, 1.3), y0 + (y1 - y0) * i / n + random.uniform(-1.3, 1.3)) for i in range(n)]
    P.append(pts[-1]); P = [((CX + x) * K, y * K) for x, y in P]
    d.line(P, fill=col, width=w * K, joint="curve")
    for x, y in P: d.ellipse([x - w * K / 2, y - w * K / 2, x + w * K / 2, y + w * K / 2], fill=col)


def ring(x, y, rx, ry, fill=None, a0=0, a1=360, **k):
    from math import cos, sin, radians as r
    if fill: d.ellipse([(CX + x - rx) * K, (y - ry) * K, (CX + x + rx) * K, (y + ry) * K], fill=fill)
    line([(x + rx * cos(r(a)), y + ry * sin(r(a))) for a in range(a0, a1 + 1, 15)], **k)


def save(n): im.resize((1755, 1170), Image.LANCZOS).save(out + "/town_photo_%d.jpg" % n, quality=93)


save(0)
for y, rx in ((362, 50), (340, 38), (320, 25)): ring(0, y, rx, 14, fill="#ffffff")            # the hat
ring(0, 295, 12, 12, fill="#e11d2e"); line([(2, 284), (14, 266)], 5); save(1)
ring(0, 420, 50, 48, fill="#ffffff")                                                            # head, hair, body, bow
for s in (-1, 1): line([(s * 44, 384), (s * 62, 430), (s * 58, 505), (s * 70, 540)], 13)
line([(0, 470), (0, 500)])
line([(0, 496), (-46, 590), (46, 590), (0, 496)])
line([(-10, 520), (-88, 480)]); line([(10, 520), (80, 545)])
for s in (-1, 1): line([(s * 18, 592), (s * 20, 655), (s * 40, 657)])
d.polygon([((CX + x) * K, y * K) for x, y in ((34, 378), (72, 356), (72, 402), (34, 380), (0, 358), (0, 400))], fill="#e11d2e")
line([(36, 379), (72, 356), (72, 402), (36, 379), (2, 358), (2, 400), (36, 379)], 5); save(2)
for s in (-1, 1): ring(s * 19, 414, 5, 8, fill=INK, w=5)                                         # the smile
ring(0, 432, 25, 18, a0=15, a1=165, w=6); save(3)
line([(-2, 434), (-18, 426), (-36, 430), (-46, 416)], 11); line([(2, 434), (18, 426), (36, 430), (52, 410), (74, 396)], 11); save(4)   # the hand slips
