"""Cherry Clouds channel art: logo (800x800) and banner (2560x1440).
python3 make_brand.py <brand dir with cherry_wave_full/close.png> <fonts dir>"""
import os, random, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

D, FONTS = sys.argv[1], sys.argv[2]
FRED = os.path.join(FONTS, "Fredoka-var.ttf")
SKY_TOP, SKY_BOT = (255, 196, 214), (178, 222, 255)      # cherry pink -> sky blue
RED, DARK = (214, 28, 52), (120, 10, 30)


def font(size, weight=700):
    f = ImageFont.truetype(FRED, size)
    try:
        f.set_variation_by_axes([weight])
    except Exception:
        pass
    return f


def gradient(w, h, top, bot):
    g = Image.new("RGB", (1, h))
    for y in range(h):
        u = y / (h - 1)
        g.putpixel((0, y), tuple(int(top[i] + (bot[i] - top[i]) * u) for i in range(3)))
    return g.resize((w, h)).convert("RGBA")


def cloud(w, h, seed):
    """A soft fluffy cloud: puffs of different sizes on a flat-ish base, blurred edge, shaded underside."""
    rng = random.Random(seed)
    S = 3
    W_, H_ = w * S, h * S
    m = Image.new("L", (W_, H_), 0)
    d = ImageDraw.Draw(m)
    base = H_ * 0.78
    d.ellipse([W_ * 0.06, base - H_ * 0.22, W_ * 0.94, base + H_ * 0.12], fill=255)       # the base
    n = rng.randint(5, 7)
    for i in range(n):
        u = (i + 0.5) / n
        r = H_ * (0.20 + 0.30 * (1 - abs(u - 0.5) * 1.7)) * rng.uniform(0.85, 1.15)   # biggest in the middle
        cx = W_ * (0.12 + 0.76 * u) + rng.uniform(-W_ * 0.03, W_ * 0.03)
        cy = base - r * 0.75
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=255)
    m = m.resize((w, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(max(1, h // 70)))
    c = Image.new("RGBA", (w, h), (255, 255, 255, 0))
    shade = gradient(w, h, (255, 255, 255), (226, 220, 242))
    c.paste(shade, (0, 0), m)
    return c


def cherry_icon(r):
    """A little pair-free cherry with a stem and leaf (decoration)."""
    S = 4
    im = Image.new("RGBA", (r * 4 * S, r * 4 * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    cx, cy = r * 2 * S, r * 2.6 * S
    d.line([(cx, cy - r * S * 0.8), (cx + r * S * 0.5, cy - r * S * 2.2)], fill=(90, 55, 25, 255), width=max(2, r * S // 6))
    d.ellipse([cx + r * S * 0.4, cy - r * S * 2.5, cx + r * S * 1.4, cy - r * S * 2.0], fill=(70, 160, 70, 255))
    d.ellipse([cx - r * S, cy - r * S, cx + r * S, cy + r * S], fill=RED + (255,))
    d.ellipse([cx - r * S * 0.55, cy - r * S * 0.6, cx - r * S * 0.15, cy - r * S * 0.2], fill=(255, 255, 255, 200))
    return im.resize((r * 4, r * 4), Image.LANCZOS)


def text_with_outline(img, xy, text, f, fill, outline, ow, anchor="mm", shadow=True):
    d = ImageDraw.Draw(img)
    if shadow:
        sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).text((xy[0] + ow * 0.6, xy[1] + ow * 0.9), text, font=f, fill=(80, 0, 20, 110), anchor=anchor,
                                stroke_width=ow, stroke_fill=(80, 0, 20, 110))
        img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(ow * 0.6)))
    d.text(xy, text, font=f, fill=fill, anchor=anchor, stroke_width=ow, stroke_fill=outline)


def trim(im):
    return im.crop(im.getbbox())


def soft_glow(im, r, color=(255, 255, 255)):
    a = im.split()[3].filter(ImageFilter.GaussianBlur(r))
    g = Image.new("RGBA", im.size, color + (0,))
    g.putalpha(a.point(lambda v: min(255, int(v * 1.6))))
    return g


# ------------------------------------------------------------------ logo
def logo():
    W = 800
    img = gradient(W, W, SKY_TOP, SKY_BOT)
    for (x, y, w, s) in ((-60, 520, 420, 1), (430, 560, 460, 2), (120, 640, 600, 3), (560, 90, 300, 4), (-40, 120, 260, 5)):
        c = cloud(w, int(w * 0.5), s)
        img.alpha_composite(c, (x, y))
    close = trim(Image.open(os.path.join(D, "cherry_wave_full.png")).convert("RGBA"))
    close = trim(close.crop((0, 0, close.width, int(close.height * 0.52))))  # hat, head, shoulders, waving arm
    k = 640 / close.height
    close = close.resize((int(close.width * k), 640), Image.LANCZOS)
    x, y = (W - close.width) // 2 + 50, W - close.height - 90
    img.alpha_composite(soft_glow(close, 14), (x, y))
    img.alpha_composite(close, (x, y))
    img.alpha_composite(cloud(1000, 300, 33), (-100, W - 175))
    img.convert("RGB").save(os.path.join(D, "cherry_clouds_logo.png"))
    # preview as YouTube shows it (round)
    m = Image.new("L", (W, W), 0)
    ImageDraw.Draw(m).ellipse([0, 0, W - 1, W - 1], fill=255)
    prev = Image.new("RGBA", (W, W), (24, 24, 24, 255))
    prev.paste(img, (0, 0), m)
    prev.convert("RGB").resize((400, 400), Image.LANCZOS).save(os.path.join(D, "logo_round_preview.png"))


# ------------------------------------------------------------------ banner
def banner():
    W, H = 2560, 1440
    SAFE = ((W - 1546) // 2, (H - 423) // 2, (W + 1546) // 2, (H + 423) // 2)     # shows on every device
    img = gradient(W, H, SKY_TOP, SKY_BOT)
    rng = random.Random(7)
    for i in range(26):                                   # clouds everywhere, bigger at the bottom
        w = rng.randint(260, 620)
        x, y = rng.randint(-200, W - 100), rng.randint(-60, H - 120)
        if SAFE[0] - 100 < x + w / 2 < SAFE[2] + 100 and SAFE[1] - 60 < y + w * 0.25 < SAFE[3] + 60:
            continue                                      # keep the centre strip calm behind the text
        img.alpha_composite(cloud(w, int(w * 0.5), 100 + i), (x, y))
    for i in range(18):                                   # floating cherries
        r = rng.randint(10, 22)
        x, y = rng.randint(0, W - 4 * r), rng.randint(0, H - 4 * r)
        if SAFE[0] - 60 < x < SAFE[2] + 60 and SAFE[1] - 60 < y < SAFE[3] + 60:
            continue
        img.alpha_composite(cherry_icon(r).rotate(rng.uniform(-25, 25), resample=Image.BICUBIC), (x, y))
    # a soft cloud bank behind the title
    bank = cloud(1500, 520, 9)
    img.alpha_composite(bank, (SAFE[0] - 40, SAFE[1] - 40))
    # Cherry on the right of the strip, waving (full body would be tiny: use her waist-up close-up)
    close = trim(Image.open(os.path.join(D, "cherry_wave_full.png")).convert("RGBA"))
    close = trim(close.crop((0, 0, close.width, int(close.height * 0.62))))
    k = 440 / close.height
    close = close.resize((int(close.width * k), 440), Image.LANCZOS)
    cx, cy = SAFE[2] - close.width + 30, SAFE[3] - close.height + 40
    img.alpha_composite(soft_glow(close, 16), (cx, cy))
    img.alpha_composite(close, (cx, cy))
    front = cloud(close.width + 300, 200, 21)
    img.alpha_composite(front, (cx - 150, SAFE[3] - 85))
    # title + tagline, left part of the strip
    tx = SAFE[0] + (cx - SAFE[0]) // 2 + 10
    text_with_outline(img, (tx, SAFE[1] + 170), "Cherry Clouds", font(168, 700), (255, 255, 255, 255), RED + (255,), 14)
    text_with_outline(img, (tx, SAFE[1] + 320), "\u201cIn this town...\u201d  stories every week!", font(62, 600),
                      DARK + (255,), (255, 255, 255, 255), 6, shadow=False)
    img.alpha_composite(cherry_icon(26), (tx + 520, SAFE[1] + 20))
    img.convert("RGB").save(os.path.join(D, "cherry_clouds_banner.png"))
    # previews: TV (full), desktop strip, phone strip
    img.convert("RGB").resize((1280, 720)).save(os.path.join(D, "banner_preview_tv.jpg"), quality=88)
    img.crop((0, SAFE[1], W, SAFE[3])).convert("RGB").resize((1280, 212)).save(os.path.join(D, "banner_preview_desktop.jpg"), quality=88)
    img.crop(SAFE).convert("RGB").resize((1030, 282)).save(os.path.join(D, "banner_preview_phone.jpg"), quality=88)


logo()
banner()
print("done")
