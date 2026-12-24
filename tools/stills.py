"""One small picture per shot, to review a whole video in a few minutes on a slow computer.
Run inside the town-story-engine folder:  python stills.py <clip> <out dir> [segs, e.g. 3,8]"""
import importlib.util, json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
ROOT = os.getcwd(); sys.path[:0] = [ROOT] + [os.path.join(ROOT, "bounce", d) for d in ("core", "moves", "camera", "tools")]
import settings, anim
from PIL import Image, ImageDraw
clip, out = os.path.abspath("bounce/clips/" + sys.argv[1]), os.path.abspath(sys.argv[2])
spec = importlib.util.spec_from_file_location("story", clip + "/story.py"); st = importlib.util.module_from_spec(spec); spec.loader.exec_module(st)
segs = [int(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else range(len(st.SEGMENTS))
jobs = []
for i in segs:
    S = st.build(i); d = S.bake(st.FPS); n = len(d["frames"]); o = "%s/%02d" % (out, i); os.makedirs(o, exist_ok=True)
    for f in os.listdir(o):
        if f.endswith(".png"): os.remove(o + "/" + f)
    anim.save(d, o + "/bake.json")
    if os.environ.get("ALLF"): jobs.append((i, o, list(range(1, n + 1, int(os.environ["ALLF"]))))); continue
    c = sorted(c[0] for c in S.cuts) + [S.duration]
    fr = sorted({min(n, max(1, int((a + (b - a) * 0.62) * st.FPS) + 1)) for a, b in zip(c, c[1:]) if b - a > 0.05})
    jobs.append((i, o, fr))
def run(j):
    i, o, fr = j
    r = subprocess.run([settings.blender_exe(), "-b", "--python", "bounce/render/blender_render.py", "--", o + "/bake.json", o,
                        "--res", os.environ.get("RES", "360x640"), "--samples", "2", "--quality", "preview", "--blur", "0"], env=dict(os.environ, STILLS=",".join(map(str, fr))),
                       capture_output=True, text=True)
    print(i, "ok" if "RENDERED" in r.stdout else r.stdout[-800:] + r.stderr[-800:], flush=True)
with ThreadPoolExecutor(3) as ex: list(ex.map(run, jobs))
ims = []
for i, o, fr in jobs:
    for f in fr:
        p = "%s/%04d.png" % (o, f)
        if os.path.exists(p):
            im = Image.open(p).convert("RGB").resize((270, 480)); ImageDraw.Draw(im).text((6, 6), "b%d f%d" % (i, f), fill="yellow", stroke_width=2, stroke_fill="black"); ims.append(im)
for k in range(0, len(ims), 14):
    g = ims[k:k + 14]; W = Image.new("RGB", (7 * 270, 480 * (1 + (len(g) - 1) // 7)))
    for j, im in enumerate(g): W.paste(im, (j % 7 * 270, j // 7 * 480))
    W.save("%s/sheet_%02d.jpg" % (out, k // 14), quality=88)
print(len(ims), "stills")
