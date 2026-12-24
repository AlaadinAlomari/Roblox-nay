"""Write plan.json for pigeon_price.  python3 tools/make_plan_pigeon_price.py <clip dir>"""
import sys
from plan_lib import *

names = "mom jax grandma mayor theo nora kai lily ben zoe".split()
P = Plan(sys.argv[1], dict({n: n for n in names}, me="cherry"), "driveway")
beat = P.beat
HOME, FRONT, HALL = "driveway", "school_front", "school_hall"
RED, GOLD, GREEN = "#ef4444", "#facc15", "#22c55e"
CHZ = 8.5                                    # tag height over Cherry's hat


def tag(who, *steps, z=7.2, color=None, size=0.9):
    """Price over a head: tag("mom", (0, 3), ("w8", 2)) = $3, then $2 from word 8."""
    out = []
    for i, (at, v) in enumerate(steps):
        t = v if isinstance(v, str) else "$%d" % v
        low = isinstance(v, int) and v <= 10
        s = dict(text=t, over=who, show=at, z=z, size=size, color=color or (RED if low else GOLD), sfx="ding" if i else "ui_pop")
        if i + 1 < len(steps):
            s["hide"] = steps[i + 1][0]
        out.append(s)
    return out


def bill(name, t0, t1, a, b):                # a dollar bill flying from a to b (x, y, z)
    a, b = [(q[0], q[1], q[2] + 1.3) for q in (a, b)]      # above the tags, so the numbers stay readable
    m = [(p + q) / 2 for p, q in zip(a, b)]
    return dict(prop="dollar_bill", name=name, pos=list(a), scale=1.5, show=t0, hide=t1,
                path=[[0, a[0], a[1], 0, a[2], 0], [t0, a[0], a[1], 0, a[2], 0],
                      [t0 + "+0.2" if isinstance(t0, str) else t0 + 0.2, m[0], m[1], 0, m[2] + 1.4, 0], [t1, b[0], b[1], 0, b[2], 0]])


def pig(id_, at, **kw):
    return dict(dict(id=id_, at=at, style="pigeon", scale=0.75), **kw)


FLAIL = {"arms.swing": [165, 165], "arms.raise": [-40, -40], "head.nod": -10}

# ---- hook
beat("In this town, everyone has a price over their head. Hit zero, and you turn into a pigeon. Forever.",
     [D("zoe", "run", 0, to=[-7, 3.4]), face("zoe", "scream"), D("zoe", "turkey", 0.55, id="z"),
      pose("ben", FLAIL, "terror", 0, keep=True), D("ben", "look", "w5", nod=-25), gasp("ben", "w10", "terror"),
      face("theo", "worried"), face("nora", "worried"), gasp("nora", "w8"), D("ben", "turkey", "w14", id="p"),
      gasp("theo", "w14+0.15")],
     {"theo": [4.4, -1, -15], "ben": [0, 0.8, 0], "nora": [-4.4, -1, 15], "zoe": [7, 3.4, 90]},
     [S(0, "zoe", "medium", 52, follow=True), S("w3", ["theo", "ben", "nora"], "medium", 0), S("w10", "ben", "medium", 14, punch="w11"),
      S("w17", ["theo", "ben", "nora"], "medium", 0, height="high")], set_=FRONT,
     signs=tag("ben", (0, 5), ("w3", 4), ("w5", 3), ("w7", 2), ("w9", 1), ("w11-0.1", 0)) + tag("theo", (0, 40)) + tag("nora", (0, 60)),
     turkeys=[pig("p", [0, 0.8, 20], show="w14", pecks=["w17"]), pig("z", "zoe", show=0.55, hide="w3", trail="zoe")], sfx=[["rise", "w10", 0.6]])
beat("My mom is down to three dollars.", [face("mom", "worried"), D("mom", "look", "w3", nod=-25)], {"mom": [0, 1, 0]},
     [S(0, "mom", "medium", 12)], signs=tag("mom", (0, 3)))
beat("And Jax is walking up to her.",
     [D("jax", "walk", 0, to=[-2.4, 1], stop=True), face("jax", "evil"), face("mom", "terror", "w3"), turn("jax", -35, "w4")],
     {"mom": [2.4, 1, -35], "jax": [-8, 1, -90]},
     [S(0, "jax", "medium", -40, height="ground", follow=True), S("w4", ["mom", "jax"], "medium", 0)], signs=tag("mom", (0, 3)),
     sfx=[["rise", 0, 0.6]])
# ---- how it works
beat("Here's how it works. Say something mean, and you steal their dollars.",
     [face("kai", "happy"), face("nora", "happy"), D("kai", "point", "w4", xy=[-2.6, 0.5], face="angry"), face("nora", "cry", "w6"),
      pose("kai", "hips", "smug", "w9")],
     {"kai": [2.8, 0.5, -30], "nora": [-2.8, 0.5, 30]}, [S(0, ["kai", "nora"], "medium", 0), S("w4", "kai", "medium", 18),
                                                       S("w8-0.1", ["kai", "nora"], "medium", 0)], set_=HALL,
     signs=tag("kai", (0, 50), ("w10", 60)) + tag("nora", (0, 50), ("w8", 40)),
     props=[bill("dollars", "w8", "w10", (-2.8, 1.6, 6.6), (2.8, 1.6, 6.6))])
beat("Theo got called slow. Minus ten.", [face("theo", "sad", "w3"), D("lily", "run", 0, to=[-14, -2.6]), face("lily", "joy")],
     {"theo": [0, 0.5, 5], "lily": [6, -2.6, 90]}, [S(0, "theo", "medium", 0)], set_="park",
     signs=tag("theo", ("w3-0.1", 40), ("w4", 30)), props=[bill("bill", "w4", "w5+0.3", (0, 1.4, 6.4), (-7, 1.4, 9))])
beat("Grandma got called old. Minus twenty.", [face("grandma", "shock", "w2"), pose("grandma", "hips", "angry", "w4")],
     {"grandma": [0, 1, 0]}, [S(0, "grandma", "medium", -12)],
     signs=tag("grandma", (0, 60), ("w4", 40)), props=[bill("bill", "w4", "w5+0.35", (0, 2, 6.4), (-7, 2, 9))])
beat("The mayor read his comments. Pigeon.",
     [D("mayor", "hold", 0, item="phone"), face("mayor", "happy"), face("mayor", "terror", "w3"), D("mayor", "turkey", "w5", id="m")],
     {"mayor": [0, 0.5, 8]}, [S(0, "mayor", "medium", 0), S("w5+0.45", spot(0, 0.5), "medium", 15, height="ground")], set_=FRONT,
     signs=tag("mayor", (0, 500), ("w2", 200), ("w3", 40), ("w4", 0), z=8.6),
     turkeys=[pig("m", [0, 0.5, 10], show="w5")], not_shown={"comments": "he reads them on his phone"})
beat("Jax is mean to everybody. That's how he got to nine hundred.",
     [D("jax", "point", 0.1, xy=[4, 0], face="angry"), face("lily", "cry", "w2"), face("theo", "sad", "w2"),
      pose("jax", "arms_crossed", "smug", "w5")],
     {"theo": [5.4, 0, -25], "lily": [2, 0, -25], "jax": [-3, 1, -40]},
     [S(0, ["theo", "lily", "jax"], "medium", 0), S("w5", "jax", "medium", 5, height="ground", punch="w9")], set_=FRONT,
     signs=tag("jax", (0, 700), ("w3", 800), ("w9", 900)) + tag("lily", (0, 30), ("w3", 20)) + tag("theo", (0, 30), ("w4", 20)),
     props=[bill("bill", "w3", "w5", (2, 1, 6.4), (-3, 2, 6.8))])
# ---- me
beat("Me? I'm at zero. I've always been at zero.",
     [D("me", "wave", 0, face="happy"), D("me", "look", "w2", nod=-25), face("me", "sad", "w3"), pose("me", "shrug", "worried", "w5")],
     {"me": [0, 0.5, 0]}, [S(0, "me", "medium", 0), S("w4", "me", "medium", -18, height="ground")], set_=HALL, life=(0, 1),
     signs=tag("me", ("w1", 0), z=CHZ))
beat("Nobody knows why I'm not a pigeon.", [D("me", "look", "w2", nod=20), pose("me", "think", "worried", "w1")],
     {"me": [0, 0, 0]}, [S(0, "me", "medium", 10)], set_="park", signs=tag("me", (0, 0), z=CHZ),
     turkeys=[pig("a", [3, 2, -60], pecks=["w3"]), pig("b", [-3, 1.6, 60], pecks=["w5"]), pig("c", [-4.6, -1, 40], pecks=["w1"])])
# ---- back to Mom: sunset
M, J = [3, 0.8, -30], [-3, 0.8, 30]
beat("But back to my mom.", [face("mom", "terror"), face("jax", "evil"), pose("jax", "hips", "evil", "w2")], {"mom": M, "jax": J},
     [S(0, ["mom", "jax"], "medium", 0)], signs=tag("mom", (0, 3)) + tag("jax", (0, 900)))
beat("Nice sweater, said Jax. Did the sheep survive? Two dollars.",
     [D("jax", "point", 0.1, xy=[3, 0.8], face="smug"), face("mom", "sad"), pose("mom", "cover", "sad", "w4"), pose("jax", "hips", "laugh", "w7")],
     {"mom": M, "jax": J}, [S(0, "jax", "medium", 25), S("w4", "mom", "medium", -20), S("w8", ["mom", "jax"], "medium", 0)],
     signs=tag("mom", (0, 3), ("w8", 2)) + tag("jax", (0, 900), ("w9", 901)),
     props=[bill("dollars", "w8", "w9+0.3", (3, 1.8, 6.6), (-3, 1.8, 6.8))], not_shown={"sheep": "a joke about Mom's wool sweater"})
beat("Your cookies taste like homework. One dollar.",
     [D("mom", "hold", 0, item="cookie"), face("mom", "sad"), face("mom", "cry", "w4"), face("jax", "evil")],
     {"mom": M, "jax": J}, [S(0, "mom", "medium", -10), S("w4", ["mom", "jax"], "medium", 0)],
     signs=tag("mom", (0, 2), ("w5", 1)) + tag("jax", (0, 901), ("w6", 902)),
     props=[bill("dollar", "w5", "w6+0.3", (3, 1.8, 6.6), (-3, 1.8, 6.8))], not_shown={"homework": "Jax's joke about how the cookie tastes"})
beat("Mom looked at me and went, coo.",
     [face("mom", "sad"), face("me", "worried"), gasp("me", "w6+0.15"), face("mom", "dizzy", "w5"), D("mom", "hop", "w6"),
      pose("mom", {"arms.raise": [48, 48], "head.nod": -12}, "dizzy", "w6")],
     {"mom": [2.4, 0.8, -25], "me": [-2.6, 0.8, 25]}, [S(0, ["mom", "me"], "medium", 0), S("w5", "mom", "medium", 8, punch="w6")],
     signs=tag("mom", (0, 1)), sfx=[["boing", "w6", 0.6]])
beat("One more mean word, and she's gone.", [face("mom", "terror"), face("jax", "evil"), D("jax", "look", "w1", nod=5), gasp("mom", "w5", "terror")],
     {"mom": M, "jax": J}, [S(0, "jax", "close", 10), S("w4", "mom", "medium", 0)], signs=tag("mom", (0, 1)),
     sfx=[["rise", 0, 0.7]])
beat("So I jumped in front of her.", [D("me", "jump", "w2-0.1", dx=5.6, dy=0, height=3), face("me", "angry"), face("mom", "shock", "w2"),
                                       turn("me", 25, "w5")],
     {"mom": [3.4, -1.6, 0], "me": [-6, 2, -30], "jax": [-6.6, -1.6, 40]}, [S(0, ["mom", "me"], "wide", 0, height="ground")],
     sfx=[["whoosh", "w2", 0.8]])
K = {"mom": [4.8, -1.4, -20], "me": [1.8, 1, -25], "jax": [-3.4, 1, 35]}
beat("Pick on me, I said. Jax laughed.", [pose("me", "hips", "angry", 0), pose("jax", "hips", "joy", "w5"), face("mom", "worried")],
     K, [S(0, "me", "medium", 12), S("w5", "jax", "medium", -10)], signs=tag("jax", ("w5", 902)))
beat("You're weird. Nothing happened.", [D("jax", "point", 0, xy=[1.8, 1], face="evil"), face("me", "neutral"), D("me", "look", "w2", nod=-25),
                                          pose("me", "shrug", "neutral", "w3")],
     K, [S(0, ["me", "jax"], "medium", 0), S("w2", "me", "medium", 0)], signs=tag("me", (0, 0), z=CHZ))
beat("Your hat is a dessert. Still zero.", [face("me", "shock"), D("me", "look", "w1", nod=-15), pose("me", "arms_crossed", "smug", "w5"), face("jax", "angry")],
     K, [S(0, "me", "close", -10), S("w5", "me", "medium", 0)], signs=tag("me", ("w5", 0), z=CHZ))
beat("But his number was dropping. Five hundred. Ten.",
     [face("jax", "smug"), D("jax", "look", "w2", nod=-25), face("jax", "shock", "w3"), gasp("jax", "w5", "terror")],
     {"jax": [0, 1, 0]}, [S(0, "jax", "medium", 0), S("w5", "jax", "medium", 15, height="ground")],
     signs=tag("jax", (0, 902), ("w2", 800), ("w4", 700), ("w5", 500), ("w7", 10)),
     props=[bill("bill%d" % i, "w%d" % (i + 3), "w%d" % (i + 4), (0, 2, 6.4), ((-6, 6)[i % 2], 2, 10)) for i in range(4)])
beat("Every mean word has to cost somebody. And I had nothing to take.",
     [face("jax", "terror"), face("mom", "worried"), face("me", "neutral"), pose("me", "shrug", "happy", "w8")],
     K, [S(0, ["me", "jax"], "medium", 0), S("w7", "me", "medium", 14)], signs=tag("jax", (0, 10)) + tag("me", (0, 0), z=CHZ))
beat("Then Mom turned my tag around. It didn't say zero. It said, free.",
     [pose("mom", {"rarm.swing": 165, "head.nod": -20}, "shock", "w2", keep=True), face("me", "shock", "w3"), D("me", "look", "w3", nod=-25),
      face("mom", "joy", "w12"), pose("me", "both_arms_up", "joy", "w12+0.1", keep=True)],
     {"mom": [3.4, 0, -20], "me": [-1.8, 1, 0]}, [S(0, ["mom", "me"], "medium", 0), S("w10", "me", "medium", 0, punch="w12")],
     signs=tag("me", (0, 0), ("w5", "..."), ("w12", "FREE"), z=8.0, color=GREEN), sfx=[["sparkle", "w12", 0.8]], not_shown={"tag": "the price sign over her head"})
beat("You can't steal from somebody who's free.", [pose("me", "hips", "smug", 0), face("jax", "shock"), face("mom", "joy")],
     {"mom": [4.6, -0.6, -20], "me": [1, 1, -10], "jax": [-3.8, 1, 35]}, [S(0, ["mom", "me", "jax"], "medium", 0), S("w4", "me", "medium", -15, height="ground")],
     signs=tag("me", (0, "FREE"), z=CHZ, color=GREEN))
beat("Jax had one dollar left.", [face("jax", "terror"), gasp("jax", "w2", "terror")], {"jax": [0, 1, 0]}, [S(0, "jax", "medium", 8)],
     signs=tag("jax", (0, 1)))
beat("Walk away, I told him. He didn't.", [D("me", "point", 0.1, xy=[-8, 3], face="neutral"), pose("jax", "hips", "angry", "w5")],
     K, [S(0, ["me", "jax"], "medium", 0), S("w5", "jax", "close", -8)], signs=tag("jax", (0, 1)), not_shown={"walk": "Jax refuses to walk"})
beat("You smell like. Poof.", [D("jax", "point", 0, xy=[4, 2], face="evil"), D("jax", "turkey", "w3", id="j")], {"jax": [0, 1, 15]},
     [S(0, "jax", "medium", 0)], signs=tag("jax", (0, 1), ("w2+0.1", 0)) , turkeys=[pig("j", [0, 1, 15], show="w3")],
     sfx=[["whoosh", "w3", 0.6]])
beat("Every dollar he stole flew back home.",
     [face("theo", "shock"), face("grandma", "shock"), face("lily", "shock"), pose("grandma", "both_arms_up", "joy", "w4"),
      pose("theo", "both_arms_up", "joy", "w5"), pose("lily", "both_arms_up", "joy", "w5+0.15")],
     {"theo": [5.6, 0.5, -10], "grandma": [0, 0.5, 0], "lily": [-5.6, 0.5, 10]}, [S(0, ["theo", "grandma", "lily"], "medium", 0)], set_=FRONT,
     signs=tag("theo", (0, 20), ("w5", 90)) + tag("grandma", (0, 40), ("w4", 95)) + tag("lily", (0, 20), ("w5+0.2", 80)),
     props=[bill("dollar%d" % i, i * 0.12, "w%d" % (3 + i % 4), (x0, 2.4, 12), (x1, 1.6, 6.6))
            for i, (x0, x1) in enumerate(((8, 5.6), (2, 0), (-8, -5.6), (4, 5.6), (-3, 0), (-5, -5.6)))],
     not_shown={"home": "back to the people they were stolen from", "flew": "the dollar bills fly"})
beat("The mayor came back.", [D("mayor", "unturkey", "w2", id="m"), pose("mayor", "both_arms_up", "joy", "w2+0.15")], {"mayor": [0, 0.5, 0]},
     [S(0, spot(0, 0.5), "medium", 0)], set_=FRONT, turkeys=[pig("m", [0, 0.5, 10], hide="w2")])
beat("Mom hit one hundred.", [pose("mom", "both_arms_up", "joy", "w1"), face("me", "joy"), D("me", "hop", "w2")],
     {"mom": [2.6, 1, -5], "me": [-2.8, 0.6, 10]}, [S(0, ["mom", "me"], "medium", 0)],
     signs=tag("mom", (0, 60), ("w2", 100)), sfx=[["sparkle", "w2", 0.7]])
# ---- the windowsill
SILL = dict(pos=[7, -8.9, 2.9], size=[5.4, 1.5, 0.3], color="#ffffff", name="windowsill")
JP = pig("j", [7, -8.8, 10], z=3.2, scale=0.7)
beat("And Jax? He lives on my windowsill now.", [], {}, [S(0, spot(7, -8.8), "medium", 10), S("w4", spot(7, -8.8), "medium", 18, punch="w6")], set_="bedroom", props=[SILL],
     turkeys=[dict(JP, pecks=["w4"])], not_shown={"jax": "he is the pigeon on the windowsill"})
beat("This morning, I gave him a crumb.", [D("me", "hold", 0, item="cookie"), face("me", "happy")], {"me": [3.6, -7, -50]},
     [S(0, "me", "medium", 14), S("w4-0.1", spot(7, -8.8), "medium", 12)], set_="bedroom", props=[SILL, dict(prop="crumb", name="crumb", scale=1.7, pos=[5.7, -8.5, 3.2], show="w4")],
     turkeys=[dict(JP, pecks=["w5"])], not_shown={"gave": "the crumb lands in front of him"})
beat("He looked me in the eye and said, coo.", [face("me", "neutral")], {"me": [3.6, -7, -50]},
     [S(0, spot(7, -8.8), "medium", 10), S("w7", spot(7, -8.8), "medium", 20, height="ground", punch="w8")], set_="bedroom", props=[SILL],
     turkeys=[dict(JP, pecks=["w8"])])
beat("Rude.", [pose("me", "hands_on_head", "shock", 0)], {"me": [3.6, -7, 0]}, [S(0, "me", "close", 0)], set_="bedroom", props=[SILL])
for b in P.beats[10:26]:
    b["look"] = "dusk"
P.write()
