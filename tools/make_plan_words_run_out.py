"""Write plan.json for words_run_out.  python3 tools/make_plan_words_run_out.py <clip dir>
The number over Cherry's head is real: it is how many words of the narration are left, and it hits 0 on the last one."""
import sys
from plan_lib import *

names = "mom jax grandma mayor theo nora kai lily ben".split()
P = Plan(sys.argv[1], dict({n: n for n in names}, me="cherry"), "driveway")
HOME, FRONT, HALL = "driveway", "school_front", "school_hall"
RED, GOLD, GREEN = "#ef4444", "#facc15", "#22c55e"
TOTAL = len(open(sys.argv[1] + "/script.txt").read().split())
said = [0]


def tag(who, *steps, z=7.2, color=None, size=0.9, quiet=False):
    """Words left over a head: tag("mom", (0, 3), ("w8", 2)) = 3, then 2 from word 8."""
    out = []
    for i, (at, v) in enumerate(steps):
        low = str(v).split()[0].isdigit() and int(str(v).split()[0]) <= 10
        s = dict(text=str(v), over=who, show=at, z=z, size=size, color=color or (RED if low else GOLD))
        if quiet:
            s.update(sfx="", tick=True)
        else:
            s["sfx"] = "ding" if i else "ui_pop"
        if i + 1 < len(steps):
            s["hide"] = steps[i + 1][0]
        out.append(s)
    return out


def beat(text, do, place, shots, count=False, signs=(), **kw):
    n = len(text.split())
    signs = list(signs)
    if count:                                # Cherry's own number, one less on every word she says
        left = TOTAL - said[0]
        signs += tag("me", *([(0, left - 1)] + [("w%d" % i, left - i) for i in range(2, n + 1)]), z=8.5, quiet=True)
    said[0] += n
    do = [face(d["who"], d["face"]) for d in do if d["do"] == "pose" and d["at"] == 0] + do      # right from the first frame
    P.beat(text, do, place, shots, signs=signs, **kw)


def pig(id_, at, **kw):
    return dict(dict(id=id_, at=at, style="pigeon", scale=0.75), **kw)


HUSH = "cover"                               # hands over the mouth
REACH = {"arms.swing": [95, 95], "arms.raise": [8, 8], "head.nod": -6}

# ---- hook
beat("In this town, you only get so many words. Say your last one, and you turn to stone. Forever.",
     [face("ben", "happy"), D("ben", "wave", 0.1, face="happy"), D("ben", "look", "w7", nod=-25), gasp("ben", "w10", "terror"),
      D("ben", "stone", "w14", to=1, dur=1.0), D("lily", "run", 0, to=[3.6, 1.4]), face("lily", "scream"), D("lily", "stone", 0.55, to=1, dur=0.35), pose("nora", REACH, "scream", 0)],
     {"lily": [9.5, 1.4, 90], "ben": [0, 0.8, 0], "nora": [-4.4, -1, 15]},
     [S(0, ["ben", "nora"], "medium", -6), S("w7", "ben", "medium", 14, punch="w10"), S("w16", "ben", "medium", -8, height="ground")],
     set_=FRONT, statues=["nora"],
     signs=tag("ben", (0, 9), ("w2", 8), ("w3", 7), ("w4", 6), ("w5", 5), ("w6", 4), ("w7", 3), ("w9", 2), ("w10", 1), ("w13", 0)),
     sfx=[["rise", "w10", 0.6]])
beat("My mom has three words left.", [pose("mom", HUSH, "worried", 0)], {"mom": [0, 1, 0]},
     [S(0, "mom", "medium", 12)], signs=tag("mom", (0, "3 WORDS"), size=0.7))
beat("And Jax is about to make her scream.",
     [D("jax", "walk", 0, to=[-2.4, 1], stop=True), face("jax", "evil"), pose("mom", HUSH, "terror", "w4"), turn("jax", -35, "w5")],
     {"mom": [2.4, 1, -35], "jax": [-7, 1, -90]},
     [S(0, "jax", "medium", -40, height="ground", follow=True), S("w5", ["mom", "jax"], "medium", 0)], signs=tag("mom", (0, 3)),
     sfx=[["rise", 0, 0.6]])
# ---- how it works
beat("Here's how it works. Every word costs one.",
     [D("theo", "wave", 0, face="happy"), face("lily", "happy"), pose("theo", "shrug", "happy", "w5")],
     {"theo": [2.8, 0.5, -30], "lily": [-2.8, 0.5, 30]}, [S(0, ["theo", "lily"], "medium", 0), S("w5", "theo", "medium", 14)], set_=HALL,
     signs=tag("theo", (0, 58), ("w2", 57), ("w3", 56), ("w4", 55), ("w5", 54), ("w6", 53), ("w7", 52), ("w8", 51)) + tag("lily", (0, 90)))
beat("The mayor gave a long speech. He never finished it.",
     [pose("mayor", "both_arms_up", "joy", 0, keep=True), D("mayor", "stone", "w7", to=1, dur=0.8), face("mayor", "shock", "w6")],
     {"mayor": [0, 0.5, 8]}, [S(0, "mayor", "medium", -14), S("w7-0.1", "mayor", "medium", 10, height="ground")], set_=FRONT,
     props=[dict(prop="microphone", name="mic", pos=[-1.6, 2.0, 0])],
     signs=tag("mayor", (0, 99), ("w2", 70), ("w3", 40), ("w4", 20), ("w5", 5), ("w6", 0), z=8.6), not_shown={"gave": "a speech at the microphone"})
beat("Grandma said, bless you. Stone.",
     [pose("theo", HUSH, "dizzy", 0), D("theo", "hop", 0.05), face("grandma", "happy"), D("grandma", "point", 0.1, xy=[-3, 1], face="happy"),
      face("grandma", "terror", "w4"), D("grandma", "stone", "w5", to=1, dur=0.4), gasp("theo", "w5+0.15")],
     {"grandma": [2.6, 1, -20], "theo": [-2.6, 1, 20]}, [S(0, ["grandma", "theo"], "medium", 0), S("w4+0.1", "grandma", "medium", 12)],
     signs=tag("grandma", (0, 2), ("w3", 1), ("w4", 0)), not_shown={"bless": "Theo sneezed"})
beat("So nobody talks here.", [pose("kai", HUSH, "worried", 0), pose("lily", HUSH, "worried", 0.1), pose("theo", HUSH, "worried", 0.2)],
     {"kai": [4.6, 0.5, -10], "lily": [0, 0.5, 0], "theo": [-4.6, 0.5, 10]}, [S(0, ["kai", "lily", "theo"], "medium", 0)], set_=HALL,
     signs=tag("kai", (0, 31)) + tag("lily", (0, 88)) + tag("theo", (0, 50)))
# ---- Mom and me
beat("Mom hasn't talked to me in two years.", [D("me", "wave", 0, face="happy"), face("mom", "sad"), pose("mom", HUSH, "sad", "w3"), face("me", "sad", "w5")],
     {"mom": [2.8, 0.6, 20], "me": [-2.6, 0.6, 35]}, [S(0, ["mom", "me"], "medium", 0)], count=True, signs=tag("mom", (0, 3)))
beat("I thought she was mad at me.", [pose("me", {"head.nod": 18}, "sad", 0), face("me", "cry", "w5")], {"me": [0, 0.6, 0]},
     [S(0, "me", "medium", -12)], count=True)
# ---- Jax: sunset
D0 = len(P.beats)
M, J = [2.6, 0.8, -25], [-2.6, 0.8, 30]
beat("Then Jax saw her number.", [face("jax", "shock"), D("jax", "look", 0, nod=-22), pose("jax", "hips", "evil", "w4"), pose("mom", HUSH, "worried", 0)],
     {"mom": M, "jax": J}, [S(0, ["mom", "jax"], "medium", 0), S("w4", "jax", "medium", 12)], signs=tag("mom", (0, 3)))
beat("He stepped on her foot. Nothing.",
     [pose("mom", HUSH, "worried", 0), D("jax", "hop", "w1+0.1"), face("jax", "evil", 0.5), pose("mom", HUSH, "terror", "w4"), pose("mom", HUSH, "cry", "w6")],
     {"mom": [1.6, 0.8, -20], "jax": [-1.6, 1.0, 45]}, [S(0, ["mom", "jax"], "medium", 0, height="ground"), S("w6-0.1", "mom", "medium", 8)],
     signs=tag("mom", (0, 3)), sfx=[["thud", "w5", 0.8]], not_shown={"foot": "he lands right on her foot"})
beat("He broke her favorite mug. Nothing.",
     [D("jax", "hold", 0, item="mug", until="w2"), face("jax", "evil"), pose("jax", "shrug", "smug", "w2+0.2"), pose("mom", HUSH, "terror", "w2"), pose("mom", HUSH, "cry", "w5")],
     {"mom": M, "jax": J}, [S(0, "jax", "medium", 8), S("w3", ["mom", "jax"], "medium", 0)],
     props=[dict(prop="plates_broken", name="mug", pos=[-1.4, 2.8, 0], show="w2+0.1", scale=0.8)], signs=tag("mom", (0, 3)), sfx=[["glass_break", "w2", 0.7]])
CLOCK = [-2.6, 0.2]


def clock(*keys):
    return dict(prop="town_clock_259", name="town clock", pos=CLOCK + [0], yaw=90, path=[[t, CLOCK[0], CLOCK[1], 90, 0, p] for t, p in keys])


beat("So he smiled, and pushed the town clock right at me.",
     [face("jax", "evil"), pose("jax", REACH, "evil", "w5"), face("me", "happy"), D("me", "look", "w9", nod=-20), gasp("me", "w10", "terror")],
     {"jax": [-6, 0.8, -60], "me": [3.6, 0.6, 0]}, [S(0, "jax", "close", -80), S("w4", ["me", "jax"], "medium", 0, height="ground")],
     count=False, props=[clock((0, 0), ("w5", 0), ("w11", 16))], sfx=[["rise", "w4", 0.8]])
beat("Cherry! Look out! Three words.", [pose("mom", REACH, "scream", 0), D("mom", "look", "w4", nod=-22), gasp("mom", "w5", "terror")], {"mom": [0, 1, -10]},
     [S(0, "mom", "close", -8, punch="w2"), S("w3+0.1", "mom", "medium", 6)], signs=tag("mom", (0, 2), ("w2", 1), ("w3", 0)))
beat("I jumped.", [D("me", "jump", "w1", dx=4.4, dy=1.6, height=3), face("me", "terror")], {"me": [3.6, 0.8, 0]},
     [S(0, spot(3, 0.8), "wide", 0, height="ground")], props=[clock((0, 16), (0.2, 45), (0.38, 88))], sfx=[["thud", 0.36, 1.0]])
beat("But Mom hit zero.", [face("mom", "terror"), D("mom", "look", 0, nod=-22), pose("mom", REACH, "cry", "w3")], {"mom": [0, 1, 0]},
     [S(0, "mom", "medium", 0, punch="w4")], signs=tag("mom", (0, 0), size=1.1))
beat("The stone took her feet. Then her hands. Then her face.",
     [pose("mom", REACH, "terror", 0), D("mom", "stone", "w3", to=0.22, dur=0.5), D("mom", "stone", "w7", to=0.6, dur=0.5), face("mom", "cry", "w6"),
      D("mom", "stone", "w10", to=1, dur=0.6), face("me", "shock"), gasp("me", "w6", "cry")],
     {"mom": [1.8, 1, -15], "me": [-3, 0.4, 40]}, [S(0, "mom", "medium", 10, height="ground"), S("w9", "mom", "close", 0)],
     sfx=[["rise", 0, 0.7]], not_shown={"hands": "the stone climbs over them"})
beat("I found a note in her pocket.", [pose("mom", REACH, "cry", 0), face("me", "cry"), D("me", "hold", "w2", item="note"), face("me", "worried", "w4")],
     {"mom": [2.4, 0.4, -15], "me": [-2.2, 1, 15]}, [S(0, ["mom", "me"], "medium", 0)], count=True, statues=["mom"], not_shown={"pocket": "she already has the note in her hand"})
beat("I'm not mad. I'm saving three words for your birthday.", [D("me", "hold", 0, item="note"), face("me", "shock"), face("me", "cry", "w4")],
     {"me": [0, 1, 10]}, [S(0, "me", "medium", 12), S("w6", "me", "medium", -6)],
     signs=[dict(text="BIRTHDAY", over="me", show="w9", z=8.5, size=0.65, color="#f472b6", sfx="sparkle")])
SIT = {"mom": [2.6, 0, -10], "me": [-2.2, 1, 10]}
beat("I sat down next to her and told her everything.", [pose("mom", REACH, "cry", 0), D("me", "sit", "w2", on="floor"), face("me", "sad"), face("me", "happy", "w8")],
     SIT, [S(0, ["mom", "me"], "medium", 0)], count=False, statues=["mom"], signs=tag("mom", (0, 0)))
beat("My day. My dreams. How terrible her soup is.",
     [pose("mom", REACH, "cry", 0), D("me", "sit", 0, on="floor", already=True), face("me", "happy"), face("me", "joy", "w3"), face("me", "smug", "w5")],
     SIT, [S(0, "me", "medium", 14), S("w5", "me", "close", -8)], statues=["mom"], not_shown={"soup": "she is telling Mom about it"})
beat("And her number moved. One. Ten. Fifty.", [pose("mom", REACH, "cry", 0), D("me", "sit", 0, on="floor", already=True), face("me", "sad"), D("me", "look", "w3", nod=-25), face("me", "shock", "w5"), face("me", "joy", "w7")],
     SIT, [S(0, ["mom", "me"], "medium", 0), S("w5", "mom", "medium", 0, punch="w7")], statues=["mom"],
     signs=[dict(tag("mom", (0, 0))[0], hide="w5")] + tag("mom", ("w5", 1), ("w6", 10), ("w7", 50), color=GREEN))
beat("Words don't disappear. They go to whoever listens.", [pose("mom", REACH, "cry", 0), pose("me", "both_arms_up", "joy", "w4"), face("me", "shock")],
     {"mom": [2.2, 0.4, -15], "me": [-2.2, 1, 10]}, [S(0, "me", "medium", 10), S("w4", ["mom", "me"], "medium", 0)], statues=["mom"], count=True,
     signs=tag("mom", (0, 60), ("w4", 70), ("w6", 80), ("w8", 90), color=GREEN))
D1 = len(P.beats)
beat("Crack. Mom took a breath, hugged me, and said, my soup is not terrible.",
     [pose("mom", REACH, "cry", 0), D("mom", "stone", "w1+0.1", to=0), pose("mom", "both_arms_up", "joy", "w2"), gasp("me", "w1+0.2"), face("me", "joy", "w4"),
      D("mom", "hug", "w6", to="me", until="w7"), turn("mom", 0, "w8+0.1"), pose("mom", "hips", "angry", "w10+0.1"), face("mom", "angry", "w11"), face("me", "worried", "w11")],
     {"mom": [2.3, 0.6, -20], "me": [-2.3, 0.8, 20]}, [S(0, ["mom", "me"], "medium", 0), S("w10", "mom", "medium", 10)], statues=["mom"],
     sfx=[["glass_break", 0, 0.5]], not_shown={"soup": "the soup Cherry complained about"})
beat("Now everybody talks to each other, so nobody runs out.",
     [D("mayor", "wave", 0, face="happy"), face("grandma", "joy"), pose("grandma", "both_arms_up", "joy", "w4"), pose("mayor", "hips", "joy", "w6"),
      D("theo", "wave", "w2", face="joy"), face("lily", "joy"), D("lily", "wave", "w5", face="joy")],
     {"mayor": [7.0, 0.5, -30], "grandma": [2.4, 0.5, 30], "theo": [-2.2, 0.5, -30], "lily": [-6.2, 0.5, 30]},
     [S(0, ["mayor", "grandma", "theo", "lily"], "medium", 0)], set_=FRONT,
     signs=tag("mayor", (0, 120), ("w5", 200), z=8.6) + tag("grandma", (0, 90), ("w4", 180)) + tag("theo", (0, 80), ("w7", 160)) + tag("lily", (0, 110), ("w9", 210)),
     not_shown={"runs": "their words never run out"})
beat("Except Jax. He never listened to anyone.", [pose("jax", "hips", "smug", 0)], {"jax": [0, 0.5, 0]},
     [S(0, "jax", "medium", 0), S("w3", "jax", "medium", 16, height="ground")], set_="park", statues=["jax"], signs=tag("jax", ("w2", 0)))
beat("The pigeons love him.", [pose("jax", "hips", "smug", 0)], {"jax": [0, 0.5, 0]}, [S(0, "jax", "medium", 6)], set_="park", statues=["jax"],
     turkeys=[pig("a", [0, 0.5, 15], z=5.05, scale=0.6), pig("b", [2.1, 2.6, -50], pecks=["w3"]), pig("c", [-2.1, 2.4, 50], pecks=["w2"])],
     sfx=[["boing", "w3", 0.5]])
# ---- you
beat("But see the number over my head?", [face("me", "neutral"), D("me", "look", "w4", nod=-22), pose("me", {"rarm.swing": 165, "head.nod": -15}, "worried", "w5")],
     {"me": [0, 1, 0]}, [S(0, "me", "medium", 0, amount=0.1)], count=True)
beat("I spent my words telling you this story, and you never talked back.",
     [face("me", "sad"), D("me", "point", "w6", xy=[0, 14], face="worried"), pose("me", "arms_crossed", "angry", "w10")],
     {"me": [0, 1, 0]}, [S(0, "me", "medium", -10, move="hold"), S("w10", "me", "medium", 8, amount=0.08)], count=True)
beat("Ten words left.", [gasp("me", 0, "terror"), D("me", "look", "w2", nod=-20)], {"me": [0, 1, 0]}, [S(0, "me", "medium", 0, height="ground")],
     signs=tag("me", (0, 10), z=8.5, size=1.2), sfx=[["rise", 0, 0.8]])
beat("So please comment something. Quick.", [pose("me", {"arms.swing": [120, 120], "arms.raise": [-20, -20]}, "worried", 0), gasp("me", "w5", "terror")],
     {"me": [0, 1, 0]}, [S(0, "me", "medium", 10), S("w5", "me", "medium", -6)], count=True)
beat("Before I turn to stone.",
     [pose("me", REACH, "terror", 0), D("me", "stone", "w1", to=0.25, dur=0.3), D("me", "stone", "w3", to=0.6, dur=0.3), face("me", "scream", "w4"),
      D("me", "stone", "w5+0.1", to=1, dur=0.35)],
     {"me": [0, 1, 0]}, [S(0, "me", "medium", 0, move="hold")], count=True, sfx=[["rise", 0, 0.8]])
for b in P.beats[D0:D1]:
    b["look"] = "dusk"
for i in (21, 31):                    # the spoken countdown must match the numbers on screen
    by_index(P.beats[i])
P.write()
