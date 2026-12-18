"""Hand-build the 'cherry' character: nora's body/hair geometry, repainted outfit, anime face,
black hair, whipped-cream + cherry hat and a red bow.  Usage: python3 make_cherry.py <engine root> <ref photo>"""
import json, math, os, shutil, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = sys.argv[1]
NAME = "cherry"
SRC = os.path.join(ROOT, "assets", "avatars_classic", "nora")
DST = os.path.join(ROOT, "assets", "avatars_classic", NAME)

SKIN = np.array([236, 212, 198]) / 255.0
WHITE = np.array([228, 228, 234]) / 255.0
PLEAT = np.array([180, 180, 196]) / 255.0
RED = np.array([168, 18, 24]) / 255.0
RED_DK = np.array([110, 8, 12]) / 255.0


def hexc(c):
    return "#%02X%02X%02X" % tuple(int(round(x * 255)) for x in c)


# ---------------------------------------------------------------- outfit painter
def outfit(part, p, n):
    x, y, z = p
    front, back = n[2] < -0.5, n[2] > 0.5
    side, top, bottom = abs(n[0]) > 0.5, n[1] > 0.5, n[1] < -0.5
    if part == "Torso":
        # spaghetti-strap camisole, pleated
        strap = 0.42 < abs(x) < 0.58
        neck = 0.40 + 0.14 * abs(x) if front else 0.62
        if top:
            return WHITE if strap else SKIN
        if (front or back or side) and y > neck:
            if (front or back) and strap:
                return WHITE
            return SKIN
        if bottom:
            return WHITE
        coord = z if side else x
        s = 0.5 + 0.5 * math.cos(coord * 26.0)
        c = WHITE * (1 - 0.55 * s ** 3) + PLEAT * (0.55 * s ** 3)
        if front and abs(y - (neck - 0.06)) < 0.035 and abs(x) < 0.42:      # ruffle trim under the neckline
            c = PLEAT
        return c
    if part in ("Left Leg", "Right Leg"):
        hem = 0.30 + 0.06 * math.sin((x + z) * 18.0)
        if top or y > hem:                                                 # skirt of the dress
            coord = z if side else x
            s = 0.5 + 0.5 * math.cos(coord * 26.0)
            return WHITE * (1 - 0.5 * s ** 3) + PLEAT * (0.5 * s ** 3)
        if bottom or y < -0.80:                                            # red shoes
            return RED_DK if (y < -0.97 or bottom) else RED
        if y < -0.10:                                                      # white leg warmers, ruffled bands
            band = (y + 0.10) % 0.14
            return PLEAT if band < 0.025 or (y > -0.16) else WHITE
        return SKIN
    return SKIN                                                            # arms, hands


def paint_body(av):
    W, H = 2048, 1024
    img = np.zeros((H, W, 3)) + SKIN
    for pn, part in av["parts"].items():
        if part["texture"] != "body.png":
            continue
        V, UV = np.array(part["verts"]), np.array(part["uvs"])
        for f in part["faces"]:
            P, T = V[f], UV[f] * [W, H]
            nrm = np.cross(P[1] - P[0], P[2] - P[0]); ln = np.linalg.norm(nrm)
            if ln < 1e-9:
                continue
            nrm /= ln
            if np.dot(nrm, P.mean(0)) < 0:   # make normals point outward
                nrm = -nrm
            x0, y0 = np.floor(T.min(0) - 2).astype(int); x1, y1 = np.ceil(T.max(0) + 2).astype(int)
            x0, y0, x1, y1 = max(x0, 0), max(y0, 0), min(x1, W - 1), min(y1, H - 1)
            d = (T[1, 1] - T[2, 1]) * (T[0, 0] - T[2, 0]) + (T[2, 0] - T[1, 0]) * (T[0, 1] - T[2, 1])
            if abs(d) < 1e-9:
                continue
            for py in range(y0, y1 + 1):
                for px in range(x0, x1 + 1):
                    cx, cy = px + 0.5, py + 0.5
                    a = ((T[1, 1] - T[2, 1]) * (cx - T[2, 0]) + (T[2, 0] - T[1, 0]) * (cy - T[2, 1])) / d
                    b = ((T[2, 1] - T[0, 1]) * (cx - T[2, 0]) + (T[0, 0] - T[2, 0]) * (cy - T[2, 1])) / d
                    c = 1 - a - b
                    if min(a, b, c) < -0.04:
                        continue
                    bc = np.clip([a, b, c], 0, 1); bc /= bc.sum()
                    img[py, px] = outfit(pn, bc @ P, nrm)
    out = Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8)).convert("RGBA")
    out.save(os.path.join(DST, "body.png"))


# ---------------------------------------------------------------- face
def draw_face():
    S = 4; N = 256 * S
    im = Image.new("RGBA", (N, N), (0, 0, 0, 0))
    blush = Image.new("RGBA", (N, N), (0, 0, 0, 0)); bd = ImageDraw.Draw(blush)
    for cx in (84, 172):
        bd.ellipse([(cx - 22) * S, 120 * S, (cx + 22) * S, 136 * S], fill=(255, 140, 160, 150))
    blush = blush.filter(ImageFilter.GaussianBlur(4 * S))
    im.alpha_composite(blush)
    d = ImageDraw.Draw(im)
    K = (18, 14, 16, 255)
    for cx, out in ((100, -1), (156, 1)):
        d.ellipse([(cx - 18) * S, 72 * S, (cx + 18) * S, 120 * S], fill=K)                         # big eye
        d.ellipse([(cx - 10) * S, 78 * S, (cx + 2) * S, 92 * S], fill=(255, 255, 255, 255))          # shine
        d.ellipse([(cx + 4) * S, 102 * S, (cx + 9) * S, 107 * S], fill=(255, 255, 255, 255))
        d.arc([(cx - 19) * S, 70 * S, (cx + 19) * S, 104 * S], 200, 340, fill=K, width=5 * S)       # lash line
        tip = cx + out * 22
        d.line([((cx + out * 16) * S, 80 * S), (tip * S, 74 * S)], fill=K, width=4 * S)            # flick
    d.arc([118 * S, 134 * S, 138 * S, 146 * S], 20, 160, fill=K, width=3 * S)                       # small smile
    d.chord([126 * S, 140 * S, 138 * S, 152 * S], 0, 180, fill=(235, 90, 110, 255))                # tongue
    im.resize((256, 256), Image.LANCZOS).save(os.path.join(DST, "face.png"))


# ---------------------------------------------------------------- hair -> black
def black_hair(tex):
    p = os.path.join(DST, tex)
    a = np.asarray(Image.open(p).convert("RGBA")).astype(float)
    lum = a[..., :3] @ [0.299, 0.587, 0.114]
    rel = lum / max(lum[a[..., 3] > 10].mean(), 1)
    base = np.array([30, 28, 33])
    rgb = np.clip(base * rel[..., None] ** 1.3, 0, 255)
    Image.fromarray(np.dstack([rgb, a[..., 3]]).astype(np.uint8)).save(p)


# ---------------------------------------------------------------- simple meshes for the hat and bow
class Mesh:
    def __init__(self):
        self.v, self.n, self.uv, self.f = [], [], [], []

    def add(self, verts, norms, uv, faces):
        o = len(self.v)
        self.v += verts; self.n += norms; self.uv += [uv] * len(verts)
        self.f += [[a + o, b + o, c + o] for a, b, c in faces]


def ellipsoid(m, c, r, uv, seg=18, ring=12, M=None):
    verts, norms, faces = [], [], []
    for i in range(ring + 1):
        th = math.pi * i / ring
        for j in range(seg):
            ph = 2 * math.pi * j / seg
            u = np.array([math.sin(th) * math.cos(ph), math.cos(th), math.sin(th) * math.sin(ph)])
            p = u * r; nn = u / np.array(r); nn /= np.linalg.norm(nn)
            if M is not None:
                p, nn = M @ p, M @ nn
            verts.append(list(p + c)); norms.append(list(nn))
    for i in range(ring):
        for j in range(seg):
            a, b = i * seg + j, i * seg + (j + 1) % seg
            faces += [[a, a + seg, b], [b, a + seg, b + seg]]
    m.add(verts, norms, uv, faces)


def torus(m, c, R, r, uv, seg=28, tube=10, swirl=0.0):
    verts, norms, faces = [], [], []
    for j in range(seg):
        ph = 2 * math.pi * j / seg
        rr = r * (1 + 0.18 * math.sin(ph * 6 + swirl))        # piped-cream ridges
        for i in range(tube):
            th = 2 * math.pi * i / tube
            nn = np.array([math.cos(th) * math.cos(ph), math.sin(th), math.cos(th) * math.sin(ph)])
            ctr = np.array([R * math.cos(ph), 0, R * math.sin(ph)])
            verts.append(list(ctr + nn * rr + c)); norms.append(list(nn))
    for j in range(seg):
        for i in range(tube):
            a = j * tube + i; b = j * tube + (i + 1) % tube
            a2 = ((j + 1) % seg) * tube + i; b2 = ((j + 1) % seg) * tube + (i + 1) % tube
            faces += [[a, b, a2], [b, b2, a2]]
    m.add(verts, norms, uv, faces)


def tube_path(m, pts, r, uv, sides=8):
    verts, norms, faces = [], [], []
    pts = [np.array(p, float) for p in pts]
    for k, p in enumerate(pts):
        t = pts[min(k + 1, len(pts) - 1)] - pts[max(k - 1, 0)]; t /= np.linalg.norm(t)
        a = np.cross(t, [0, 0, 1.0]); a /= np.linalg.norm(a); b = np.cross(t, a)
        for s in range(sides):
            ang = 2 * math.pi * s / sides
            nn = a * math.cos(ang) + b * math.sin(ang)
            verts.append(list(p + nn * r)); norms.append(list(nn))
    for k in range(len(pts) - 1):
        for s in range(sides):
            a0, a1 = k * sides + s, k * sides + (s + 1) % sides
            faces += [[a0, a1, a0 + sides], [a1, a1 + sides, a0 + sides]]
    m.add(verts, norms, uv, faces)


def rot_z(deg):
    t = math.radians(deg); c, s = math.cos(t), math.sin(t)
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


def palette_tex(path):
    t = Image.new("RGBA", (64, 64), (250, 248, 244, 255)); d = ImageDraw.Draw(t)
    d.rectangle([22, 0, 42, 63], fill=(200, 20, 35, 255))      # cherry red
    d.rectangle([43, 0, 63, 63], fill=(95, 60, 30, 255))       # stem
    t.save(path)


WHITE_UV, RED_UV, STEM_UV = [0.16, 0.5], [0.5, 0.5], [0.84, 0.5]


def hat():
    m = Mesh()
    base_y = 0.76
    rings = [(0.50, 0.15), (0.40, 0.14), (0.29, 0.12), (0.18, 0.10), (0.08, 0.08)]
    y = base_y
    for k, (R, r) in enumerate(rings):
        torus(m, [0, y, 0], R, r, WHITE_UV, swirl=k * 1.3)
        y += r * 1.35
    ellipsoid(m, np.array([0, base_y + 0.02, 0]), (0.5, 0.12, 0.5), WHITE_UV)   # fill the bottom
    ellipsoid(m, np.array([0, y + 0.02, 0]), (0.1, 0.16, 0.1), WHITE_UV)        # pointed top
    cy = y + 0.22
    ellipsoid(m, np.array([0.0, cy, 0.0]), (0.15, 0.14, 0.15), RED_UV)        # cherry
    tube_path(m, [[0, cy + 0.1, 0], [0.03, cy + 0.25, 0], [0.1, cy + 0.36, 0], [0.2, cy + 0.42, 0]], 0.018, STEM_UV)
    M = rot_z(10)                                                            # slight tilt
    off = np.array([0.08, 0.0, 0.0])
    v = [list(M @ np.array(p) + off) for p in m.v]
    n = [list(M @ np.array(q)) for q in m.n]
    return dict(verts=v, normals=n, uvs=m.uv, faces=m.f)


def bow():
    m = Mesh()
    c = np.array([-0.60, 0.40, -0.34])
    for sgn in (-1, 1):
        M = rot_z(sgn * 25)
        ellipsoid(m, c + np.array([sgn * 0.18, 0.0, 0.0]), (0.19, 0.12, 0.05), RED_UV, M=M)
    ellipsoid(m, c, (0.07, 0.07, 0.07), RED_UV)
    M = np.array([[0, 0, 1], [0, 1, 0], [-1, 0, 0]])        # face outward (-x side)
    v = [list(M @ (np.array(p) - c) + c) for p in m.v]
    n = [list(M @ np.array(q)) for q in m.n]
    return dict(verts=v, normals=n, uvs=m.uv, faces=m.f)


def main():
    if os.path.exists(DST):
        shutil.rmtree(DST)
    shutil.copytree(SRC, DST)
    av = json.load(open(os.path.join(DST, "avatar.json")))
    av["name"] = NAME
    av["parts"]["Head"]["color"] = list(SKIN)
    paint_body(av)
    draw_face()
    for acc in av["accessories"]:
        black_hair(acc["texture"])
    palette_tex(os.path.join(DST, "acc_cherry_parts.png"))
    for i, g in enumerate((hat(), bow())):
        g.update(id=900000001 + i, name=("Whipped Cream Hat", "Red Bow")[i], part="Head",
                 texture="acc_cherry_parts.png", tint=[1.0, 1.0, 1.0])
        av["accessories"].append(g)
    json.dump(av, open(os.path.join(DST, "avatar.json"), "w"))
    spec = dict(name=NAME, role="sweet girl with a whipped-cream hat (hand-built from a photo; not rebuildable "
                "with new_character.py)", height=1.0,
                body_colors={k: hexc(SKIN) for k in ("head", "torso", "left_arm", "right_arm", "left_leg", "right_leg")},
                face="assets/avatars_classic/cherry/face.png", accessories=[], shirt=None, pants=None, hand_built=True)
    json.dump(spec, open(os.path.join(ROOT, "avatars_classic", NAME + ".json"), "w"), indent=2)
    print("built", DST)


main()
