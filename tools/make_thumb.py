"""Thumbnail text: python make_thumb.py <render.png> <font.ttf> <out.jpg> <line 1> <line 2>"""
import sys
from PIL import Image, ImageDraw, ImageEnhance, ImageFont
src, fnt, out, l1, l2 = sys.argv[1:6]
im = Image.open(src).convert("RGB").resize((1080, 1920))
im = ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(1.12)).enhance(1.15).convert("RGBA")
def line(txt, y, col, width=960):
    s = 300
    while True:
        f = ImageFont.truetype(fnt, s); f.set_variation_by_axes([700]) if "var" in fnt else None
        w = f.getlength(txt)
        if w <= width: break
        s -= 4
    lay = Image.new("RGBA", im.size); d = ImageDraw.Draw(lay)
    d.text((548, y + 12), txt, font=f, fill=(0, 0, 0, 255), anchor="mt", stroke_width=26, stroke_fill=(0, 0, 0, 255))
    d.text((540, y), txt, font=f, fill=col, anchor="mt", stroke_width=20, stroke_fill=(20, 8, 30, 255))
    im.alpha_composite(lay.rotate(3, center=(540, y + s // 2), resample=Image.BICUBIC)); return s
line(l1, 110, (255, 255, 255, 255), 720)
line(l2, 250, (255, 214, 0, 255), 900)
im.convert("RGB").save(out, quality=93)
