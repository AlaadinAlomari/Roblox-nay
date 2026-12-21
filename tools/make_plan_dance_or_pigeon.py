"""Write plan.json for dance_or_pigeon.  python3 make_plan_dance_or_pigeon.py <clip dir>

Needs the dance verb and the boombox prop from engine-changes/town-story-engine.patch."""
import json, sys

clip = sys.argv[1]
script = open(clip + "/script.txt").read().split()

cast = {"me": "cherry", "jax": "jax", "nora": "nora", "mom": "mom", "mayor": "mayor", "grandma": "grandma",
        "kid1": "theo", "kid2": "ben", "kai": "kai", "lily": "lily", "zoe": "zoe", "remy": "remy", "tess": "tess",
        "skye": "skye", "dex": "dex", "ivy": "ivy"}

B = []


def beat(text, set_, place, do, **kw):
    b = dict(text=text, set=set_, place=place, do=do)
    b.update(kw)
    B.append(b)


def S(at, on, size="medium", az=0, **kw):
    d = dict(at=at, on=on, size=size, az=az)
    d.update(kw)
    return d


def dance(who, style="groove", at=0, until=None, face=None):
    d = {"who": who, "do": "dance", "style": style, "at": at}
    if until is not None:
        d["until"] = until
    if face:
        d["face"] = face
    return d


def pigeon(who, id_, at, walk=None, pecks=None):
    """`who` poofs into a pigeon at `at` (the pigeon shows at their spot)."""
    tk = {"id": id_, "style": "pigeon", "scale": 0.35, "at": who, "show": at}
    if walk:
        tk["walk"] = walk
    if pecks:
        tk["pecks"] = pecks
    return {"who": who, "do": "turkey", "id": id_, "at": at}, tk


CREW = dict(n=9, cols=3, gap=4.3, row=3.4, back=3.6, loop="mix")   # a dancing crowd behind a leader
BOX = {"prop": "boombox", "name": "boombox"}


def box(x, y, yaw=0, **kw):
    d = dict(BOX, pos=[x, y, 0], yaw=yaw)
    d.update(kw)
    return d


# ---- hook: the whole park dances; one kid stops for a breath and poofs into a pigeon
d1, t1 = pigeon("kid1", "p1", "w11", walk=[["w11+0.5", 2.5, 3.5]], pecks=["w11+1.2"])
beat("In this town, if you stop dancing, you turn into a pigeon.", "park",
     {"kid1": [-3.5, 1.5, 0], "kai": [3, -3.5, 0]},
     [{"who": "kid1", "do": "jump", "dx": 3.5, "dy": 0, "height": 1.2, "at": 0},
      dance("kid1", "groove", "w1", "w5", "joy"),
      {"who": "kid1", "do": "pose", "pose": "hands_on_head", "face": "worried", "at": "w5"},
      {"who": "kid1", "do": "face", "face": "shock", "at": "w9"},
      dance("kai", "roof", 0, face="joy"), d1],
     turkeys=[t1], followers=[dict(CREW, leader="kai")], life=[0, 0])
# ---- the boombox
beat("The music comes from Jax's giant boombox, and it never stops.", "school_front",
     {"jax": [6, 0.5, -15]},
     [dance("jax", "roof", 0, face="smug")],
     props=[box(-2, -3, 10)], followers=[dict(CREW, leader="jax", n=6)], life=[0, 0])
# ---- the world
d2, t2 = pigeon("kid2", "p2", "w9", pecks=["w9+0.6"])
beat("One kid sneezed in the middle of a spin. Pigeon.", "school_hall",
     {"kid2": [0, 0.5, 0]},
     [dance("kid2", "spin", 0, "w6", "joy"),
      {"who": "kid2", "do": "face", "face": "shock", "at": "w2-0.2"},
      {"who": "kid2", "do": "nod", "at": "w2"},
      {"who": "kid2", "do": "face", "face": "dizzy", "at": "w6"}, d2],
     turkeys=[t2], life=[2, 1])
d3, t3 = pigeon("grandma", "p3", "w7", pecks=["w7+0.6"])
beat("A grandma stopped to tie her shoe. Pigeon.", "school_front",
     {"grandma": [0, 0.5, 15]},
     [dance("grandma", "disco", 0, "w2", "joy"),
      {"who": "grandma", "do": "pose", "pose": {"torso.pitch": 42, "head.nod": 18, "larm.swing": 60, "rarm.swing": 60},
       "face": "neutral", "at": "w2", "keep": True}, d3],
     turkeys=[t3], life=[2, 0])
d4, t4 = pigeon("mayor", "p4", "w6", walk=[["w8", 1.5, 2.5]], pecks=["w9", "w11"])
beat("The mayor stopped to answer his phone. Now he lives in the park.", "park",
     {"mayor": [-1, 0.5, 10]},
     [dance("mayor", "groove", 0, "w2", "happy"),
      {"who": "mayor", "do": "hold", "item": "phone", "face": "talk", "at": "w2", "until": "w6"}, d4],
     turkeys=[t4], life=[2, 1])
# ---- me
beat("Problem is, I'm the worst dancer in town. Seriously, the worst.", "school_front",
     {"me": [0, 1, 0], "nora": [-5, -1.5, 30], "kai": [5, -1.5, -30]},
     [dance("me", "flail", 0, face="grin"),
      {"who": "nora", "do": "face", "face": "shock", "at": "w4"},
      {"who": "kai", "do": "pose", "pose": "facepalm", "at": "w8"},
      dance("nora", "groove", 0), dance("kai", "disco", 0, "w8")],
     life=[1, 0])
beat("My arms go left, my legs go right, and then I fall.", "school_front",
     {"me": [0, 1, 0]},
     [dance("me", "flail", 0, "w9", "grin"),
      {"who": "me", "do": "fall", "face": "dizzy", "at": "w10"}],
     life=[1, 0])
# ---- the loophole
beat("Fun fact nobody remembers: if the music ever stops, every pigeon turns back.", "park",
     {"jax": [5.5, 0, -20]},
     [dance("jax", "roof", 0, face="smug")],
     props=[box(-1, -3, 0)],
     turkeys=[{"id": "q%d" % i, "style": "pigeon", "scale": 0.35, "at": [x, y, yw], "pecks": [p]}
              for i, (x, y, yw, p) in enumerate([(-4, 2.5, 30, "w2"), (-1.5, 3.5, -20, "w5"), (1.5, 2.8, 60, "w8"),
                                                  (-6.5, 1, 90, "w11")])],
     signs=[{"text": "FUN FACT", "pos": [0, -1, 8.2], "show": 0, "hide": "w4"},
            {"text": "NO MUSIC = HUMAN AGAIN", "pos": [0, -1, 8.2], "show": "w5"}],
     not_shown={"stops": "the sign says it: nobody has seen the music stop yet"})
beat("But nobody has ever seen it stop.", "park",
     {"jax": [4, 0.5, -20]},
     [dance("jax", "roof", 0, face="evil")],
     props=[box(-2, -2.5, 10)], life=[1, 1])
# ---- the cafeteria dance
beat("Then Jax threw a dance in the cafeteria and played the longest song in the world.", "cafeteria",
     {"jax": [5, -2, -20], "me": [-3, 2, 15]},
     [dance("jax", "roof", 0, face="evil"), dance("me", "flail", "w5", face="worried")],
     props=[box(0, -5, 0)], followers=[dict(CREW, leader="me", n=6)], life=[0, 0])
beat("Ten hours long.", "cafeteria",
     {"jax": [4.5, -2, -15]},
     [dance("jax", "roof", 0, face="smug")],
     props=[box(0, -5, 0)], signs=[{"text": "10 HOURS", "pos": [0, -5, 8.6], "show": "w0"}], life=[0, 0])
beat("My best friend Nora is the best dancer in school.", "cafeteria",
     {"nora": [0, 1, 0]},
     [dance("nora", "disco", 0, face="joy")],
     followers=[dict(CREW, leader="nora", n=6)], life=[0, 0])
beat("She danced for two hours straight.", "cafeteria",
     {"nora": [0, 1, 0]},
     [dance("nora", "groove", 0, face="happy"), {"who": "nora", "do": "face", "face": "worried", "at": "w4"}],
     signs=[{"text": "2 HOURS", "pos": [0, -3, 8.2], "show": "w3"}], life=[0, 1])
d5, t5 = pigeon("nora", "p5", "w5", pecks=["w5+0.5"])
beat("Then her legs gave up. Pigeon.", "cafeteria",
     {"nora": [-1.5, 1, 10], "me": [3, 0.5, -20]},
     [dance("nora", "groove", 0, "w2", "pain"),
      {"who": "nora", "do": "pose", "pose": {"torso.pitch": 30, "larm.swing": 40, "rarm.swing": 40, "head.nod": 12},
       "face": "dizzy", "at": "w2", "keep": True},
      dance("me", "flail", 0, face="worried"),
      {"who": "me", "do": "face", "face": "shock", "at": "w5"}, d5],
     turkeys=[t5], life=[0, 0])
# ---- mom
beat("Mom came to pick me up and got stuck dancing too.", "cafeteria",
     {"mom": [-9, 1.5, -90], "me": [3, 0.5, 0]},
     [{"who": "mom", "do": "walk", "to": [-1.5, 1.5], "at": 0},
      {"who": "mom", "do": "face", "face": "happy", "at": 0},
      {"who": "mom", "do": "wave", "at": "w4"},
      dance("mom", "groove", "w7", face="shock"),
      dance("me", "flail", 0, face="worried")],
     life=[0, 1])
d6, t6 = pigeon("mom", "p6", "w4", pecks=["w4+0.6"])
beat("She lasted one minute. Pigeon.", "cafeteria",
     {"mom": [0, 1, 0], "me": [4, 0, -25]},
     [dance("mom", "groove", 0, "w3", "pain"),
      {"who": "mom", "do": "face", "face": "dizzy", "at": "w3"},
      dance("me", "flail", 0, face="worried"),
      {"who": "me", "do": "face", "face": "cry", "at": "w4"}, d6],
     turkeys=[t6], signs=[{"text": "1 MINUTE", "pos": [0, -3, 8.2], "show": "w1"}], life=[0, 0])
# ---- jax
beat("Jax just laughed behind his boombox.", "cafeteria",
     {"jax": [3.5, -6.5, -20]},
     [dance("jax", "roof", 0, face="joy")],
     props=[box(-0.5, -4, 0)], life=[0, 0])
beat("Who's next?", "cafeteria",
     {"jax": [3.5, -2, -10]},
     [{"who": "jax", "do": "point", "xy": [0, 10], "face": "evil", "at": 0}],
     props=[box(-1.5, -5, 0)], life=[0, 0])
beat("Everybody was getting tired. Even me. My feet were on fire.", "cafeteria",
     {"me": [0, 1, 0]},
     [dance("me", "flail", 0, face="pain"), {"who": "me", "do": "face", "face": "cry", "at": "w5"}],
     followers=[dict(CREW, leader="me", n=9)], life=[0, 0])
# ---- the reveal
beat("That's when I realized my dancing was so bad, it was dangerous.", "cafeteria",
     {"me": [0, 1, 0], "kai": [3.5, 0, -30]},
     [dance("me", "flail", 0, face="sus"),
      {"who": "me", "do": "face", "face": "shock", "at": "w3"},
      dance("kai", "disco", 0, "w10"),
      {"who": "kai", "do": "fall_back", "at": "w11"},
      {"who": "me", "do": "face", "face": "smug", "at": "w11+0.4"}],
     life=[0, 0])
beat("So I did the worst dance this town has ever seen.", "cafeteria",
     {"me": [0, 1, 0]},
     [dance("me", "flail", 0, face="evil")],
     followers=[dict(CREW, leader="me", n=9)], life=[0, 0])
beat("Arms everywhere. Legs everywhere.", "cafeteria",
     {"me": [0, 1, 0]},
     [dance("me", "flail", 0, face="grin")],
     shots=[S(0, "me", "close", 15), S("w2", "me", "wide", -20, height="ground")], life=[0, 1])
# ---- the climax
beat("I spun across the floor, tripped, and crashed right into the boombox.", "cafeteria",
     {"me": [-9, 2, 90], "jax": [6, -1, -40]},
     [dance("me", "spin", 0, "w4", "joy"),
      {"who": "me", "do": "run", "to": [-2, 0], "at": 0},
      {"who": "me", "do": "fall", "face": "dizzy", "at": "w5", "direction": 1},
      dance("jax", "roof", 0, "w7", "smug"),
      {"who": "jax", "do": "shock", "at": "w8"},
      {"who": "me", "do": "sfx", "name": "metal_heavy", "gain": 0.9, "at": "w8"}],
     props=[box(0, -4.5, 0, path=[[0, 0, -4.5, 0, 0, 0], ["w8", 0, -4.5, 0, 0, 0],
                                   ["w8+0.35", 0.5, -6.5, 15, 1.2, -60], ["w8+0.6", 1, -7.5, 20, 0, -90]])],
     life=[0, 0])
beat("The music stopped.", "cafeteria",
     {"jax": [4, -1, -30], "me": [-2.5, 1.5, 20]},
     [{"who": "jax", "do": "pose", "pose": "hands_on_head", "face": "terror", "at": "w1"},
      {"who": "me", "do": "face", "face": "shock", "at": 0}],
     props=[box(0, -6, 20)], life=[0, 0],
     sfx=[["ui_scratch", "w0", 0.8]])
# ---- everybody comes back
POP = [("kai", -6, -1), ("lily", -3, 2), ("zoe", 0, -2), ("remy", 3, 2), ("tess", 6, -1), ("skye", -4.5, -5),
       ("dex", 1.5, -5.5), ("ivy", 5, -5)]
beat("Three hundred pigeons popped back into people.", "cafeteria",
     {k: [x, y, 0] for k, x, y in POP},
     [{"who": k, "do": "unturkey", "id": "b%d" % i, "at": "w4+%.2f" % (0.07 * i)} for i, (k, x, y) in enumerate(POP)]
     + [{"who": k, "do": "pose", "pose": "both_arms_up", "face": "joy", "at": "w4+%.2f" % (0.07 * i + 0.1)}
        for i, (k, x, y) in enumerate(POP)],
     turkeys=[{"id": "b%d" % i, "style": "pigeon", "scale": 0.35, "at": [x, y, 0], "hide": "w4+%.2f" % (0.07 * i),
               "pecks": ["w%d" % (i % 3)]} for i, (k, x, y) in enumerate(POP)],
     life=[0, 0])
beat("Mom. Nora. Even the mayor, still holding his phone.", "cafeteria",
     {"mom": [-4, 1, 15], "nora": [0, 0, 0], "mayor": [4, 1, -15]},
     [{"who": "mom", "do": "unturkey", "id": "m1", "at": "w0"},
      {"who": "mom", "do": "face", "face": "joy", "at": "w0"},
      {"who": "nora", "do": "unturkey", "id": "m2", "at": "w1"},
      {"who": "nora", "do": "pose", "pose": "both_arms_up", "face": "joy", "at": "w1"},
      {"who": "mayor", "do": "unturkey", "id": "m3", "at": "w3"},
      {"who": "mayor", "do": "hold", "item": "phone", "face": "talk", "at": "w3"}],
     turkeys=[{"id": "m%d" % (i + 1), "style": "pigeon", "scale": 0.35, "at": [x, y, 0], "hide": h}
              for i, (x, y, h) in enumerate([(-4, 1, "w0"), (0, 0, "w1"), (4, 1, "w3")])],
     life=[0, 0])
beat("Jax ran over to fix his boombox.", "cafeteria",
     {"jax": [7, 2, -90]},
     [{"who": "jax", "do": "run", "to": [2.5, -2.5], "at": 0},
      {"who": "jax", "do": "face", "face": "furious", "at": 0}],
     props=[box(0, -6, 20)], life=[0, 0])
beat("So I walked over and pressed play for him.", "cafeteria",
     {"me": [-7, 1, -90], "jax": [2.5, -2.5, 30]},
     [{"who": "me", "do": "walk", "to": [-2.5, -2], "at": 0},
      {"who": "me", "do": "face", "face": "smug", "at": 0},
      {"who": "jax", "do": "face", "face": "angry", "at": 0},
      {"who": "me", "do": "point", "xy": [0, -6], "face": "smug", "at": "w5"},
      {"who": "me", "do": "sfx", "name": "ui_toggle", "gain": 0.8, "at": "w5"}],
     props=[box(0, -6, 20)], life=[0, 0])
d7, t7 = pigeon("jax", "p7", "w4", pecks=["w4+0.6", "w4+1.2"])
beat("He forgot to dance. Pigeon.", "cafeteria",
     {"jax": [2.5, -1, 0], "me": [-3, 1, 15]},
     [{"who": "jax", "do": "face", "face": "shock", "at": "w2"},
      dance("me", "flail", 0, face="joy"), d7],
     props=[box(-1, -6, 20)], turkeys=[t7], followers=[dict(CREW, leader="me", n=6)], life=[0, 0])

# ---------------------------------------------------------------- fixes from make_video.py check (round 1)
for b in B:
    for fd in b.get("followers", []):
        fd.update(gap=5.2, row=4.4, back=4.5)
LYING = [[0, 1, -5.6, 20, 0, -90]]                   # the boombox after the crash, on its back
B[0]["place"]["kai"] = [6.5, -4, 0]
B[0]["shots"] = [S(0, "kid1", "medium", -30, follow=True, amount=0.5), S("w6", "kid1", "close", 10),
                 S("w10+0.3", "kid1", "wide", 0, height="ground")]
B[2]["life"] = [2, 0]
B[4]["shots"] = [S(0, "mayor", "medium", 15), S("w6-0.1", "mayor", "wide", -15, height="ground")]
B[5]["place"].update(nora=[-5, -1.5, 20], kai=[5, -1.5, -20])
B[5]["shots"] = [S(0, "me", "medium", 0), S("w4", ["me", "nora", "kai"], "wide", 0), S("w8", "kai", "medium", 0)]
B[9]["place"]["me"] = [-4, 2.5, 15]
B[9]["place"]["jax"] = [5.5, -3, -20]
B[9]["props"] = [box(1, -6.5, 0)]
B[11]["shots"] = [S(0, "nora", "medium", 10), S("w5", "nora", "wide", -15)]
B[13]["shots"] = [S(0, "nora", "medium", 0), S("w5-0.1", ["nora", "me"], "wide", 0)]
B[13]["not_shown"] = {"gave": "'her legs gave up' = she drops to the floor, dizzy"}
B[15]["shots"] = [S(0, "mom", "medium", 0), S("w3", ["mom", "me"], "wide", 0)]
B[16]["shots"] = [S(0, ["jax", "prop:boombox"], "medium", 0, world_az=True), S("w3", "jax", "close", 0)]
B[18]["shots"] = [S(0, "me", "medium", 0), S("w4", "me", "close", 15), S("w7", "me", "wide", -10)]
B[19]["place"]["kai"] = [4.8, 0, -30]
B[19]["shots"] = [S(0, "me", "medium", 0), S("w5", "me", "close", 10), S("w10", ["me", "kai"], "wide", 0, world_az=True)]
B[22]["place"] = {"me": [-9, 0.5, -90], "jax": [7, -6, -40]}
B[22]["do"][1]["to"] = [-4.5, -1.5]
B[22]["props"] = [box(0, -3.5, 0, path=[[0, 0, -3.5, 0, 0, 0], ["w8", 0, -3.5, 0, 0, 0],
                                         ["w8+0.35", 0.5, -5.5, 15, 1.2, -60]] + [["w8+0.6"] + LYING[0][1:]])]
B[22]["shots"] = [S(0, "me", "medium", 0, follow=True), S("w5-0.2", "me", "wide", 20, height="ground"),
                  S("w8-0.1", ["me", "prop:boombox"], "wide", 0, world_az=True)]
B[23]["props"] = [box(1, -7.5, 20, path=LYING)]
B[26]["props"] = [box(1, -7.5, 20, path=LYING)]
POP2 = {"ivy": [6.5, -5.5, 0]}
B[24]["place"].update(POP2)
B[24]["shots"] = [S(0, ["lily", "zoe", "remy"], "wide", 0, world_az=True),
                  S("w4", ["kai", "tess", "skye", "ivy"], "wide", 0, height="high", world_az=True)]
B[25]["shots"] = [S(0, "mom", "medium", 0), S("w1", "nora", "medium", 0), S("w3", "mayor", "medium", 0)]
B[26]["shots"] = [S(0, "jax", "medium", 10, follow=True), S("w4", ["jax", "prop:boombox"], "wide", 0, world_az=True)]
B[27]["shots"] = [S(0, "me", "medium", 20, follow=True), S("w5", ["me", "prop:boombox"], "wide", 0, world_az=True)]
B[28]["props"] = [box(5.5, -5.5, -20)]
B[28]["followers"] = []
B[28]["place"].update(lily=[-8, -3, 10], zoe=[-4, -6, 0], remy=[0.5, -6.5, 0])
B[28]["do"] += [dance("lily", "groove", 0, face="joy"), dance("zoe", "disco", 0, face="joy"),
                dance("remy", "roof", 0, face="joy")]

# ---------------------------------------------------------------- round 2
B[9]["place"]["jax"] = [6.5, -1, -20]
B[19]["place"]["kai"] = [5.8, 0.5, -30]
B[22]["shots"] = [S(0, "me", "medium", 90, follow=True, world_az=True), S("w5-0.2", "me", "wide", 60, height="ground", world_az=True),
                  S("w8-0.1", ["me", "prop:boombox"], "wide", 20, world_az=True)]
B[26]["place"]["jax"] = [11, -5, 90]
B[26]["do"][0]["to"] = [4, -6.5]
B[26]["shots"] = [S(0, "jax", "medium", -90, follow=True, world_az=True), S("w4", ["jax", "prop:boombox"], "wide", -30, world_az=True)]
B[27]["do"][0]["to"] = [-2.5, -4.5]
B[27]["do"][3]["xy"] = [1, -7.5]
B[27]["shots"] = [S(0, "me", "medium", 90, follow=True, world_az=True), S("w5", ["me", "prop:boombox"], "wide", 60, world_az=True)]
B[28]["place"].update(zoe=[-5, -6.5, 0], remy=[-0.5, -9, 0])
B[28]["shots"] = [S(0, "jax", "medium", 0), S("w4", ["me", "lily", "zoe", "remy"], "wide", 0, height="high", world_az=True)]

# ---------------------------------------------------------------- round 3
B[9]["place"]["jax"] = [7.5, 0.5, -20]
B[22]["shots"] = [S(0, "me", "medium", -90, follow=True, world_az=True), S("w5-0.2", "me", "wide", -60, height="ground", world_az=True),
                  S("w8-0.1", ["me", "prop:boombox"], "wide", -20, world_az=True)]
B[26]["shots"] = [S(0, "jax", "medium", 90, follow=True, world_az=True), S("w4", ["jax", "prop:boombox"], "wide", 30, world_az=True)]
B[27]["shots"] = [S(0, "me", "medium", -90, follow=True, world_az=True), S("w5", ["me", "prop:boombox"], "wide", -60, world_az=True)]

# ---------------------------------------------------------------- round 4
B[27]["do"].insert(3, {"who": "me", "do": "turn", "yaw": -25, "at": "w4"})
B[27]["shots"] = [S(0, "me", "medium", -122, follow=True, world_az=True), S("w5", ["me", "prop:boombox"], "wide", -10, world_az=True)]

# ---------------------------------------------------------------- round 5
B[27]["place"] = {"me": [-8.5, -2.5, -90], "jax": [4.5, -5, 40]}
B[27]["do"][0]["to"] = [-2.5, -3.5]
B[27]["shots"][0] = S(0, "me", "medium", -100, follow=True, world_az=True)

# ---------------------------------------------------------------- round 6 (after the first rendered frames)
# dancing needs the whole body in frame: no close-ups, and every dance line gets planned shots
W = dict(world_az=True)
B[0]["shots"] = [S(0, "kid1", "medium", -30, follow=True, amount=0.5), S("w5", ["kid1", "kai"], "wide", 0, **W),
                 S("w10+0.3", "kid1", "wide", 0, height="ground")]
B[1]["shots"] = [S(0, "jax", "medium", 15), S("w5", ["jax", "prop:boombox"], "wide", 0, **W)]
B[2]["shots"] = [S(0, "kid2", "wide", 0), S("w5", "kid2", "medium", 15), S("w9-0.1", "kid2", "wide", -10, height="ground")]
B[3]["shots"] = [S(0, "grandma", "medium", 10), S("w2", "grandma", "wide", -25),
                 S("w7-0.1", "grandma", "wide", 0, height="ground")]
B[6]["shots"] = [S(0, "me", "medium", 0), S("w4", "me", "wide", -20), S("w9-0.2", "me", "wide", 25, height="ground")]
B[7]["shots"] = [S(0, ["jax", "prop:boombox"], "wide", 0, **W), S("w6", ["jax", "prop:boombox"], "wide", -25, **W)]
B[8]["shots"] = [S(0, ["jax", "prop:boombox"], "medium", 0, **W), S("w4", "jax", "medium", -20)]
B[9]["shots"] = [S(0, ["jax", "prop:boombox"], "wide", 0, **W), S("w5", "me", "medium", 10),
                 S("w10", ["me", "jax"], "wide", 0, height="high", **W)]
B[10]["shots"] = [S(0, ["jax", "prop:boombox"], "wide", 0, **W)]
B[12]["shots"] = [S(0, "nora", "medium", -10), S("w3", "nora", "wide", 15)]
B[14]["shots"] = [S(0, "mom", "medium", -40, follow=True), S("w7", ["mom", "me"], "wide", 0, **W)]
B[17]["shots"] = [S(0, "jax", "medium", 0)]
B[20]["shots"] = [S(0, "me", "wide", 0), S("w5", "me", "medium", -20), S("w8", "me", "wide", 30, height="high")]
B[23]["shots"] = [S(0, ["jax", "prop:boombox"], "wide", 0, **W), S("w2", "jax", "medium", 0)]
for b in B:
    for sh in b.get("shots", []):
        if sh["size"] == "close":
            sh["size"] = "medium"
    for tk in b.get("turkeys", []):
        if tk.get("style") == "pigeon":
            tk["scale"] = 0.45

B[14]["do"].insert(3, {"who": "mom", "do": "turn", "yaw": 15, "at": "w6"})

# ---------------------------------------------------------------- round 7 (after the draft stills)
# a deep bend drops the body's centre under the floor line and the renderer digs a pit: keep bends shallow
B[3]["do"][1]["pose"] = {"torso.pitch": 24, "head.nod": 16, "larm.swing": 50, "rarm.swing": 50}
B[13]["do"][1] = {"who": "nora", "do": "sit", "on": "floor", "face": "dizzy", "at": "w2"}
B[7]["shots"][1] = S("w6", ["jax", "prop:boombox"], "wide", 20, **W)          # a park tree hid the sign
B[14]["place"]["mom"] = [-9, 3, -90]
B[14]["do"][0]["to"] = [-1.5, 2]
B[14]["shots"][0] = S(0, "mom", "medium", -70, follow=True, **W)               # was inside the serving counter
B[26]["place"]["jax"] = [11, 0.5, 90]
B[26]["do"][0]["to"] = [3.5, -3.5]
B[26]["shots"] = [S(0, "jax", "medium", 100, follow=True, **W), S("w4", ["jax", "prop:boombox"], "wide", 80, **W)]
B[25]["do"][5]["at"] = "w3+0.15"

# ---------------------------------------------------------------- round 8
B[7]["signs"][1].update(text="SILENCE = HUMAN", pos=[2, -1, 8.2])
B[7]["signs"][0]["pos"] = [2, -1, 8.2]
B[22]["props"][0]["path"][2] = ["w8+0.35", 0.5, -4.8, 15, 1.2, -60]

# ---------------------------------------------------------------- round 9 (after the first preview scenes)
# outdoors, "wide" on one person makes them tiny in a vertical frame: medium for single subjects
B[0]["place"]["kai"] = [3.5, -3, 0]
B[0]["followers"][0].update(gap=5.0, row=4.0, back=4.0)
B[0]["shots"] = [S(0, "kid1", "medium", -30, follow=True, amount=0.5), S("w5", "kid1", "medium", 20),
                 S("w10+0.3", "kid1", "medium", 0, height="ground")]
B[1]["place"]["jax"] = [3.5, 0.5, -15]
B[1]["props"] = [box(-3.5, -2.5, 15)]
B[1]["followers"][0].update(cols=2, gap=5.0)
B[1]["shots"] = [S(0, "jax", "medium", 15), S("w5", ["jax", "prop:boombox"], "medium", 0, **W)]
B[2]["shots"] = [S(0, "kid2", "medium", 0), S("w5", "kid2", "medium", 15), S("w9-0.1", "kid2", "medium", -10, height="ground")]
B[3]["shots"] = [S(0, "grandma", "medium", 10), S("w2", "grandma", "medium", -25),
                 S("w7-0.1", "grandma", "medium", 0, height="ground")]
B[4]["shots"][1]["size"] = "medium"
B[6]["shots"][1]["size"] = "medium"

B[5]["place"].update(nora=[-4.5, -2, 20], kai=[4.5, -2, -20])
B[5]["shots"][1]["size"] = "medium"

# ---------------------------------------------------------------- round 10 (after the ending scenes)
B[25]["do"].append({"who": "mayor", "do": "pose", "pose": "think", "face": "talk", "at": "w4", "keep": True})  # phone to his ear
B[26]["shots"] = [S(0, "jax", "medium", 100, follow=True, **W), S("w2", ["jax", "prop:boombox"], "wide", 80, **W)]

# ---------------------------------------------------------------- round 11: a giant dancing monster in town (user ask)
def monster(x, y, sc=4.5, yaw=0):
    """The giant monster (creature style "monster"), dancing on the beat, plus a framing box for shots on it."""
    return ({"id": "monster", "style": "monster", "scale": sc, "at": [x, y, yaw], "dance": True},
            {"name": "monster", "pos": [x, y, 0], "size": [5.2 * sc, 3.4 * sc, 9.6 * sc]})


MON_PARK, BOX_PARK = monster(0, -30)
MON_ROAD, BOX_ROAD = monster(0, -16)
B[0]["turkeys"].append(MON_PARK)
B[0]["frames"] = [BOX_PARK]
B[0]["shots"] = [S(0, "kid1", "medium", -30, follow=True, amount=0.5),
                 S("w4", "prop:monster", "wide", 0, height="ground", **W),
                 S("w8", "kid1", "medium", 15), S("w10+0.3", "kid1", "medium", 0, height="ground")]
B[1]["turkeys"] = [MON_ROAD]
B[1]["followers"][0]["n"] = 4
B[1]["frames"] = [BOX_ROAD]
B[1]["shots"] = [S(0, "jax", "medium", 15), S("w5", "prop:monster", "wide", 0, height="ground", **W),
                 S("w9", ["jax", "prop:boombox"], "medium", 0, **W)]
B[8]["turkeys"] = [MON_PARK]
B[8]["frames"] = [BOX_PARK]
B[8]["shots"] = [S(0, "prop:monster", "wide", 15, height="ground", **W), S("w4", ["jax", "prop:boombox"], "medium", 0, **W)]
# the ending moves outside: the music is back on and the whole town dances with the monster, except Jax
DANCERS = [("lily", -8.2, 1, "groove"), ("zoe", -3.5, 3, "disco"), ("remy", 4, 3, "roof"), ("kai", 7.5, 1.5, "disco"),
           ("mom", -10.5, -1, "groove"), ("nora", 10.5, -1, "roof")]
B[28]["set"] = "school_front"
B[28]["place"] = {"jax": [0.5, 0, 0], "me": [-4, -1.5, 15]}
B[28]["place"].update({k: [x, y, 0] for k, x, y, _ in DANCERS})
B[28]["do"] = [{"who": "jax", "do": "face", "face": "shock", "at": "w2"},
               dance("me", "flail", 0, face="joy"), d7] + [dance(k, st, 0, face="joy") for k, x, y, st in DANCERS]
B[28]["props"] = []
B[28]["followers"] = []
B[28]["turkeys"] = [t7, MON_ROAD]
B[28]["frames"] = [BOX_ROAD]
B[28]["life"] = [0, 0]
B[28]["shots"] = [S(0, "jax", "medium", 0), S("w4-0.15", "prop:monster", "wide", 0, height="ground", **W)]

# round 12: full-monster shots closer (wide backed the camera into the houses across the street)
B[0]["shots"][1] = S("w4", "prop:monster", "medium", 0, height="ground", **W)
B[1]["shots"][1] = S("w5", "prop:monster", "medium", 0, height="ground", **W)
B[8]["shots"][0] = S(0, "prop:monster", "medium", 15, height="ground", **W)
B[28]["shots"][1] = S("w4-0.15", "prop:monster", "medium", 0, height="ground", **W)

B[8]["shots"][0] = S(0, "prop:monster", "medium", -20, height="ground", **W)      # a lamp post stood in front at 15
B[28]["shots"] = [S(0, "prop:monster", "medium", 0, height="ground", **W), S("w2", "jax", "medium", 0)]   # end on Jax

B[8]["shots"][0] = S(0, "prop:monster", "medium", 0, height="ground", **W)       # park trees at -20
SPOTS = {"jax": [0.5, 1.5, 0], "me": [-4.5, 0, 15], "zoe": [-2, -3, 0], "remy": [3.5, -3, 0], "lily": [-9, -1.5, 0],
         "kai": [7, -1, 0], "mom": [-12, -3.5, 0], "nora": [10.5, -3.5, 0]}
B[28]["place"] = SPOTS                                     # nobody between the lens and Jax

# ---------------------------------------------------------------- round 13: well-known dances (user ask, 2026-12-21)
FAMOUS = {(0, "kid1"): "floss", (0, "kai"): "dab", (1, "jax"): "dab", (3, "grandma"): "chicken", (4, "mayor"): "robot",
          (5, "nora"): "floss", (5, "kai"): "robot", (7, "jax"): "horse", (8, "jax"): "dab", (9, "jax"): "horse",
          (10, "jax"): "dab", (11, "nora"): "floss", (12, "nora"): "horse", (13, "nora"): "floss",
          (14, "mom"): "chicken", (15, "mom"): "chicken", (16, "jax"): "dab", (19, "kai"): "robot", (22, "jax"): "horse"}
CROWD = {9: "ymca", 20: "ymca"}                       # whole rooms doing the YMCA together
for i, b in enumerate(B):
    for d in b["do"]:
        if d.get("do") == "dance" and (i, d["who"]) in FAMOUS:
            d["style"] = FAMOUS[(i, d["who"])]
    for fd in b.get("followers", []):
        if fd.get("loop") == "mix":
            fd["loop"] = CROWD.get(i, "famous")
for d in B[28]["do"]:                                 # the ending: the whole town does the YMCA with the monster
    if d.get("do") == "dance" and d["who"] != "me":
        d["style"] = "ymca"

B[0]["followers"][0].update(gap=5.6)
B[14]["place"]["me"] = [4.8, 0.5, 0]
B[15]["place"]["me"] = [5.8, 0, -25]

words = [w for b in B for w in b["text"].split()]
assert words == script, [(i, a, b) for i, (a, b) in enumerate(zip(words, script)) if a != b][:3]
json.dump({"cast": cast, "belly": False, "beats": B}, open(clip + "/plan.json", "w"), indent=1)
print(len(B), "beats written")
