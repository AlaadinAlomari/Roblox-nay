"""Write plan.json for new_year_promise.  python3 tools/make_plan_new_year_promise.py <clip dir>
Words are counted from w0. "sizes" + "grow" make giants; "ice" turns the stone effect into blue ice."""
import sys
from plan_lib import *

names = "mom jax grandma theo nora ben lily principal".split()
P = Plan(sys.argv[1], dict({n: n for n in names}, me="cherry"), "driveway")
RED, GOLD, GREEN, PINK, BLUE = "#ef4444", "#facc15", "#22c55e", "#f472b6", "#38bdf8"
UP = {"arms.swing": [150, 150], "arms.raise": [-10, -10]}
beat = P.beat
BIG = 4.0                                  # Mom (and later Cherry) at full size


def tag(who, *steps, z=8.6, color=GOLD, size=0.7, sfx="ui_pop"):
    out = []
    for i, st in enumerate(steps):
        s = dict(text=st[1], over=who, show=st[0], z=z, size=size, color=st[2] if len(st) > 2 else color, sfx=sfx if i or st[0] else "")
        if i + 1 < len(steps):
            s["hide"] = steps[i + 1][0]
        out.append(s)
    return out


def count(*steps, pos=(0, 1, 8.7), size=0.8, color=RED):
    return [dict(text=n, pos=list(pos), show=a, size=size, color=color, sfx="ding", **({"hide": b} if b else {})) for n, a, b in steps]


def boom(kind, x, y, z, t, s=1.0):
    return dict(prop="firework_" + kind, name="fireworks", pos=[x, y, z], show=t, path=[[t, x, y, 0, z, 0, 0.1], [t + 0.25, x, y, 25, z + 0.3, 0, 0.9 * s], [t + 1.1, x, y, 40, z - 0.4, 0, 1.2 * s]])


# ---- hook
beat("In this town, New Year's promises come true. Word for word.",
     [face("jax", "smug"), pose("jax", "arms_crossed", "smug", 0, keep=True), D("jax", "stone", 0.05, dur=0.6, sfx="sparkle"), face("theo", "happy"), D("theo", "vanish", "w5"), face("grandma", "happy"), gasp("grandma", "w8", "shock"), D("grandma", "fly", "w8", h=3.6, dur=0.7)],
     {"jax": [3.9, 0.6, -6], "theo": [0, 0.6, 0], "grandma": [-3.8, 0.4, 6]}, [S(0, ["jax", "theo", "grandma"], "medium", 0)], set_="school_front", ice=["jax"],
     props=[dict(prop="triangle_kid", name="triangle", pos=[0, 0.6, 0], show="w5")], sfx=[["whoosh", 0, 0.7], ["boing", "w5", 0.9], ["whoosh", "w8", 0.7]])
beat("So when my mom promised to be a bigger person, she started growing.",
     [face("mom", "happy"), pose("mom", {"rarm.swing": 160, "rarm.raise": -10}, "happy", 0), D("mom", "grow", "w8", to=1.45, dur=0.3), gasp("mom", "w9", "shock"), D("mom", "grow", "w11", to=2.0, dur=0.3), D("mom", "grow", "w12", to=2.7, dur=0.4),
      face("me", "happy"), gasp("me", "w9", "terror"), D("me", "look", "w11", nod=-24)],
     {"mom": [2.2, 0.8, -8], "me": [-2.6, 1.0, 14]}, [S(0, ["mom", "me"], "medium", 0), S("w8-0.1", ["mom", "me"], "medium", 0, pose_at="w12+0.4", move="hold")],
     signs=[dict(text="I PROMISE", over="mom", show="w4", hide="w8", z=7.4, size=0.6, color=GOLD, sfx="ui_pop")])
beat("And if I can't stop her by midnight, she stays like that forever.",
     [face("mom", "worried"), D("mom", "look", 0, nod=18), face("me", "terror"), D("me", "look", 0, nod=-26), pose("me", UP, "scream", "w4"), face("me", "cry", "w8")],
     {"mom": [0.8, -1.5, -8], "me": [-3.6, 5.0, 10]}, [S(0, ["mom", "me"], "medium", 0), S("w8", "me", "medium", 0)], sizes={"mom": 2.7}, look="dusk",
     signs=[dict(text="FOREVER", over="me", show="w12", z=8.4, size=0.6, color=RED, sfx="ding")], not_shown={"midnight": "the clock comes next"})
# ---- how it works
beat("Here's how it works. On the last day of the year, whatever you promise, you become.",
     [D("nora", "show", "w11-0.05"), face("nora", "happy"), pose("nora", {"rarm.swing": 160, "rarm.raise": -10}, "happy", "w11"), gasp("nora", "w14", "shock")], {"nora": [0, 0.6, 0]},
     [S(0, "prop:town clock", "medium", 0, height="ground"), S("w11-0.05", "nora", "medium", 0)], set_="school_front",
     props=[dict(prop="town_clock_1159", name="town clock", pos=[0.2, -0.6, 0], hide="w11-0.1")],
     signs=[dict(text="DEC 31", pos=[0.2, 0.4, 12.0], show="w6", hide="w11-0.1", size=0.9, color=RED, sfx="ding"), dict(text="I PROMISE", over="nora", show="w12", z=7.6, size=0.6, color=GOLD, sfx="ui_pop")],
     not_shown={"last": "the sign says Dec 31", "year": "the sign says Dec 31"})
beat("Theo promised to get in shape. He's a triangle.",
     [pose("theo", "flex_r", "happy", 0), D("theo", "vanish", "w5")], {"theo": [0, 0.8, 0]}, [S(0, "theo", "medium", 0), S("w6", "prop:triangle", "medium", -10)],
     props=[dict(prop="triangle_kid", name="triangle", pos=[0, 0.8, 0], show="w5", path=[["w5", 0, 0.8, -20, 1.4], ["w5+0.18", 0, 0.8, 0, 0], ["w6", 0, 0.8, -12, 0], ["w7", 0, 0.8, 12, 0], ["w8", 0, 0.8, -12, 0], ["w8+0.4", 0, 0.8, 6, 0]])], sfx=[["boing", "w5", 1.0]])
beat("Grandma promised to lighten up. She's up there.",
     [face("grandma", "happy"), gasp("grandma", "w3", "shock"), D("grandma", "fly", "w3", h=9.0, dur=0.9), face("grandma", "terror", "w5"), D("me", "look", "w3", nod=-26), face("me", "shock", "w3"), D("me", "wave", "w6", face="worried")],
     {"grandma": [1.5, 0.4, -8], "me": [-2.2, 1.2, 14]}, [S(0, ["grandma", "me"], "medium", 0), S("w4", ["grandma", "me"], "medium", 0, pose_at="w7", move="hold", height="ground")], sfx=[["whoosh", "w3", 0.8]])
beat("And Jax promised to be the coolest kid in school. Honestly? Best day ever.",
     [pose("jax", {"arms.swing": [100, 60], "arms.raise": [10, 20], "head.tilt": 8}, "smug", 0, keep=True), D("jax", "stone", "w7", dur=0.7, sfx="sparkle"), D("me", "show", "w10"), pose("me", "hips", "joy", "w10"), D("me", "nod", "w11"), face("me", "joy", "w11")],
     {"jax": [0.9, 0.8, -6], "me": [-2.6, 1.2, 14]}, [S(0, "jax", "medium", 0), S("w10-0.05", ["jax", "me"], "medium", 0)], ice=["jax"])
# ---- too big
beat("But Mom was already as big as our house. Then bigger.",
     [face("mom", "worried"), D("mom", "grow", "w9", to=BIG, dur=0.5, sfx="boing"), gasp("mom", "w9", "terror"), D("me", "look", 0, nod=-26), face("me", "terror")],
     {"mom": [2.0, 0.0, -6], "me": [-6.0, 7.0, 14]}, [S(0, ["mom", "me"], "medium", 0, pose_at="w10", move="hold", height="ground")], sizes={"mom": 2.7}, look="dusk", sfx=[["thud", "w9", 0.9]])
beat("Mom, promise something smaller! She couldn't hear me.",
     [pose("me", UP, "scream", 0), D("me", "hop", "w3"), face("mom", "worried"), D("mom", "look", 0, nod=-8), D("mom", "look", "w4", turn=30), pose("me", {"arms.swing": [0, 0], "arms.raise": [5, 5]}, "sad", "w6")],
     {"mom": [2.0, -4.0, -6], "me": [-1.5, 8.0, 0]}, [S(0, "me", "medium", 0), S("w4", ["mom", "me"], "medium", 0, height="ground", move="hold")], sizes={"mom": BIG}, look="dusk")
beat("To her, I was a dot.", [pose("me", UP, "scream", 0, keep=True), D("me", "look", 0, nod=-30)], {"me": [0, 8.0, 0]}, [S(0, "me", 0.09, 0, height="high", move="hold")], look="dusk",
     signs=[], not_shown={"dot": "she is tiny in the picture"})
# ---- ten minutes
N0 = len(P.beats)
beat("Ten minutes left.", [gasp("me", 0, "terror"), face("me", "terror")], {"me": [0, 1.2, 0]}, [S(0, "me", "medium", 0)], signs=[dict(text="11:50 PM", over="me", show=0, z=8.7, size=0.6, color=RED, sfx="ding")])
beat("I climbed a ladder. Too short.",
     [pose("me", UP, "angry", 0, keep=True), face("me", "scream"), D("me", "look", 0, nod=-24), face("me", "worried", "w4"), face("mom", "worried")],
     {"me": [-5.0, 5.6, 0, -8.2], "mom": [3.0, -3.0, -4]}, [S(0, "me", "medium", 0), S("w4", ["me", "mom"], "medium", 0, height="ground", move="hold")], sizes={"mom": BIG},
     props=[dict(prop="ladder", name="ladder", pos=[-5.0, 6.0, 0])], sfx=[["ui_pop", 0, 0.5], ["ui_pop", 0.25, 0.5], ["ui_pop", 0.5, 0.5], ["boing", "w5", 0.6]])
beat("Then her giant shoe came down. Right over my head.",
     [face("me", "shock"), D("me", "look", 0, nod=-28), pose("me", "cover", "terror", "w5", keep=True)], {"me": [0, 1.4, 0]}, [S(0, "me", "wide", 0, height="ground", move="hold")],
     props=[dict(prop="giant_leg", name="shoe", pos=[0, 0, 16], path=[[0, 0, -2.6, 0, 20], ["w5", 0, -2.6, 0, 12.5], ["w8+0.3", 0, -2.6, 0, 8.2]])], sfx=[["rise", 0, 1.0]])
beat("It stopped. One inch away.",
     [pose("me", "cover", "terror", 0, keep=True), face("me", "terror"), face("me", "shock", "w2"), D("me", "look", "w2", nod=-24)], {"me": [0, 1.4, 0]}, [S(0, "me", "medium", 0, height="ground")],
     props=[dict(prop="giant_leg", name="shoe", pos=[0, -2.6, 7.35], path=[[0, 0, -2.6, 0, 8.2], [0.12, 0, -2.6, 0, 7.35], [5, 0, -2.6, 0, 7.35]])], sfx=[["thud", 0.1, 1.0]])
beat("Then I remembered. I never made my promise.",
     [face("me", "neutral"), gasp("me", "w2", "shock"), pose("me", "hips", "angry", "w5")], {"me": [0, 1.0, 0]}, [S(0, "me", "close", 0, punch="w2")], sfx=[["ding", "w2", 0.9]])
beat("So I closed my eyes, and yelled it.",
     [face("me", "neutral"), pose("me", {"arms.swing": [30, 30], "torso.pitch": 6, "head.nod": 14}, "sleep", 0.1, keep=True), pose("me", UP, "scream", "w5", keep=True)], {"me": [0, 1.0, 0]}, [S(0, "me", "medium", 0)], sfx=[["rise", 0, 0.8]])
beat("This year, I'm going to grow up!", [pose("me", UP, "scream", 0, keep=True), D("me", "grow", "w6", to=1.5, dur=0.3)], {"me": [0, 1.0, 0]}, [S(0, "me", "medium", 0, height="ground", pose_at="w6+0.3")], sfx=[["sparkle", "w6", 0.8]],
     signs=[dict(text="I PROMISE", pos=[0, 1, 11.2], show=0, size=0.6, color=GOLD, sfx="")])
beat("My feet got big. My house got small.",
     [face("me", "shock"), D("me", "look", 0, nod=22), D("me", "grow", "w1", to=2.2, dur=0.4), gasp("me", "w3", "shock"), D("me", "grow", "w5", to=BIG, dur=0.7), face("me", "joy", "w7")],
     {"me": [0, 3.0, 0]}, [S(0, "prop:toes", "medium", 0, move="hold"), S("w4", "me", "medium", 0, pose_at="w7+0.3", move="hold", height="ground")], sizes={"me": 1.5}, props=[dict(prop="triangle_kid", name="toes", pos=[0, 4.4, 0], scale=0.6, show=50)], sfx=[["thud", "w3", 0.8], ["thud", "w7", 0.8]])
FACE = {"mom": [8.6, -3.0, 18], "me": [-8.2, -3.0, -18]}
GI = dict(sizes={"mom": BIG, "me": BIG})
beat("And there she was. Mom.", [face("me", "shock"), face("me", "cry", "w4"), face("mom", "worried"), face("mom", "shock", "w4")], FACE, [S(0, "mom", "medium", 0), S("w4", ["mom", "me"], 0.46, 14, move="hold")], **GI)
beat("Cherry? You got so tall.", [face("mom", "shock"), D("mom", "look", 0, nod=6), face("mom", "love", "w1"), face("me", "joy")], FACE, [S(0, "mom", "close", 12)], **GI)
beat("Mom, please, think small!", [pose("me", UP, "scream", 0), face("me", "cry", "w2"), pose("me", "cover", "cry", "w2"), face("mom", "happy")], FACE, [S(0, "me", "medium", -12)], **GI)
beat("One minute.", [face("mom", "terror"), face("me", "terror"), gasp("me", 0, "terror")], FACE, [S(0, ["mom", "me"], 0.46, 14, move="hold")], signs=[dict(text="11:59", pos=[0.8, -3, 32], show=0, size=2.6, color=RED, sfx="ding")], **GI)
beat("She smiled and said, this year, I'll enjoy the little things.",
     [face("mom", "love"), pose("mom", {"rarm.swing": 160, "rarm.raise": -10}, "love", "w4"), pose("mom", "hips", "joy", "w8")], FACE, [S(0, "mom", "medium", 0), S("w7", "mom", "close", 8)], **GI,
     signs=[dict(text="I PROMISE", pos=[8.6, -3, 31.5], show="w4", hide="w7-0.05", size=2.2, color=GOLD, sfx="ui_pop")])
beat("Oh no. Now she's smaller than my shoe.",
     [face("me", "shock"), D("me", "look", "w2", nod=24), gasp("mom", "w2", "shock"), D("mom", "wave", "w4", face="terror"), D("mom", "hop", "w6")],
     {"me": [3.0, 0.0, 0], "mom": [-2.9, 4.5, 0]}, [S(0, "me", "close", 0), S("w2", dict(x=-1.4, y=5.0), "medium", 0, move="hold")], sizes={"me": BIG, "mom": 0.3}, sfx=[["boing", "w2", 1.0]])
beat("Ten seconds.", [gasp("me", 0, "terror"), face("me", "terror")], {"me": [0, 0, 0]}, [S(0, "me", "close", 0)], sizes={"me": BIG}, signs=[], sfx=[["rise", 0, 0.9], ["ding", 0, 0.9]])
beat("So we yelled it together. This year, don't change a thing!",
     [pose("mom", UP, "scream", "w3", keep=True), pose("me", UP, "scream", "w5", keep=True), face("mom", "angry"), face("me", "angry")],
     {"me": [3.0, 0.0, 0], "mom": [-2.9, 4.5, 0]}, [S(0, dict(x=-2.4, y=4.6), "medium", 0, move="hold"), S("w5", "me", "medium", 0, height="ground"), S("w8", "mom", "medium", 0)], sizes={"me": BIG, "mom": 0.3})
beat("Three. Two. One.", [face("me", "terror"), gasp("me", 0, "terror")], {"me": [0, 0, 0]}, [S(0, "me", 0.5, 0, move="hold")], sizes={"me": BIG}, sfx=[["rise", 0, 1.0]],
     signs=count(("3", 0, "w1"), ("2", "w1", "w2"), ("1", "w2", None), pos=(0, 0.5, 31.0), size=3.0))
beat("Boom. Happy New Year!",
     [face("mom", "shock"), face("me", "shock"), pose("mom", "both_arms_up", "joy", "w1"), pose("me", "both_arms_up", "joy", "w1"), D("mom", "hop", "w1"), D("me", "hop", "w2")],
     {"mom": [1.7, 1.0, -6], "me": [-1.7, 1.0, 6]}, [S(0, ["mom", "me"], 0.34, 0, height="ground", move="hold")],
     props=[boom("gold", 0.4, -8, 15.5, 0.0, 1.5), boom("red", 5.5, -9, 11.5, 0.3, 1.2), boom("blue", -5.0, -9, 12.5, 0.55, 1.3), boom("red", -1.5, -10, 19.0, 0.8, 1.2), boom("blue", 4.0, -10, 18.0, 0.95, 1.2)],
     signs=[dict(text="2027", pos=[0, 1, 8.6], show="w1", size=0.9, color=GOLD, sfx="sparkle")], sfx=[["thud", 0, 1.0], ["thud", 0.3, 0.7], ["thud", 0.55, 0.7], ["thud", 0.8, 0.6]])
beat("Same mom. Same me. Best promise ever.",
     [face("mom", "love"), face("me", "joy"), D("me", "hug", "w4", to="mom", face="joy"), turn("mom", 62, "w4+0.2"), turn("me", -62, "w4+0.2")],
     {"mom": [1.6, 0.8, 10], "me": [-1.6, 0.9, -10]}, [S(0, "mom", "medium", 0), S("w2", "me", "medium", 0), S("w4-0.05", ["mom", "me"], "medium", 0)], contacts=[["mom", "me", 0, "end"]],
     props=[boom("gold", 4.0, -9, 13.5, 0.1, 1.2), boom("blue", -4.0, -9, 14.5, 0.7, 1.2), boom("red", 0.5, -10, 14.5, 1.3, 1.3), boom("gold", -5.0, -9, 11.5, 1.6, 1.0)], sfx=[["sparkle", "w4", 0.7]])
N1 = len(P.beats)
beat("And Jax? He's still chilling.",
     [pose("jax", {"arms.swing": [100, 60], "arms.raise": [10, 20], "head.tilt": 8}, "smug", 0, keep=True), face("me", "neutral"), D("me", "look", "w1", turn=-32), face("me", "joy", "w3")],
     {"jax": [1.6, 0.8, -6], "me": [-2.4, 1.0, 14]}, [S(0, ["jax", "me"], "medium", 0)], statues=["jax"], ice=["jax"])
YOU = {"me": [0, 1.0, 0]}
beat("So comment your promise. But read it twice.", [face("me", "happy"), D("me", "point", "w1", xy=[0, 14], face="happy"), pose("me", "hips", "worried", "w4")], YOU, [S(0, "me", "medium", -8), S("w4", "me", "medium", 8)],
     signs=tag("me", ("w1", "I PROMISE...", GREEN), z=8.5, size=0.5))
beat("Because I heard yours. You said, more time on your phone.",
     [face("me", "smug"), D("me", "point", "w3", xy=[0, 14], face="smug"), D("me", "hold", "w5", item="phone"), face("me", "worried", "w8")], YOU, [S(0, "me", "close", 0), S("w4", "me", "medium", 0)],
     signs=tag("me", ("w6", "MORE PHONE", RED), z=8.5, size=0.5))
beat("Wait. Why are you inside my phone?",
     [D("me", "hold", 0, item="phone", until="w1"), face("me", "shock"), D("me", "look", 0, nod=18), gasp("me", "w1", "terror"), face("me", "scream", "w4")], {"me": [0, 1.0, 0]}, [S(0, "me", "medium", 0), S("w1", "me", "close", 0, move="hold")],
     props=[dict(prop="phone_frame", name="screen", pos=[0, 2.9, 2.05], scale=0.455, show="w1")], sfx=[["rise", 0, 0.9], ["ding", "w1", 0.8]])
for b in P.beats[N0:N1]:
    b.setdefault("look", "night")
P.write()
