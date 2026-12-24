"""Write plan.json for missed_the_photo.  python3 tools/make_plan_missed_the_photo.py <clip dir>
Mom's memory of the name CHERRY hangs over her head and loses letters; Cherry breaks into cells from the feet up."""
import sys
from plan_lib import *

names = "mom jax grandma mayor theo nora kai lily ben principal".split()
P = Plan(sys.argv[1], dict({n: n for n in names}, me="cherry"), "driveway")
HOME, FRONT, HALL, DARK, KITCHEN = "driveway", "school_front", "school_hall", "school_hall_night", "home_kitchen"
RED, GOLD, GREEN, PINK = "#ef4444", "#facc15", "#22c55e", "#f472b6"
UP = {"arms.swing": [150, 150], "arms.raise": [-10, -10]}
beat = P.beat


def tag(who, *steps, z=7.2, color=GOLD, size=0.8, sfx="ui_pop"):
    out = []
    for i, st in enumerate(steps):
        s = dict(text=st[1], over=who, show=st[0], z=z, size=size, color=st[2] if len(st) > 2 else color, sfx=sfx if i or st[0] else "")
        if i + 1 < len(steps):
            s["hide"] = steps[i + 1][0]
        out.append(s)
    return out


def photo(n, x=0, y=-2.6, show=None, hide=None, yaw=0):
    p = dict(prop="town_photo_%d" % n, name="photo", pos=[x, y, 0], yaw=yaw)
    if show is not None: p["show"] = show
    if hide is not None: p["hide"] = hide
    return p


CROWD = {"mayor": [7.4, -0.6, -4], "mom": [2.2, 0.4, -2], "grandma": [4.9, 0.4, -4], "theo": [-3.2, 0.4, 4], "lily": [-6.4, 0.4, 5]}


def crowd(mom=True):
    return [face("mayor", "joy"), pose("mom", {"larm.raise": 72}, "happy", 0, keep=True), face("mom", "happy"), face("grandma", "happy"),
            D("theo", "wave", 0, face="joy"), face("theo", "joy"), pose("lily", "hips", "happy", 0, keep=True), face("lily", "happy")]


# ---- hook
beat("In this town, if you're not in the photo, you never existed.",
     [gasp("me", 0, "terror"), face("me", "terror"), D("me", "fade", 0.05, to=0.45, dur=0.55), D("me", "fade", "w9", to=0.72, dur=1.1), face("me", "scream", "w9")],
     {"me": [1.95, -1.3, -12]}, [S(0, "prop:photo", "medium", 0), S("w9", "me", "medium", -8)],
     set_=DARK, props=[photo(0, x=-0.4)], sfx=[["rise", 0, 0.7]])
beat("We take it once a year.", crowd() + [D("principal", "photo", "w4", face="happy")],
     dict(CROWD, principal=[11.5, 7, 130]), [S(0, ["mom", "theo"], "medium", 0)], set_=FRONT, not_shown={"take": "the camera flashes"})
beat("And I just missed it by three seconds.",
     [D("me", "run", 0, to=[0, 1.4], stop=True), face("me", "happy"), turn("me", 0, "w4"), gasp("me", "w5", "shock")],
     {"me": [-9, 1.4, -90]}, [S(0, "me", "medium", -48, follow=True), S("w5", "me", "medium", 6)], set_=FRONT,
     signs=[dict(text="3 SEC LATE", over="me", show="w6", z=8.5, size=0.65, color=RED, sfx="ding")])
beat("Now my mom is forgetting my name.",
     [pose("mom", "think", "worried", 0), face("mom", "worried"), face("mom", "dizzy", "w5")],
     {"mom": [0, 2.6, 0]}, [S(0, "mom", "medium", 8)], set_=KITCHEN,
     signs=tag("mom", (0, "CHERRY"), ("w3", "CHE_RY"), ("w5", "C_E_RY"), ("w7", "C___RY", RED), size=0.75))
# ---- how it works
beat("Here's how it works. At noon, one flash.", crowd() + [D(n, "show", "w5") for n in CROWD] + [D("principal", "photo", "w8", face="happy")],
     dict(CROWD, principal=[11.5, 7, 130]), [S(0, "prop:town clock", "medium", 0, height="ground"), S("w5", ["mom", "theo"], "medium", 0)], set_=FRONT,
     props=[dict(prop="town_clock_1200", name="town clock", pos=[-0.4, -2.2, 0])])
beat("Miss it, and by midnight, you're gone.",
     [face("nora", "worried"), gasp("nora", "w3", "terror"), D("nora", "fade", "w3", to=0.6, dur=0.7), D("nora", "fade", "w7", to=1, dur=0.4)],
     {"nora": [1.7, 1.4, 0]}, [S(0, ["nora", "prop:town clock"], "medium", 0)], set_=FRONT, look="night",
     props=[dict(prop="town_clock_1200", name="town clock", pos=[-2.4, -0.6, 0])], sfx=[["rise", 0, 0.6]])
beat("Last year, Ben stopped to tie his shoe.",
     [pose("ben", {"arms.swing": [70, 70], "arms.raise": [-14, -14], "torso.pitch": 34, "head.nod": 24}, "happy", 0, keep=True), face("ben", "happy"), gasp("ben", "w8", "shock")],
     {"ben": [0, 1.4, 25]}, [S(0, "ben", "medium", -14)], set_=FRONT, props=[dict(prop="one_shoe", name="shoe", pos=[-0.7, 2.9, 0], yaw=25)],
     signs=[dict(text="LAST YEAR", over="ben", show=0, z=7.4, size=0.7, sfx="")])
beat("Who's Ben? Exactly.",
     [face("ben", "terror"), gasp("ben", 0, "terror"), D("ben", "fade", 0.05, to=1, dur=0.55), face("theo", "neutral"), pose("theo", "shrug", "happy", "w1"), face("lily", "neutral"), pose("lily", "shrug", "neutral", "w3")],
     {"theo": [3.2, 0.6, -15], "ben": [0, 0.6, 0], "lily": [-3.2, 0.6, 15]}, [S(0, ["theo", "ben", "lily"], "medium", 0)], set_=FRONT)
# ---- Jax and the door
beat("I wasn't even late.", [D("me", "run", 0, to=[1.5, 0.6], stop=True), face("me", "joy"), turn("me", 0, "w2+0.1")], {"me": [-7, 0.6, -90]},
     [S(0, "me", "medium", -48, follow=True), S("w3", "me", "medium", 8)], set_=HALL, signs=[dict(text="EARLY!", over="me", show="w3", z=8.5, size=0.7, color=GREEN)])
DOOR = dict(prop="school_door", name="door", pos=[0, -0.6, 0])
PUSH = {"arms.raise": [55, 55], "arms.swing": [-10, -10], "torso.pitch": -5}
beat("Jax held the school door shut.",
     [pose("jax", PUSH, "evil", 0, keep=True), face("jax", "evil"), gasp("me", 0, "shock"), pose("me", UP, "scream", "w4")],
     {"jax": [2.1, 0.8, -8], "me": [0, -2.1, 0]}, [S(0, ["jax", "me"], "medium", 0)], set_=FRONT, props=[DOOR], sfx=[["thud", "w2", 0.8], ["thud", "w5", 0.8]])
beat("Three. Two. One.", [pose("me", UP, "scream", 0, keep=True), face("me", "scream"), face("me", "terror", "w3")], {"me": [0, -2.1, 0]},
     [S(0, "me", "close", 0)], set_=FRONT, props=[DOOR], sfx=[["rise", 0, 1.0]],
     signs=[dict(text=n, pos=[0, -5.5, 8.2], show=a, hide=b, size=0.8, color=RED, sfx="ding") if b else dict(text=n, pos=[0, -5.5, 8.2], show=a, size=0.8, color=RED, sfx="ding")
            for n, a, b in (("3", 0, "w2"), ("2", "w2", "w3"), ("1", "w3", None))])
beat("Flash.", crowd() + [D("principal", "photo", 0.12, face="happy")], dict(CROWD, principal=[11.5, 7, 130]), [S(0, ["mom", "theo"], "medium", 0)], set_=FRONT)
# ---- being forgotten
beat("First, my desk disappeared.", [face("me", "sad"), gasp("me", "w4", "shock")], {"me": [0, -0.6, 0]},
     [S(0, "me", "medium", 10)], set_=HALL, props=[dict(prop="school_desk", name="desk", pos=[0, 2.0, 0], hide="w4")], sfx=[["ui_pop", "w4", 1.0], ["sparkle", "w4", 0.6]])
SHAKE = {"rarm.swing": 82, "rarm.raise": -6}
beat("Then my best friend shook my hand. Nice to meet you, he said.",
     [face("theo", "happy"), pose("theo", {"larm.swing": 80, "larm.raise": 4}, "happy", "w4", keep=True), face("me", "happy"), pose("me", SHAKE, "happy", "w4", keep=True),
      face("me", "shock", "w8"), turn("me", -22, "w8"), face("me", "cry", "w12"), face("theo", "neutral", "w9")],
     {"theo": [1.75, 0.6, 62], "me": [-1.75, 0.6, -62]}, [S(0, ["theo", "me"], "medium", 0), S("w8", "me", "medium", 14)], set_=HALL,
     signs=tag("theo", (0, "BFF", GREEN), ("w8", "WHO?", RED), size=0.6), contacts=[["theo", "me", 0, "end"]])
D0 = len(P.beats)
beat("So I ran home.", [D("me", "run", 0, to=[2, 1.4]), face("me", "cry")], {"me": [-6, 1.4, -90]}, [S(0, "me", "medium", -48, follow=True)])
D1 = len(P.beats)
PLATE = dict(prop="one_plate", name="plate", pos=[1.0, -1.2, 3.0], scale=1.4)
beat("Mom was setting the table. One plate.",
     [pose("mom", {"arms.swing": [62, 62]}, "happy", 0, keep=True), face("mom", "happy")], {"mom": [1.0, -4.4, 0]},
     [S(0, "mom", "medium", 0), S("w6", "mom", "medium", 0, height="high", punch="w6")], set_=KITCHEN, props=[PLATE], signs=tag("mom", (0, "C____Y", RED), size=0.75))
beat("Mom, it's me! She smiled.",
     [face("me", "worried"), pose("me", UP, "scream", "w2"), face("mom", "neutral"), face("mom", "happy", "w4"), face("me", "happy", "w4")],
     {"mom": [2.5, 3.0, 25], "me": [-2.5, 3.0, -35]}, [S(0, ["mom", "me"], "medium", 0)], set_=KITCHEN, signs=tag("mom", (0, "C_____", RED), size=0.75))
beat("Cute hat. Are you lost?",
     [face("mom", "happy"), pose("mom", {"head.tilt": 12, "rarm.swing": 95, "rarm.twist": 20}, "happy", 0), pose("mom", "shrug", "happy", "w3"), face("me", "shock"), face("me", "cry", "w4"), pose("me", {"head.nod": 14}, "cry", "w5")],
     {"mom": [2.5, 3.0, 25], "me": [-2.5, 3.0, -20]}, [S(0, "mom", "medium", 6), S("w4", "me", "close", -8)], set_=KITCHEN,
     signs=tag("mom", (0, "______", RED), size=0.75))
# ---- the race
beat("Eleven o'clock. My feet were gone. Then my legs.",
     [face("me", "worried"), D("me", "look", "w3", nod=24), D("me", "fade", "w4", to=0.16, dur=0.5), gasp("me", "w6", "shock"), D("me", "fade", "w8", to=0.42, dur=0.6), face("me", "terror", "w8")],
     {"me": [0, 1.2, 0]}, [S(0, "me", "medium", 10), S("w7", "me", "medium", -10, height="ground")], look="night",
     signs=[dict(text="11:00 PM", over="me", show=0, z=8.5, size=0.75, sfx="ding")], not_shown={"clock": "the time is on the sign"}, sfx=[["rise", "w3", 0.6]])
beat("I ran to the photo.", [D("me", "run", 0, to=[2.8, 1.0], stop=True), face("me", "terror")], {"me": [-7, 1.0, -90]},
     [S(0, "me", "medium", -48, follow=True)], set_=DARK, faded={"me": 0.42}, props=[photo(0, x=-1.0)])
beat("The whole town was in it.", [face("me", "sad")], {"me": [30, 0, 0]}, [S(0, "prop:photo", "medium", 0, amount=0.1)], set_=DARK, faded={"me": 0.42}, props=[photo(0)])
beat("And next to Mom, there was a gap.", [face("me", "shock"), gasp("me", 0, "shock")], {"me": [30, 0, 0]}, [S(0, "prop:photo", "medium", 0)], set_=DARK, props=[photo(0)],
     signs=[dict(text="ME?", pos=[-0.45, -2.3, 6.6], show="w8", size=0.7, color=PINK)])
beat("She had her arm around nobody. She saved me a spot.",
     [face("me", "shock"), face("me", "sad", "w4"), face("me", "cry", "w7"), pose("me", "hands_on_face", "cry", "w10")], {"me": [2.6, 1.2, -5]},
     [S(0, "prop:photo", "close", 0), S("w7", "me", "medium", 8)], set_=DARK, faded={"me": 0.45}, props=[photo(0, x=-1.0)], not_shown={"arm": "Mom's arm in the photo", "spot": "the gap in the photo"})
DRAW = {"rarm.swing": 92, "rarm.raise": 6}
beat("One minute left. So I grabbed a marker, and drew myself in.",
     [gasp("me", 0, "terror"), face("me", "terror"), D("me", "hold", "w4", item="marker"), face("me", "angry", "w4"), turn("me", 115, "w8"), D("me", "draw", "w9"), face("me", "worried", "w9")],
     {"me": [2.05, -1.3, -5]}, [S(0, "me", "medium", 8), S("w8", "prop:photo", "medium", 0)], set_=DARK, faded={"me": 0.5}, props=[photo(0, x=-0.4)],
     signs=[dict(text="11:59 PM", over="me", show=0, hide="w8", z=8.5, size=0.75, color=RED, sfx="ding")], sfx=[["rise", 0, 0.8]])
beat("The hat. The bow. The smile.", [face("me", "worried")], {"me": [30, 0, 0]}, [S(0, "prop:photo", "close", 0)], set_=DARK,
     props=[photo(0, hide="w2-0.1"), photo(1, show="w2-0.1", hide="w4-0.1"), photo(2, show="w4-0.1", hide="w6-0.1"), photo(3, show="w6-0.1")],
     sfx=[["ui_pop", "w2-0.1", 0.7], ["ui_pop", "w4-0.1", 0.7], ["ui_pop", "w6-0.1", 0.7]])
beat("Three. Two. One. Midnight.",
     [gasp("me", 0, "terror"), face("me", "terror"), D("me", "fade", "w1", to=0.62, dur=0.3), D("me", "fade", "w2", to=0.7, dur=0.3), D("me", "fade", "w3", to=0.78, dur=0.3), face("me", "scream", "w3"),
      D("me", "fade", "w4", to=1, dur=0.35)],
     {"me": [2.6, 1.2, 0]}, [S(0, "me", "medium", 0, punch="w3")], set_=DARK, faded={"me": 0.55}, props=[photo(3, x=-1.0)],
     signs=[dict(text=n, over="me", z=8.5, show=a, hide=b, size=1.2, color=RED, sfx="ding") for n, a, b in (("3", 0, "w2"), ("2", "w2", "w3"), ("1", "w3", "w4"))], sfx=[["rise", 0, 1.0]])
beat("Nothing.", [face("me", "sad")], {"me": [30, 0, 0]}, [S(0, "prop:photo", "medium", 0)], set_=DARK, props=[photo(3)])
beat("Then somebody yelled, Cherry!",
     [face("me", "shock"), D("me", "fade", "w3", to=0, dur=0.45), gasp("me", "w3", "shock"), D("me", "look", "w4", turn=-20)],
     {"me": [0, 1.2, 0]}, [S(0, "me", "medium", 0)], set_=DARK, faded={"me": 1}, props=[photo(3, x=-0.6)], sfx=[["sparkle", "w4", 0.8]])
beat("Why aren't you in bed?", [pose("mom", "hips", "angry", 0, keep=True), face("mom", "angry")], {"mom": [0, 1.2, 0]}, [S(0, "mom", "medium", 8, punch="w5")], set_=DARK,
     signs=tag("mom", (0, "CHERRY!", GREEN), size=0.8), not_shown={"bed": "Mom is asking about it"})
beat("I have never been so happy to be in trouble.",
     [face("me", "cry"), D("me", "hug", "w2", to="mom"), turn("mom", 62, "w2+0.3"), turn("me", -62, "w2+0.3"), face("me", "joy", "w5"), face("mom", "shock"), face("mom", "happy", "w7")],
     {"mom": [1.7, 0.6, 20], "me": [-1.7, 0.8, -20]}, [S(0, ["mom", "me"], "medium", 0)], set_=DARK, signs=tag("mom", (0, "CHERRY", GREEN), size=0.75))
beat("There's just one problem. My hand slipped.", [face("me", "worried"), D("me", "hide", "w5-0.02")], {"me": [0, 1.4, 0]},
     [S(0, "me", "medium", 8), S("w5", "prop:photo", "close", 0)], set_=DARK, props=[photo(3, x=0, y=-3.4, hide="w7-0.05"), photo(4, x=0, y=-3.4, show="w7-0.05")], sfx=[["boing", "w7-0.05", 0.8]])
beat("Now everybody remembers me with a mustache.",
     [face("me", "neutral"), pose("me", "arms_crossed", "angry", "w6"), D("theo", "wave", 0, face="joy"), face("theo", "joy"), D("lily", "point", "w2", xy=[0, 1.5], face="joy")],
     {"me": [0, 1.6, 0], "theo": [3.4, 0, -20], "lily": [-3.4, 0, 20]}, [S(0, ["theo", "me", "lily"], "medium", 0), S("w5", "me", "close", 0)], set_=FRONT, wear={"me": "mustache"}, sfx=[["boing", "w7", 0.7]])
# ---- Jax
beat("And Jax? He was busy holding that door.",
     [pose("jax", PUSH, "smug", 0, keep=True), face("jax", "smug")], {"jax": [0, 0.8, 0]}, [S(0, "jax", "medium", 0), S("w4", "jax", "medium", 14, height="ground")], set_=FRONT, props=[DOOR])
beat("So guess who else missed the photo.",
     [face("jax", "smug"), face("jax", "worried", "w2"), gasp("jax", "w5", "terror"), D("jax", "fade", "w5", to=0.45, dur=0.8), D("jax", "look", "w4", nod=22)],
     {"jax": [0, 0.8, 0]}, [S(0, "jax", "medium", 0)], set_=FRONT, props=[DOOR], not_shown={"photo": "he starts to disappear"})
beat("Who's Jax? Exactly.",
     [face("jax", "scream"), gasp("jax", 0, "scream"), D("jax", "fade", 0.1, to=1, dur=0.6), face("me", "neutral"), pose("me", "shrug", "smug", "w1"), face("theo", "neutral"), pose("theo", "shrug", "neutral", "w3")],
     {"theo": [3.7, 0.8, -15], "jax": [0, 0.8, 0], "me": [-3.7, 0.8, 15]}, [S(0, ["theo", "jax", "me"], "medium", 0)], set_=FRONT, wear={"me": "mustache"}, faded={"jax": 0.5})
# ---- you
YOU = {"me": [0, 1.2, 0]}
beat("But I can't draw all of you.", [D("me", "hold", 0, item="marker"), face("me", "worried"), face("me", "sad", "w4")], YOU, [S(0, "me", "medium", 8)], look="night", wear={"me": "mustache"})
beat("So comment your name, and I'll remember it.", [face("me", "happy"), D("me", "point", "w2", xy=[0, 14], face="happy"), pose("me", "hips", "joy", "w5")], YOU,
     [S(0, "me", "medium", -8)], look="night", wear={"me": "mustache"}, signs=tag("me", ("w3", "YOUR NAME", GREEN), z=8.3, size=0.55))
beat("Hurry. It's almost midnight.", [gasp("me", 0, "terror"), face("me", "terror")], {"me": [1.7, 1.4, 0]}, [S(0, ["me", "prop:town clock"], "medium", 0)], look="night", wear={"me": "mustache"},
     props=[dict(prop="town_clock_1159", name="town clock", pos=[-2.4, -0.6, 0])], signs=tag("me", (0, "YO_R N_ME", GOLD), ("w3", "Y__R ___E", RED), z=8.5, size=0.65), sfx=[["rise", 0, 0.9]])
beat("Wait. Who are you?", [face("me", "shock"), pose("me", "shrug", "neutral", "w2"), D("me", "look", "w3", nod=-4)], YOU, [S(0, "me", "medium", 0, punch="w2", move="hold")], look="night", wear={"me": "mustache"},
     signs=tag("me", (0, "____", RED), ("w2", "???", RED), z=8.1, size=0.7))
for b in P.beats[D0:D1]:
    b["look"] = "dusk"
for i, w, why in ((0, "photo", "the big town photo is right there"), (15, "plate", "one plate on the table"), (15, "table", "the kitchen table"), (19, "photo", "she runs up to it"), (35, "draw", "she holds the marker")):
    P.beats[i].setdefault("not_shown", {})[w] = why
for i in (10, 24, 25):                    # the spoken countdown must match the numbers on screen
    by_index(P.beats[i])
P.write()
