"""Write plan.json for hat_picks_job.  python3 tools/make_plan_hat_picks_job.py <clip dir>
Words are counted from w0 here. Hats are worn with "wear"; "bare" is Cherry without her hat."""
import sys
from plan_lib import *

names = "mom jax grandma theo nora kai lily ben principal".split()
P = Plan(sys.argv[1], dict({n: n for n in names}, me="cherry", bare="cherry_nohat"), "park")
TOWN, HOME = "park", "home_kitchen"
RED, GOLD, GREEN, PINK = "#ef4444", "#facc15", "#22c55e", "#f472b6"
UP = {"arms.swing": [150, 150], "arms.raise": [-10, -10]}
FWD = {"arms.swing": [92, 92], "arms.raise": [-6, -6]}
PULL = {"arms.swing": [128, 128], "arms.raise": [-8, -8], "torso.pitch": -14}
beat = P.beat
VH = "hat_villain"


def hat(kind, on=None, off=None, **kw):
    w = dict(kind=kind, **kw)
    if on is not None: w["on"] = on
    if off is not None: w["off"] = off
    return w


KID = hat("cherry_hat", scale=1.45)


def tag(who, *steps, z=8.6, color=GOLD, size=0.7, sfx="ui_pop"):
    out = []
    for i, st in enumerate(steps):
        s = dict(text=st[1], over=who, show=st[0], z=z, size=size, color=st[2] if len(st) > 2 else color, sfx=sfx if i or st[0] else "")
        if i + 1 < len(steps):
            s["hide"] = steps[i + 1][0]
        out.append(s)
    return out


def falling(kind, x, y, t0, t1, z0=17, z1=0.1, name="hats", spin=140, **kw):
    return dict(prop=kind, name=name, pos=[x, y, z1], path=[[t0, x, y, -spin, z0], [t1, x, y, 0, z1]], **kw)


def rain(t0, *ends):
    e = lambda i: ends[i % len(ends)]
    return [falling("hat_pirate", 4.9, 0.8, t0, e(0), z0=13), falling("hat_king", -5.0, 0.4, t0, e(1), z0=15), falling("hat_chef", 1.5, -2.6, t0, e(2), z0=17),
            falling("hat_chicken", -1.7, -2.4, t0, e(1), z0=12), falling("hat_king", 7.0, -1.6, t0, e(2), z0=17)]


# ---- hook
beat("In this town, a hat picks your job. Forever.",
     [D("theo", "look", 0, nod=-24), face("theo", "shock"), D("principal", "look", 0, nod=-24), face("principal", "shock"), D("grandma", "look", 0, nod=-24), face("grandma", "shock"),
      gasp("principal", 0.25), face("theo", "joy", "w5"), pose("theo", "hips", "joy", "w5"), pose("principal", UP, "scream", "w6"), pose("grandma", "flex_r", "angry", "w8")],
     {"grandma": [3.6, 0.6, -6], "principal": [0, 0.9, 0], "theo": [-3.6, 0.6, 6]}, [S(0, ["grandma", "principal", "theo"], "medium", 0)],
     wear={"principal": hat("hat_chicken", 0.3), "theo": hat("hat_chef", "w5-0.1"), "grandma": hat("hat_pirate", "w8-0.1")},
     sfx=[["whoosh", 0, 0.8], ["boing", 0.3, 0.8], ["boing", "w5-0.1", 0.7], ["boing", "w8-0.1", 0.8]])
beat("Today, one turned my mom into a villain.",
     [face("mom", "happy"), gasp("mom", "w1", "shock"), pose("mom", "hips", "evil", "w4", keep=True), face("mom", "evil", "w4"), face("me", "happy"), gasp("me", "w4", "terror")],
     {"mom": [1.6, 1.2, -5], "me": [-2.0, 0.2, 10]}, [S(0, ["mom", "me"], "medium", 0), S("w5", "mom", "medium", 8, height="ground")],
     wear={"mom": hat(VH, "w1")}, sfx=[["thud", "w1", 0.9], ["rise", "w3", 0.7]])
beat("And if I can't get it off by sunset, she forgets I'm her kid.",
     [pose("me", dict(PULL), "angry", 0, keep=True), face("me", "scream"), face("mom", "evil"), pose("mom", "arms_crossed", "evil", 0, keep=True), face("me", "cry", "w9"), turn("me", 0, "w9"), pose("me", {"arms.swing": [0, 0], "arms.raise": [5, 5], "torso.pitch": 0, "head.nod": 8}, "cry", "w9", keep=True)],
     {"mom": [1.0, 0.8, -10], "me": [-2.0, 0.9, -70]}, [S(0, ["mom", "me"], "medium", 0), S("w9", "me", "medium", 0)],
     wear={"mom": hat(VH)}, contacts=[["mom", "me", 0, "end"]], look="dusk", signs=tag("me", ("w9", "HER KID", GREEN), ("w12", "WHO?", RED), z=8.4, size=0.5), not_shown={"get": "she pulls the hat"})
# ---- how it works
beat("Here's how it works. At noon, hats fall from the sky.",
     [D(n, "look", 0, nod=-26) for n in ("ben", "nora", "lily")] + [face("ben", "shock"), face("nora", "shock"), face("lily", "worried"), pose("lily", "cover", "terror", "w8"), pose("ben", UP, "joy", "w7")],
     {"ben": [3.0, -0.8, 0], "nora": [0, -1.0, 0], "lily": [-3.4, -0.6, 0]}, [S(0, "prop:town clock", "medium", 0, height="ground"), S("w6", ["ben", "nora", "lily"], "wide", 0, height="ground")],
     props=[dict(prop="town_clock_1200", name="town clock", pos=[0.4, 2.6, 0], hide="w6-0.05")] + rain("w6-0.1", "w9+0.45", "w9+0.55", "w9+0.7"), sfx=[["ding", "w4", 0.9], ["whoosh", "w6", 0.8]])
beat("Whatever lands on you, that's your life now.",
     [face("kai", "neutral"), gasp("kai", "w3", "shock"), pose("kai", "hips", "smug", "w5", keep=True), face("kai", "smug", "w5")], {"kai": [0, 1.0, 0]}, [S(0, "kai", "medium", 0)],
     wear={"kai": hat("hat_king", "w3")}, signs=tag("kai", ("w5", "KING"), z=8.3), sfx=[["boing", "w3", 0.9]])
beat("Grandma got pirate.", [face("grandma", "shock"), pose("grandma", "flex_r", "angry", "w2")], {"grandma": [0, 1.0, 0]}, [S(0, "grandma", "medium", 6)],
     wear={"grandma": hat("hat_pirate", "w1")}, signs=tag("grandma", ("w2", "PIRATE"), z=8.4), sfx=[["boing", "w1", 0.8]])
beat("Theo got chef.", [face("theo", "neutral"), pose("theo", "both_arms_up", "joy", "w2")], {"theo": [0, 1.0, 0]}, [S(0, "theo", "medium", -6)],
     wear={"theo": hat("hat_chef", "w1")}, signs=tag("theo", ("w2", "CHEF"), z=8.6), sfx=[["boing", "w1", 0.8]])
FLAP = {"arms.raise": [62, 62], "arms.swing": [0, 0]}
beat("The principal got chicken. He's never been happier.",
     [face("principal", "neutral"), gasp("principal", "w2"), pose("principal", FLAP, "joy", "w4"), D("principal", "hop", "w5"), pose("principal", {"arms.raise": [20, 20]}, "joy", "w6"), pose("principal", FLAP, "joy", "w7"), D("principal", "hop", "w7")],
     {"principal": [0, 1.0, 0]}, [S(0, "principal", "medium", 0), S("w4", "principal", "medium", -14, height="ground")],
     wear={"principal": hat("hat_chicken", "w2")}, signs=tag("principal", ("w3", "CHICKEN"), z=8.7), sfx=[["boing", "w2", 0.9], ["boing", "w5", 0.5], ["boing", "w7", 0.5]])
# ---- the villain hat
beat("The villain hat was falling right at Jax.",
     [face("jax", "smug"), D("jax", "look", "w3", nod=-28), gasp("jax", "w4", "terror")], {"jax": [0, 0.8, 0]}, [S(0, "prop:villain hat", "medium", 0, move="hold"), S("w4", "jax", "medium", 0)],
     props=[dict(prop=VH, name="villain hat", pos=[0, 0.8, 11], path=[[0, 0, 0.8, 0, 11.6], ["w4", 0, 0.8, 0, 11.0], ["w7", 0, 0.8, 0, 7.6]])], sfx=[["rise", 0, 0.9]])
beat("So he ducked. And it hit my mom.",
     [pose("jax", {"torso.pitch": 32, "head.nod": 26, "arms.swing": [150, 150]}, "smug", 0.1, keep=True), face("jax", "terror"), face("mom", "happy"), D("mom", "wave", 0, face="happy"), gasp("mom", "w5", "shock")],
     {"jax": [2.0, 1.6, 0], "mom": [-1.6, -0.6, 5]}, [S(0, ["jax", "mom"], "medium", 0), S("w4", "mom", "medium", 0)],
     props=[dict(prop=VH, name="villain hat", pos=[2.0, 1.6, 8.6], hide="w4", path=[[0, 2.0, 1.6, 0, 8.6], ["w2", 1.8, 1.4, 0, 6.6], ["w4", -1.6, -0.6, 0, 8.0]])],
     wear={"mom": hat(VH, "w5")}, sfx=[["whoosh", "w2", 0.8], ["thud", "w5", 1.0]])
beat("Her smile went wrong.", [face("mom", "happy"), face("mom", "evil", "w2"), pose("mom", {"head.tilt": 14, "head.nod": 10}, "evil", "w2", keep=True)], {"mom": [0, 1.0, 0]},
     [S(0, "mom", "close", 0, punch="w2")], wear={"mom": hat(VH)}, sfx=[["rise", 0, 0.9]])
beat("First, she stole my bike.", [D("mom", "ride", 0, to=[-7, 1.6]), face("mom", "evil"), D("me", "run", 0, to=[2.0, -1.2]), face("me", "scream")],
     {"mom": [4, 1.6, 90], "me": [11.5, -1.2, 90]}, [S(0, "mom", "medium", 40, follow=True)], wear={"mom": hat(VH)})
SHOES = [("shoe_pair", 2.6, 2.6, 20), ("one_shoe", -2.2, 2.9, -30), ("shoe_pair", -2.9, 1.6, 60), ("one_shoe", 1.2, 3.2, 80), ("shoe_pair", 0.2, 2.8, -15), ("one_shoe", 3.2, 1.3, 10), ("shoe_pair", -1.3, 3.5, 35), ("one_shoe", -0.4, 3.9, -70)]
beat("Then she stole everybody's shoes.", [pose("mom", "both_arms_up", "evil", 0, keep=True), face("mom", "evil"), face("lily", "sad"), D("lily", "look", 0, nod=10), face("ben", "shock"), D("ben", "look", 0, nod=10)],
     {"mom": [0, 0.8, 0], "lily": [-4.0, -1.0, 15], "ben": [4.0, -1.0, -15]}, [S(0, ["mom", "ben", "lily"], "medium", 0)],
     props=[dict(prop=p, name="shoes", pos=[x, y, 0], yaw=a, scale=1.25) for p, x, y, a in SHOES], wear={"mom": hat(VH)})
TWO = {"mom": [2.0, 1.0, 20], "me": [-2.0, 1.0, -30]}
beat("Mom, stop, it's me! She laughed.", [face("mom", "evil"), pose("mom", "hips", "evil", 0, keep=True), pose("me", UP, "scream", 0), face("me", "cry", "w4"), D("mom", "look", "w4", nod=-20)], TWO,
     [S(0, ["mom", "me"], "medium", 0)], wear={"mom": hat(VH)})
beat("Villains don't have kids.", [face("mom", "evil"), pose("mom", "arms_crossed", "evil", 0, keep=True), face("me", "cry"), pose("me", {"head.nod": 16}, "cry", "w2")], TWO,
     [S(0, "mom", "close", 0), S("w2", "me", "close", 0)], wear={"mom": hat(VH)})
# ---- pulling
beat("One hour left.", [gasp("me", 0, "terror"), face("me", "terror")], {"me": [0, 1.2, 0]}, [S(0, "me", "medium", 0)], signs=[dict(text="1 HOUR", over="me", show=0, z=8.7, size=0.75, color=RED, sfx="ding")])
beat("I pulled the hat. Grandma pulled me.",
     [face("mom", "angry"), pose("mom", "arms_crossed", "angry", 0, keep=True), pose("me", PULL, "scream", 0, keep=True), face("me", "scream"), pose("grandma", FWD, "angry", "w4", keep=True), face("grandma", "angry")],
     {"mom": [2.9, 0.8, 0], "me": [0.4, 0.9, -52], "grandma": [-2.3, 0.9, -52]}, [S(0, ["mom", "me", "grandma"], "medium", 0)], wear={"mom": hat(VH), "grandma": hat("hat_pirate")},
     contacts=[["mom", "me", 0, "end"], ["me", "grandma", 0, "end"]], sfx=[["whoosh", 0, 0.5], ["whoosh", "w4", 0.5]])
beat("The principal pecked it. Nothing.",
     [face("mom", "angry"), pose("mom", "arms_crossed", "angry", 0, keep=True), pose("principal", FLAP, "joy", 0, keep=True), face("principal", "joy"), D("principal", "nod", "w1"), D("principal", "nod", "w2"), D("principal", "nod", "w3"), face("mom", "evil", "w4"), face("principal", "sad", "w4")],
     {"mom": [1.6, 0.8, 0], "principal": [-1.9, 0.8, -60]}, [S(0, ["mom", "principal"], "medium", 0)], wear={"mom": hat(VH), "principal": hat("hat_chicken")}, contacts=[["mom", "principal", 0, "end"]],
     sfx=[["ui_pop", "w2", 0.8], ["ui_pop", "w2+0.15", 0.8], ["ui_pop", "w3", 0.8]])
# ---- her own hat
D0 = len(P.beats)
beat("The sky turned orange.", [face("me", "worried"), D("me", "look", "w1", nod=-18), face("me", "sad", "w2")], {"me": [0, 0.8, 0]}, [S(0, "me", "wide", 0, height="ground")])
beat("I took off my own hat, and cried into it.",
     [D("bare", "hold", 0, item="cherry_hat"), face("bare", "sad"), D("bare", "look", "w5", nod=26), face("bare", "cry", "w6")], {"bare": [0, 1.0, 12]}, [S(0, "bare", "medium", 10)])
beat("And inside, there was a tag.", [D("bare", "hold", 0, item="cherry_hat"), face("bare", "cry"), D("bare", "look", 0, nod=26), face("bare", "shock", "w1")], {"bare": [0, 1.0, 12]},
     [S(0, "bare", "close", 10), S("w3", "prop:tag", "medium", 0)], props=[dict(prop="hat_tag", name="tag", pos=[14, 0, 0])])
beat("In Mom's handwriting. Job: just be a kid.", [face("bare", "cry")], {"bare": [30, 0, 0]}, [S(0, "prop:tag", "medium", 0), S("w3", "prop:tag", "close", 0)], props=[dict(prop="hat_tag", name="tag", pos=[14, 0, 0])],
     not_shown={"kid": "written on the tag", "mom": "it is her handwriting"}, sfx=[["sparkle", "w3", 0.8]])
D1 = len(P.beats)
beat("She made me that hat before the town could pick for me.",
     [face("mom", "happy"), pose("mom", {"rarm.swing": 100, "rarm.raise": -10}, "love", 0, keep=True), face("me", "joy"), pose("me", "hips", "joy", "w4"), D("me", "hop", "w8")],
     {"mom": [1.8, 2.0, 38], "me": [-1.7, 2.0, -12]}, [S(0, ["mom", "me"], "medium", 0)], set_=HOME, contacts=[["mom", "me", 0, "end"]], signs=[dict(text="YEARS AGO", pos=[0, 0, 8.6], show=0, size=0.6, sfx="")],
     not_shown={"town": "a memory at home", "pick": "a memory at home"})
D2 = len(P.beats)
beat("Ten seconds.", [face("bare", "angry"), D("bare", "hold", 0, item="cherry_hat"), face("bare", "angry", 0.15)], {"bare": [0, 1.0, 0]}, [S(0, "bare", "close", 0)],
     signs=[dict(text="10", over="bare", show=0, z=7.4, size=0.8, color=RED, sfx="ding")], sfx=[["rise", 0, 0.8]])
beat("So I ran, and put my hat on her head.",
     [D("bare", "hold", 0, item="cherry_hat", until="w3"), D("bare", "run", 0, to=[-1.6, 1.0], stop=True), face("bare", "angry"), turn("bare", -45, "w4"), face("mom", "evil"), pose("mom", "hips", "evil", 0, keep=True), pose("bare", UP, "scream", "w4", keep=True), gasp("mom", "w8", "shock")],
     {"bare": [-6.5, 1.0, -90], "mom": [1.6, 0.6, 0]}, [S(0, "bare", "medium", -30, follow=True), S("w4", ["mom", "bare"], "medium", 0)],
     wear={"mom": [hat(VH), hat("cherry_hat", "w7", scale=1.45, dz=2.1)]}, contacts=[["mom", "bare", 0, "end"]], sfx=[["boing", "w7", 0.8]])
beat("Three. Two. One.", [face("mom", "terror"), gasp("mom", 0, "terror")], {"mom": [0, 1.0, 0]}, [S(0, "mom", "medium", 0, move="hold")],
     wear={"mom": [hat(VH), hat("cherry_hat", scale=1.45, dz=2.1)]}, sfx=[["rise", 0, 1.0]],
     signs=[dict(text=n, pos=[1.75, 1.0, 8.6], show=a, size=0.6, color=RED, sfx="ding", **({"hide": b} if b else {})) for n, a, b in (("3", 0, "w1"), ("2", "w1", "w2"), ("1", "w2", None))])
beat("Pop! The villain hat flew off.", [face("mom", "shock"), gasp("mom", 0, "shock"), face("mom", "happy", "w4")], {"mom": [0, 1.0, 0]}, [S(0, "mom", "medium", 0, height="ground")],
     wear={"mom": [hat(VH, off=0.05), dict(KID, on=0.55)]}, sfx=[["boing", 0.05, 1.0], ["whoosh", 0.1, 0.8], ["sparkle", 0.55, 0.8]])
beat("Mom blinked, and hugged me so tight.", [face("mom", "neutral"), face("mom", "happy", "w1"), face("bare", "cry"), D("bare", "hug", "w3", to="mom", face="joy"), turn("mom", 62, "w3+0.2"), turn("bare", -62, "w3+0.2")],
     {"mom": [1.6, 0.8, 15], "bare": [-1.6, 0.9, -20]}, [S(0, "mom", "close", 0), S("w3-0.05", ["mom", "bare"], "medium", 0)], wear={"mom": KID}, contacts=[["mom", "bare", 0, "end"]], sfx=[["sparkle", "w3", 0.7]])
beat("Then she whispered, can we get ice cream?", [face("mom", "happy"), D("mom", "hop", "w3"), pose("mom", "both_arms_up", "joy", "w3"), D("mom", "hop", "w6"), face("bare", "happy"), face("bare", "worried", "w5")],
     {"mom": [1.8, 0.9, 10], "bare": [-1.8, 0.9, -15]}, [S(0, ["mom", "bare"], "medium", 0)], wear={"mom": KID}, sfx=[["boing", "w3", 0.5], ["boing", "w6", 0.5]], not_shown={"ice": "she only asks for it", "cream": "she only asks for it"})
beat("Oh no. The tag. Just be a kid.", [face("bare", "shock"), gasp("bare", 0, "shock")], {"bare": [0, 1.0, 0]}, [S(0, "bare", "close", 0), S("w2", "prop:tag", "medium", 0)], props=[dict(prop="hat_tag", name="tag", pos=[14, 0, 0])],
     not_shown={"kid": "written on the tag"}, sfx=[["ding", "w4", 0.8]])
D3 = len(P.beats)
beat("Now I pack her lunch.", [D("bare", "hold", 0, item="lunch_bag"), face("bare", "neutral"), pose("mom", "both_arms_up", "joy", 0), D("mom", "hop", "w1"), face("mom", "joy"), D("mom", "hop", "w3")],
     {"mom": [1.9, 1.6, 15], "bare": [-1.7, 1.6, -15]}, [S(0, ["mom", "bare"], "medium", 0)], set_=HOME, wear={"mom": KID})
# ---- Jax
beat("And the villain hat? It landed on Jax.", [face("jax", "smug"), pose("jax", "arms_crossed", "smug", 0, keep=True), D("jax", "look", "w3", nod=-20), face("jax", "shock", "w5"), face("jax", "evil", "w7")], {"jax": [0, 1.0, 0]},
     [S(0, "jax", "medium", 0)], wear={"jax": hat(VH, "w5+0.1")}, sfx=[["rise", 0, 0.7], ["thud", "w5+0.1", 0.9]])
beat("Nobody noticed a difference.", [face("jax", "evil"), pose("jax", "hips", "evil", 0, keep=True), face("theo", "neutral"), pose("theo", "shrug", "neutral", "w1"), face("lily", "neutral"), pose("lily", "shrug", "neutral", "w3")],
     {"theo": [3.5, 0.5, -15], "jax": [0, 0.8, 0], "lily": [-3.5, 0.5, 15]}, [S(0, ["theo", "jax", "lily"], "medium", 0)], wear={"jax": hat(VH), "theo": hat("hat_chef")})
# ---- you
YOU = {"bare": [0, 1.0, 0]}
beat("But now my head is empty.", [face("bare", "worried"), pose("bare", "hands_on_head", "worried", "w3", keep=True)], YOU, [S(0, "bare", "medium", 8)], signs=tag("bare", ("w2", "NO HAT", RED), z=7.4))
beat("And more hats fall at noon.", [D("bare", "look", 0, nod=-24), face("bare", "terror"), pose("bare", "cover", "terror", "w3")], {"bare": [0.6, -0.4, 0]}, [S(0, "bare", "wide", 0, height="ground")], props=rain(0, 1.25, 1.35, 1.5), sfx=[["whoosh", 0, 0.8]],
     not_shown={"noon": "the hats are falling again"})
beat("So comment the job you want, before a hat picks for you.", [face("bare", "happy"), D("bare", "point", "w1", xy=[0, 14], face="happy"), pose("bare", "hips", "worried", "w6")], YOU, [S(0, "bare", "medium", -8), S("w6", "bare", "medium", 8)],
     signs=tag("bare", ("w1", "YOUR JOB?", GREEN), z=7.4, size=0.5), not_shown={"hat": "it is about to fall"})
beat("Hurry. Three. Two.", [face("bare", "scream"), gasp("bare", 0, "terror")], YOU, [S(0, "bare", "medium", 0, punch="w1")], sfx=[["rise", 0, 1.0]],
     signs=[dict(text=n, over="bare", z=7.4, show=a, size=0.9, color=RED, sfx="ding", **({"hide": b} if b else {})) for n, a, b in (("3", "w1", "w2"), ("2", "w2", None))])
beat("Wait. What's that above you?", [face("bare", "shock"), pose("bare", {"head.nod": -14}, "shock", 0), D("bare", "point", "w2", xy=[0, 14], face="terror"), D("bare", "look", "w3", nod=-22)], YOU, [S(0, "bare", "close", 0, punch="w1")])
beat("Don't look up.", [face("bare", "terror"), gasp("bare", 0, "terror"), face("bare", "scream", "w2")], YOU, [S(0, "bare", "medium", 0, move="hold")],
     props=[dict(prop=VH, name="villain hat", pos=[0, 7, 14], path=[["w0", 0, 5.0, 0, 13], ["w1", 0, 5.5, 0, 8.6], ["w2+0.35", 0, 6.5, 0, 7.0], ["w2+0.9", 0, 9.0, 0, 3.4], ["w2+2", 0, 9.0, 0, 3.4]])], sfx=[["rise", 0, 1.0], ["thud", "w2+0.9", 0.9]])
for b in P.beats[D0:D1] + P.beats[D2:D3]:
    b["look"] = "dusk"
P.write()
