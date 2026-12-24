"""Write plan.json for last_in_line.  python3 tools/make_plan_last_in_line.py <clip dir>

Seen from the camera (+y side) the picture's right is -x. Lines face -x (front of the line on the right).
"""
import json, math, sys

clip = sys.argv[1]
script = open(clip + "/script.txt").read().split()
cast = {"me": "cherry", "mom": "mom", "jax": "jax", "grandma": "grandma", "mayor": "mayor", "tess": "tess", "ben": "ben",
        "theo": "theo", "nora": "nora", "zoe": "zoe", "kai": "kai", "lily": "lily", "milo": "milo", "lunchlady": "lunchlady"}
B = []
SF = "school_front"
Q = 50                                     # yaw of people standing in line (toward the front, cheated to camera)


def beat(text, do, place, shots, set_=SF, life=(2, 0), **kw):
    B.append(dict(text=text, set=set_, place=place, do=do, shots=shots, life=list(life), **kw))


def S(at, on, size="medium", az=0, **kw):
    return dict(dict(at=at, on=on, size=size, az=az, world_az=True), **kw)


def D(who, do, at=0, **kw):
    return dict(who=who, do=do, at=at, **kw)


def face(who, f, at=0):
    return D(who, "face", at, face=f)


def pose(who, p, f, at=0, **kw):
    return D(who, "pose", at, pose=p, face=f, **kw)


def clock(t, x, y=-3.6, **kw):
    return dict(prop="town_clock_%d" % t, name="clock", pos=[x, y, 0], **kw)


def portal(x, y=0.5, z=12.5, **kw):
    return dict(prop="sky_portal", name="portal", pos=[x, y, z], **kw)


def gasp(who, at=0, f="shock"):              # like the shock verb, but the feet stay put
    return D(who, "pose", at, pose="hands_on_head", face=f)


def turn(who, yaw, at):
    return D(who, "turn", at, yaw=yaw)


FLAIL = {"arms.swing": [165, 165], "arms.raise": [-40, -40], "legs.raise": [14, 14], "head.nod": -14}
TIE = {"torso.pitch": 48, "head.nod": 12, "arms.swing": [70, 70], "arms.twist": [25, 25]}

# ---- hook: the last kid is already being pulled into the sky on frame 1
beat("In this town, if you're last in line at three o'clock, you're gone. Forever.",
     [D("tess", "fly", 0, h=4.2, dur=0.5), pose("tess", FLAIL, "scream", 0, keep=True),
      D("tess", "fly", "w11", h=15, dur=0.8), D("tess", "hide", "w11+0.45"),
      gasp("theo", 0.15), gasp("nora", "w11"), D("theo", "look", "w12", nod=-25)],
     {"tess": [0, 0.5, 0], "theo": [-4.8, 0.5, -30], "nora": [-9, 0.5, -20]},
     [S(0, "tess", "medium", 20, height="ground", follow=True), S("w8", "prop:clock"),
      S("w11-0.1", ["tess", "theo"], "wide", 15, height="ground"), S("w13", ["theo", "nora"], "medium", 0)],
     props=[clock(300, -15), portal(0, z=15)], sfx=[["whoosh", 0, 0.8], ["ding", "w9", 0.6]])
beat("The sky just sucks you up. Shoes and all.",
     [pose("ben", FLAIL, "scream", "w2", keep=True), face("ben", "terror"), D("ben", "fly", "w3-0.1", h=12.5, dur=0.8), D("ben", "hide", "w3+0.35")],
     {"ben": [0, 0.5, 0]},
     [S(0, "ben", "wide", -20, height="ground", kick="w3"), S("w6-0.12", "prop:shoes", "medium", 15, height="high")],
     props=[portal(0), dict(prop="shoe_pair", name="shoes", pos=[0, 0.5, 0], show="w3",
                            path=[[0, 0, 0.5, 0, 0], ["w8-0.1", 0, 0.5, 0, 0], ["w8+0.35", 0, 0.5, 200, 14]])],
     sfx=[["whoosh", "w8", 0.7]])
beat("It's two fifty-nine right now.", [gasp("kai", 0.1), D("kai", "point", "w2", xy=[2.5, -3], face="scream")],
     {"kai": [-2.6, 0, 10]}, [S(0, ["kai", "prop:clock"], "medium", 0)],
     props=[clock(259, 1.6)])
LINE = {"jax": [-8.4, 0.5, Q], "grandma": [-5, 0.5, Q], "theo": [-1.6, 0.5, Q], "mom": [1.9, 0.5, Q - 25]}
beat("And the last one in line? My mom.",
     [face("mom", "terror"), face("jax", "smug"), pose("mom", "hands_on_head", "terror", "w6"),
      D("mom", "look", 0.2, nod=-20)], LINE,
     [S(0, ["jax", "grandma", "theo", "mom"], "medium", 48), S("w3", ["theo", "mom"], "medium", 10),
      S("w6", "mom", "close", 0, punch="w7")],
     props=[portal(1.9)], sfx=[["rise", "w5", 0.6]])
# ---- one minute earlier: the world
beat("One minute earlier, she was safe.", [face("mom", "happy"), D("mom", "wave", "w3")],
     {"nora": [-3.6, 0.5, Q], "mom": [0, 0.5, 15], "kai": [3.6, 0.5, Q]}, [S(0, "prop:clock"), S("w3-0.05", "mom", "medium", 0)],
     props=[clock(258, 7)])
beat("See, everybody finds a line before three.",
     [D("theo", "run", 0, to=[-3.6, 0.5], stop=True), D("zoe", "run", 0, to=[0, 0.5], stop=True),
      D("milo", "run", 0.1, to=[3.6, 0.5], stop=True), face("theo", "worried"), face("zoe", "scream"),
      face("milo", "shock"),
      turn("theo", 25, "w4"), turn("zoe", 20, "w4"), turn("milo", 25, "w5")],
     {"lily": [-7, 0.5, Q], "theo": [4, 0.8, 90], "zoe": [8, 0.2, 90], "milo": [12, 0.5, 90]},
     [S(0, "theo", "medium", 50, follow=True), S("w4", ["lily", "theo", "zoe", "milo"], "medium", 40)])
beat("The lunch line.", [D("kai", "hold", 0, item="tray"), D("nora", "hold", 0, item="tray"), face("kai", "worried")],
     {"kai": [-1.8, 0.5, 20], "nora": [1.8, 0.5, 20]}, [S(0, ["kai", "nora"], "medium", 0)], set_="cafeteria", life=(0, 1))
beat("The bus line.", [D("zoe", "hop", "w1"), face("zoe", "shock"), face("milo", "worried")],
     {"theo": [-4.2, 1, Q], "zoe": [0, 1, 25], "milo": [4.4, 1, 25]}, [S(0, ["theo", "zoe", "milo"], "medium", 0)],
     bus="w1", life=(0, 0))
beat("Grandma cuts like a ninja.",
     [D("grandma", "jump", "w1-0.25", dx=-6.6, dy=-2.4, height=4.5), face("grandma", "evil"),
      gasp("kai", "w3"), pose("grandma", "arms_crossed", "smug", "w4")],
     {"nora": [-4.2, 0.5, Q], "grandma": [6.4, 3.4, 40], "kai": [5, -1.2, 20]},
     [S(0, ["grandma", "kai"], "wide", 0, height="ground"), S("w3+0.1", ["nora", "grandma", "kai"], "medium", 0)],
     sfx=[["whoosh", "w1-0.1", 0.8]])
beat("The mayor stopped to tie one shoe.",
     [pose("mayor", TIE, "neutral", "w2-0.1", keep=True), D("lily", "walk", 0, to=[-9, 0.5]),
      D("theo", "walk", 0, to=[-5.6, 0.5]), face("mayor", "shock", "w6+0.25")],
     {"lily": [-6.4, 0.5, 90], "theo": [-3, 0.5, 90], "mayor": [1.6, 0.5, 35]},
     [S(0, ["theo", "mayor"], "wide", 30), S("w4", "mayor", "medium", 20)],
     props=[dict(prop="one_shoe", name="shoe", pos=[0.9, 2.0, 0], yaw=30)])
beat("Now we need a new mayor.",
     [D("mayor", "fly", 0, h=12.5, dur=0.6), D("mayor", "hide", 0.36), pose("mayor", FLAIL, "scream", 0, keep=True)],
     {"mayor": [1.6, 0.5, 10]}, [S(0, "mayor", "wide", 0, height="ground"), S("w2+0.05", "prop:shoe", "medium", 15, height="high")],
     props=[portal(1.6), dict(prop="one_shoe", name="shoe", pos=[0.9, 2.0, 0], yaw=30)])
# ---- me
beat("Me? I'm too shy to say, no cutting.",
     [D("me", "wave", 0, face="happy"), pose("me", "cover", "blushing", "w2", keep=True)],
     {"zoe": [-3.8, 0.5, Q], "me": [0, 0.5, 5]}, [S(0, "me", "medium", 0), S("w3", "me", "close", -12)])
beat("So everybody cuts me.",
     [D("kai", "scurry", 0, to=[-4.4, 1.6]), D("milo", "scurry", 0.1, to=[-0.6, 3.0]), face("me", "sad"),
      face("kai", "smug"), face("milo", "smug")],
     {"me": [0, -1.4, 5], "kai": [4.5, 1.6, 90], "milo": [9, 3.0, 90]}, [S(0, "me", "wide", 25)], life=(1, 0))
SPOT = dict(not_shown={"spot": "the gap in the line that Cherry runs into"})
beat("Mom is the only one who saves me a spot.",
     [D("me", "run", "w1", to=[1.9, 1.4], stop=True), D("mom", "wave", 0), face("me", "joy", "w5"),
      D("mom", "hug", "w8", to="me"), turn("me", 20, "w5")],
     {"mom": [-1.8, -0.8, 0], "me": [9, 1.8, 90]},
     [S(0, "mom", "medium", 0), S("w4", "me", "medium", 50, follow=True), S("w7", ["mom", "me"], "medium", 0)], **SPOT)
# ---- Jax
beat("Then Jax showed up.", [D("jax", "walk", 0, to=[-1, 0.5]), face("jax", "evil")],
     {"jax": [3, 0.5, 80]}, [S(0, "jax", "medium", 45, height="ground", follow=True)], sfx=[["rise", 0, 0.5]])
beat("He cut Grandma. He cut the whole school.",
     [D("jax", "run", 0, to=[-13, 3.4]), face("jax", "smug"), gasp("grandma", "w1"), gasp("theo", "w4"),
      gasp("nora", "w5"), gasp("lily", "w6")],
     {"jax": [7.5, 3.4, 90], "grandma": [4, 0, 20], "theo": [0.4, 0, 20], "nora": [-3.2, 0, 20], "lily": [-6.8, 0, 20]},
     [S(0, ["jax", "grandma"], "medium", 40), S("w3", ["theo", "nora", "lily"], "medium", 0)])
beat("And he shoved my mom to the very back.",
     [pose("jax", "hold_forward", "evil", "w1"), D("mom", "backwards", "w2", dist=9, dur=0.75),
      face("mom", "shock", "w2"), D("mom", "fall_back", "w2+0.75"), gasp("me", "w3"),
      D("jax", "sfx", "w2", name="punch_light", gain=0.9)],
     {"jax": [-6.4, 2.8, -60], "mom": [-3.6, 3, 58], "me": [-10.5, -1, -20]},
     [S(0, ["jax", "mom"], "medium", 0), S("w3", "mom", "medium", 30, height="high", pose_at="w7")], life=(0, 0),
     contacts=[["jax", "mom", 0, "w4"]])
beat("Ten seconds.", [gasp("nora", 0.1)], {"nora": [-3, 0, 10]},
     [S(0, ["nora", "prop:clock"], "medium", 0)], props=[clock(259, 1)],
     signs=[dict(text="10", pos=[-3, 0, 7.4], show=0, color="#ef4444", size=1.4)])
beat("I ran and stood behind her, so I'd be last.",
     [D("me", "run", 0, to=[4.4, 2.6], stop=True), turn("me", 10, "w4"), face("me", "scream"), face("mom", "worried"),
      pose("me", "hips", "angry", "w8", keep=True)],
     {"me": [-6, 4.0, -90], "theo": [-4.5, -1, Q], "mom": [0, 0, 20]},
     [S(0, "me", "medium", -50, follow=True), S("w4", ["mom", "me"], "medium", 0)], life=(0, 1))
beat("No, sweetie, she said, and stepped behind me.",
     [D("mom", "walk", "w3", to=[5.4, 1.8]), turn("mom", 10, "w6"), face("mom", "sad"), face("me", "shock", "w5")],
     {"me": [1.8, -1.6, 0], "mom": [-1.8, 2, -20]},
     [S(0, "mom", "close", -10), S("w5", ["me", "mom"], "medium", 0, pose_at="w7+0.3")])
beat("I stepped back. She stepped back.",
     [D("me", "backwards", "w1-0.1", dist=6.8, dur=0.7), D("mom", "backwards", "w4-0.1", dist=6.8, dur=0.7),
      face("me", "angry"), face("mom", "angry", "w3")],
     {"theo": [-6, -1, Q], "mom": [1, 2.4, 80], "me": [-2.4, -1.2, 80]},
     [S(0, "me", "medium", 50, follow=True), S("w3", "mom", "medium", 45, follow=True)])
beat("Five seconds. The sky opened. Her feet left the ground.",
     [face("mom", "worried"), D("mom", "look", "w2", nod=-25), gasp("mom", "w4"),
      D("mom", "fly", "w6", h=2.6, dur=0.8), pose("mom", FLAIL, "terror", "w6", keep=True), gasp("me", "w6")],
     {"me": [-4.4, 0.5, -20], "mom": [0.4, 0.5, 0]},
     [S(0, "mom", "medium", 0), S("w2", "mom", "wide", 10, height="ground"),
      S("w5+0.1", ["mom", "me"], "wide", 0, height="ground")],
     props=[portal(0.4, z=11, show="w4")], life=(0, 0),
     signs=[dict(text="5", pos=[0.4, 0, 7.2], show=0, hide="w2", color="#ef4444", size=1.4)],
     sfx=[["rise", "w2", 0.7], ["whoosh", "w6", 0.6]])
UPL = {"larm.swing": 172, "larm.raise": -8, "head.nod": -22}
beat("I caught her hand. It was pulling us both up.",
     [pose("me", {"arms.swing": [172, 172], "arms.raise": [-14, -14], "head.nod": -20}, "scream", 0, keep=True),
      pose("mom", {"arms.swing": [12, 12], "arms.raise": [16, 16], "head.nod": 22}, "terror", 0, keep=True),
      D("me", "fly", "w6", h=2.4, dur=1.0), D("mom", "fly", "w6", h=8.0, dur=1.0)],
     {"me": [0, 1.0, 0], "mom": [0, 0.2, 0]},
     [S(0, ["mom", "me"], "medium", 25), S("w4", ["mom", "me"], "medium", -20, height="ground")],
     flying={"mom": 5.6}, props=[portal(0, z=16)], life=(0, 0), contacts=[["me", "mom", 0, "end"]],
     sfx=[["whoosh", "w6", 0.6]])
beat("Then I saw it. A line only has a last person if it has an end.",
     [face("me", "shock", "w2"), D("zoe", "look", "w8", turn=20), face("zoe", "worried"),
      gasp("zoe", "w14")],
     {"me": [16, 2.5, 0], "jax": [-8.4, 0, Q], "grandma": [-5, 0, Q], "theo": [-1.6, 0, Q], "zoe": [1.8, 0, 20]},
     [S(0, "me", "close", 0, punch="w2"), S("w4", ["jax", "grandma", "theo", "zoe"], "medium", 42),
      S("w9", ["theo", "zoe"], "wide", 0)],
     signs=[dict(text="THE END", over="zoe", show="w10", color="#ef4444")], life=(0, 0))
beat("Two. I dragged Mom to the front",
     [D("me", "run", 0, to=[-10, 3.0]), D("mom", "run", 0, to=[-6.6, 3.0]), face("me", "angry"), face("mom", "scream"),
      pose("me", {"larm.swing": -60, "larm.raise": 20}, "angry", 0, keep=True)],
     {"me": [6, 3.0, 90], "mom": [9.4, 3.0, 90], "theo": [0, -1, 15], "nora": [-3.6, -1, 15], "grandma": [-7.2, -1, 15]},
     [S(0, ["me", "mom"], "wide", 45, follow=True), S("w4", ["me", "mom"], "medium", 50, follow=True)],
     flying={"mom": 2.2}, life=(0, 0), contacts=[["me", "mom", 0, "end"]],
     signs=[dict(text="2", pos=[-2, -4, 8], show=0, color="#ef4444", size=1.4)])
beat("and grabbed Jax's hand.",
     [pose("me", {"rarm.raise": 62}, "angry", 0, keep=True), pose("jax", {"larm.raise": 62}, "shock", "w1", keep=True),
      D("jax", "sfx", "w1", name="punch_light", gain=0.7)],
     {"me": [1.8, 0.5, -8], "jax": [-1.9, 0.5, 8]}, [S(0, ["me", "jax"], "medium", 0, punch="w1")], life=(0, 0),
     contacts=[["me", "jax", 0, "end"]])
# ---- the circle (everyone faces out, holding hands)
RING = ["me", "jax", "lily", "theo", "nora", "grandma", "milo", "zoe", "kai", "mom"]


def ring(R=5.7, cy=0.0, drop=()):
    out = {}
    for i, n in enumerate(RING):
        th = 90 + i * 36.0                      # +theta goes toward -x = the picture's right
        if n not in drop:
            out[n] = [round(R * math.cos(math.radians(th)), 2), round(cy + R * math.sin(math.radians(th)), 2), round(th - 90, 1)]
    return out


HANDS = {"arms.raise": [60, 60]}
RC = [[RING[i], RING[(i + 1) % 10], 0, "end"] for i in range(10)]


def hold_all(f, drop=()):
    return [pose(n, HANDS, f, 0, keep=True) for n in RING if n not in drop]


beat("One. Our line wasn't a line anymore. It was a circle.", hold_all("shock") + [face("me", "joy", "w7")], ring(),
     [S(0, ["mom", "me", "jax"], "medium", 0), S("w3", ["mom", "me", "jax"], "wide", 20, height="high"),
      S("w8", "prop:ring", "medium", 0, height="top")],
     frames=[dict(name="ring", pos=[0, 0, 0], size=[14, 14, 6])], not_shown={"circle": "the ring of people is the circle"},
     life=(0, 0), contacts=RC, signs=[dict(text="1", pos=[0, 5.0, 7.4], show=0, hide="w3", color="#ef4444", size=1.4)],
     sfx=[["sparkle", "w10", 0.7]])
beat("Nobody moved. Nobody was last.", hold_all("worried") + [D("me", "look", "w2", nod=-15)], ring(),
     [S(0, ["mom", "me", "jax"], "medium", -15, height="ground"), S("w2", "prop:clock", "medium", 0)],
     life=(0, 0), contacts=RC, props=[clock(300, 13)], sfx=[["ding", "w2", 0.7]])
beat("The sky got so confused, it spat everybody back out.",
     [D("tess", "show", "w6-0.6"), D("tess", "drop", "w6", height=11, face="dizzy"), D("ben", "show", "w7-0.6"), D("ben", "drop", "w7", height=11, face="dizzy"),
      D("dex", "show", "w8-0.5"), D("dex", "drop", "w8+0.1", height=11, face="dizzy")],
     {"tess": [-4.2, -0.8, 0], "ben": [0, 0.8, 0], "dex": [4.2, -0.8, 0]},
     [S(0, "prop:portal", "wide", 0, height="ground"), S("w5+0.1", ["tess", "ben", "dex"], "medium", 0, height="high", pose_at="w9+0.3")],
     life=(0, 0), props=[dict(portal(0, z=13), path=[[0, 0, 0.5, 0, 13], ["w5", 0, 0.5, 900, 13], ["w9", 0, 0.5, 1200, 14]])],
     sfx=[["boing", "w5", 0.7]])
beat("Even the mayor. Still tying his shoe.",
     [pose("mayor", TIE, "neutral", 0, keep=True), D("mayor", "fly", 0.05, h=0, dur=0.55),
      D("mayor", "sfx", "w2", name="thud", gain=0.8), D("mayor", "loop", "w3", kind="scrub")],
     {"mayor": [0, 0.5, 25]}, [S(0, "mayor", "wide", 0, height="ground", pose_at=0.6, kick="w2"), S("w3", "mayor", "medium", 15)],
     flying={"mayor": 14}, props=[dict(prop="one_shoe", name="shoe", pos=[-0.9, 2.2, 0], yaw=30)])
beat("But Jax hates circles.", hold_all("happy", ("jax",)) + [pose("jax", HANDS, "angry", 0, keep=True)], ring(),
     [S(0, ["me", "jax"], "medium", 20), S("w2", "jax", "close", 36)], life=(0, 0), contacts=RC)
beat("He let go, jumped out, and yelled, I'm first!",
     [pose("jax", {"arms.raise": [4, 4]}, "angry", "w1"), D("jax", "jump", "w3-0.1", dx=-3.5, dy=3.5, height=3),
      pose("jax", "both_arms_up", "joy", "w7", keep=True)] + hold_all("happy", ("jax",)), ring(),
     [S(0, ["me", "jax"], "wide", 25), S("w5+0.1", "jax", "medium", 36, height="ground", punch="w8")],
     life=(0, 0), contacts=RC)
beat("And he was. First in a line of one.",
     [pose("jax", "hips", "smug", 0, keep=True), D("jax", "look", "w7", turn=50), face("jax", "worried", "w8")],
     {"jax": [0, 0.5, 0]}, [S(0, "jax", "medium", 0), S("w3", "jax", "wide", 0), S("w7", "jax", "close", 0)], life=(0, 0),
     signs=[dict(text="1st", over="jax", show="w3", hide="w7-0.02", z=7.4)])
beat("Guess who's also last.",
     [face("jax", "shock"), D("jax", "look", 0, nod=-25), pose("jax", FLAIL, "scream", "w3-0.05", keep=True),
      D("jax", "fly", "w3", h=12.5, dur=0.8), D("jax", "hide", "w3+0.45")],
     {"jax": [0, 0.5, 0]}, [S(0, "jax", "medium", 0), S("w2", "jax", "wide", 15, height="ground", kick="w3"),
                            S("w3+0.55", "prop:shoes", "medium", 10, height="high")],
     life=(0, 0), props=[portal(0), dict(prop="shoe_pair", name="shoes", pos=[0, 0.5, 0], show="w3",
                                        path=[[0, 0, 0.5, 0, 0], ["w3+0.95", 0, 0.5, 0, 0], ["w3+1.35", 0, 0.5, 200, 14]])],
     sfx=[["whoosh", "w3", 0.9], ["ui_pop", "w3+0.95", 0.6]])
cast["dex"] = "dex"


for k in range(17, 29):                     # the countdown plays under a sunset sky; day comes back with everybody
    B[k]["look"] = "dusk"

words = [w for b in B for w in b["text"].split()]
assert words == script, [(i, a, b) for i, (a, b) in enumerate(zip(words, script)) if a != b][:3]
json.dump({"cast": cast, "belly": False, "beats": B}, open(clip + "/plan.json", "w"), indent=1)
print(len(B), "beats written")
