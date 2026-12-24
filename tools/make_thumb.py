"""Thumbnail text: python make_thumb.py <render.png> <font.ttf> <out.jpg> <line 1> <line 2> [crop: left,top,right,bottom as 0-1] [text top in px, 110]"""
import sys
from PIL import Image, ImageDraw, ImageEnhance, ImageFont
src, fnt, out, l1, l2 = sys.argv[1:6]
im = Image.open(src).convert("RGB")
if len(sys.argv) > 6:
    c = [float(v) for v in sys.argv[6].split(",")]
    im = im.crop((int(c[0] * im.width), int(c[1] * im.height), int(c[2] * im.width), int(c[3] * im.height)))
im = im.resize((1080, 1920), Image.LANCZOS)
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
    im.alpha_composite(lay.rotate(3, center=(540, y + s // 2), resample=Image.BICUBIC)); return y + f.getbbox(txt, anchor="mt")[3]
y2 = line(l1, int(sys.argv[7]) if len(sys.argv) > 7 else 110, (255, 255, 255, 255), 720)
line(l2, y2 + 30, (255, 214, 0, 255), 900)
im.convert("RGB").save(out, quality=93)
