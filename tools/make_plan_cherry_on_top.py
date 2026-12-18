"""Write plan.json for cherry_on_top.  python3 make_plan.py <clip dir>"""
import json, sys

clip = sys.argv[1]
script = open(clip + "/script.txt").read().split()

cast = {"me": "cherry", "me_bare": "cherry_nohat", "boss": "jax_cherry", "jax": "jax", "mom": "mom",
        "teacher": "rosa", "mayor": "mayor", "kid1": "theo", "kid2": "ben", "kid3": "milo", "nora": "nora",
        "kai": "kai", "lily": "lily", "lunchlady": "lunchlady"}

B = []


def beat(text, set_, place, do, **kw):
    b = dict(text=text, set=set_, place=place, do=do)
    b.update(kw)
    B.append(b)


def swap(a, b, at):        # a disappears and b appears in the same spot with a sparkle (the hat changes heads)
    return [{"who": a, "do": "hide", "at": at}, {"who": b, "do": "show", "at": at}, {"who": b, "do": "cure", "at": at}]


# ---- hook: a kid who said no sinks while running away from the boss and his followers
beat("In this town, disobey the cherry on top and you sink forever.", "school_hall",
     {"boss": [-7, 0, -60], "kid1": [-2, 0.5, -90]},
     [{"who": "kid1", "do": "run", "to": [9, 0.5], "at": 0, "plow": True},
      {"who": "kid1", "do": "face", "face": "scream", "at": 0},
      {"who": "kid1", "do": "sink", "to": 1.6, "slam": True, "at": "w3"},
      {"who": "boss", "do": "point", "xy": [4, 0.5], "face": "evil", "at": "w2"},
      {"who": "kid1", "do": "sink", "to": 5.6, "slam": True, "dur": 0.5, "at": "w10"}],
     followers=[{"leader": "boss", "n": 12, "cols": 4, "gap": 2.2, "back": 2.8}], life=[0, 1])
beat("Whoever wears the cherry is everybody's boss.", "school_hall",
     {"boss": [-9, 0, -90]},
     [{"who": "boss", "do": "walk", "to": [3, 0], "at": 0}, {"who": "boss", "do": "face", "face": "smug", "at": 0}],
     followers=[{"leader": "boss", "n": 20, "cols": 4, "gap": 2.2, "back": 2.8}], life=[0, 0])
beat("Say no, and the floor swallows you.", "school_hall",
     {"kid3": [2, 0.5, 15], "boss": [-3.5, -0.5, -40]},
     [{"who": "kid3", "do": "pose", "pose": "arms_crossed", "face": "angry", "at": 0},
      {"who": "boss", "do": "face", "face": "smug", "at": 0},
      {"who": "kid3", "do": "face", "face": "scream", "at": "w4-0.2"},
      {"who": "kid3", "do": "sink", "to": 5.6, "slam": True, "dur": 0.5, "at": "w4"}], life=[2, 1])
# ---- the world
beat("One kid wouldn't share his pizza. Knee deep, right in the cafeteria.", "cafeteria",
     {"kid2": [0, 0.5, 0]},
     [{"who": "kid2", "do": "hold", "item": "pizza_slice", "face": "smug", "at": 0},
      {"who": "kid2", "do": "sink", "to": 1.4, "slam": True, "at": "w6"},
      {"who": "kid2", "do": "face", "face": "shock", "at": "w6"}])
beat("One teacher gave too much homework. Now she teaches from a hole.", "school_hall",
     {"teacher": [0, -0.5, 0]},
     [{"who": "teacher", "do": "hold", "item": "homework", "face": "smug", "at": 0, "until": "w5"},
      {"who": "teacher", "do": "sink", "to": 2.4, "slam": True, "at": "w6"},
      {"who": "teacher", "do": "point", "xy": [0, 8], "face": "sad", "at": "w8"}])
beat("Even the mayor said no once. Now he's just a hat on the sidewalk.", "school_front",
     {"mayor": [0, 0.5, 0]},
     [{"who": "mayor", "do": "pose", "pose": "arms_crossed", "face": "angry", "at": 0},
      {"who": "mayor", "do": "face", "face": "shock", "at": "w6-0.2"},
      {"who": "mayor", "do": "sink", "to": 4.9, "slam": True, "dur": 0.45, "at": "w6"}],
     shots=[{"at": 0, "on": "mayor", "size": "medium", "az": 20},
            {"at": "w6+0.25", "on": "mayor", "size": "wide", "height": "ground", "az": -25}])
beat("There's only one cherry, and every spring it lands on someone new.", "park",
     {"nora": [-3.5, 0.5, 15], "kai": [3.5, 0.5, -15], "lily": [0, -1, 0]},
     [{"who": "nora", "do": "pose", "pose": "both_arms_up", "face": "joy", "at": "w8"},
      {"who": "kai", "do": "hop", "at": "w9"},
      {"who": "lily", "do": "wave", "at": "w10"}],
     signs=[{"text": "ONLY 1 CHERRY", "pos": [0, -1, 8.2], "show": "w2"}])
beat("This spring, it landed on me.", "park",
     {"me_bare": [0, 0.5, 0], "me": [0, 0.5, 0]},
     [{"who": "me", "do": "hide", "at": 0}, {"who": "me_bare", "do": "face", "face": "neutral", "at": 0}]
     + swap("me_bare", "me", "w3")
     + [{"who": "me", "do": "face", "face": "shock", "at": "w3"},
        {"who": "me", "do": "face", "face": "blushing", "at": "w5"}],
     contacts=[["me", "me_bare", 0, "end"]], not_shown={"landed": "the cherry hat appears on her head with a sparkle"})
# ---- me
beat("Problem is, I'm way too shy to boss anyone around. I can't even ask for extra ketchup.", "cafeteria",
     {"me": [1, 0.5, 0], "lunchlady": [-5, -1, 25]},
     [{"who": "me", "do": "hold", "item": "tray", "at": 0, "until": "w9"},
      {"who": "me", "do": "face", "face": "blushing", "at": "w4"},
      {"who": "lunchlady", "do": "face", "face": "smug", "at": 0},
      {"who": "me", "do": "pose", "pose": "cover", "face": "sad", "at": "w10"}])
beat("The only thing I'm good at is kicking a ball.", "park",
     {"me": [-1, 0.5, -40]},
     [{"who": "me", "do": "face", "face": "happy", "at": 0},
      {"who": "me", "do": "hop", "at": "w7"},
      {"who": "me", "do": "face", "face": "joy", "at": "w7"}],
     props=[{"prop": "soccer_ball", "name": "ball", "pos": [0.6, 1.4, 0],
             "path": [[0, 0.6, 1.4, 0, 0], ["w7", 0.6, 1.4, 0, 0], ["w7+0.5", 9, -6, 200, 4.5],
                      ["w7+1.0", 18, -14, 400, 1]]}])
beat("Fun fact nobody remembers: if the cherry falls, whoever catches it is the new boss.", "school_hall",
     {"nora": [-2.8, 0.5, 20], "kai": [2.8, 0.5, -20]},
     [{"who": "nora", "do": "face", "face": "sus", "at": 0},
      {"who": "kai", "do": "jump", "at": "w9"},
      {"who": "kai", "do": "face", "face": "joy", "at": "w9"},
      {"who": "nora", "do": "point", "xy": [2.8, 0.5], "face": "shock", "at": "w12"}],
     signs=[{"text": "FUN FACT", "pos": [0, 0, 8.2], "show": 0, "hide": "w4"},
            {"text": "CATCH IT = BOSS", "pos": [0, 0, 8.2], "show": "w8"}],
     not_shown={"falls": "the sign explains the rule about the cherry falling"})
# ---- Jax steals it
beat("Jax remembered. He tripped me in the hallway,", "school_hall",
     {"jax": [-1.5, -3.5, -20], "me": [7, 0.5, 90]},
     [{"who": "jax", "do": "face", "face": "evil", "at": 0},
      {"who": "me", "do": "walk", "to": [1, 0.5], "at": 0},
      {"who": "me", "do": "fall", "face": "shock", "at": "w3"}])
beat("and my cherry landed right on his head.", "school_hall",
     {"me_bare": [-3.5, 1, 0], "jax": [2, -1.5, -15], "boss": [2, -1.5, -15]},
     [{"who": "me_bare", "do": "lie", "x": -3.5, "y": 1, "yaw": 90, "face": "dizzy", "at": 0},
      {"who": "boss", "do": "hide", "at": 0}]
     + swap("jax", "boss", "w3")
     + [{"who": "boss", "do": "pose", "pose": "both_arms_up", "face": "evil", "at": "w3"}],
     contacts=[["jax", "boss", 0, "end"]], not_shown={"landed": "the hat appears on Jax's head with a sparkle"})
beat("By lunch, the whole school was following him. Every single one of them.", "cafeteria",
     {"boss": [-11, 1, -90]},
     [{"who": "boss", "do": "walk", "to": [6, 1], "at": 0}, {"who": "boss", "do": "face", "face": "smug", "at": 0}],
     followers=[{"leader": "boss", "n": 24, "cols": 4, "gap": 2.2, "back": 2.8}], life=[0, 0])
beat("Carry my tray. Do my homework. Give me your pizza.", "cafeteria",
     {"boss": [-4.5, 0, -35], "kid1": [-1, 1.5, -10], "kid3": [3, -0.5, 10], "kid2": [-1.5, -2, 50]},
     [{"who": "boss", "do": "point", "xy": [-1, 1.5], "face": "evil", "at": 0},
      {"who": "kid1", "do": "hold", "item": "tray", "at": 0},
      {"who": "kid1", "do": "carry", "to": [3, 3], "at": "w0+0.2"},
      {"who": "kid3", "do": "hold", "item": "homework", "face": "sad", "at": "w3"},
      {"who": "kid2", "do": "give", "to": "boss", "item": "pizza_slice", "at": "w6"}])
# ---- Mom
beat("Then he came to my house and pointed at my mom.", "driveway",
     {"boss": [6, 7, 140], "mom": [-2, 0, 10], "me_bare": [-5.5, 2.5, 15]},
     [{"who": "boss", "do": "walk", "to": [2.5, 2], "at": 0},
      {"who": "boss", "do": "point", "xy": [-2, 0], "face": "evil", "at": "w7"},
      {"who": "mom", "do": "face", "face": "shock", "at": "w9"},
      {"who": "me_bare", "do": "face", "face": "worried", "at": "w8"}])
beat("Wash my bike, he said. Mom said no. Jax just smiled.", "driveway",
     {"boss": [2.5, 1.5, 30], "mom": [-2, 0, 10]},
     [{"who": "boss", "do": "point", "xy": [5, -2.5], "face": "smug", "at": 0},
      {"who": "mom", "do": "pose", "pose": "arms_crossed", "face": "angry", "at": "w6"},
      {"who": "boss", "do": "face", "face": "evil", "at": "w8"}],
     props=[{"prop": "bike", "name": "bike", "pos": [5.5, -2.5, 0], "yaw": 90}])
beat("And she started to sink. Knees. Waist. Chest.", "driveway",
     {"mom": [-1, 0, 0], "boss": [3.5, 1.5, -20], "me_bare": [-5.5, 2, 20]},
     [{"who": "mom", "do": "face", "face": "terror", "at": "w2"},
      {"who": "mom", "do": "sink", "to": 0.8, "slam": True, "at": "w2"},
      {"who": "mom", "do": "sink", "to": 1.4, "at": "w5"},
      {"who": "mom", "do": "sink", "to": 2.3, "at": "w6"},
      {"who": "mom", "do": "sink", "to": 3.3, "at": "w7"},
      {"who": "boss", "do": "face", "face": "evil", "at": 0},
      {"who": "me_bare", "do": "shock", "at": "w5"}])
# ---- the kick
beat("I couldn't boss anyone around. But I could kick.", "driveway",
     {"me_bare": [0, 0.5, 0]},
     [{"who": "me_bare", "do": "face", "face": "sad", "at": 0},
      {"who": "me_bare", "do": "pose", "pose": "hips", "face": "angry", "at": "w5"}],
     props=[{"prop": "soccer_ball", "name": "ball", "pos": [1.6, 1.6, 0]}])
beat("I grabbed my soccer ball and kicked it as hard as I could.", "driveway",
     {"me_bare": [-2, 1.5, -70]},
     [{"who": "me_bare", "do": "face", "face": "angry", "at": 0},
      {"who": "me_bare", "do": "hop", "at": "w6"}],
     props=[{"prop": "soccer_ball", "name": "soccer ball", "pos": [-0.4, 1.6, 0],
             "path": [[0, -0.4, 1.6, 0, 0], ["w6", -0.4, 1.6, 0, 0], ["w6+0.45", 9, 0.5, 300, 4.5],
                      ["w6+0.9", 22, -2, 600, 5]]}])
beat("It smacked Jax right on the head.", "driveway",
     {"boss": [0, 0, 0]},
     [{"who": "boss", "do": "face", "face": "shock", "at": "w1-0.3"},
      {"who": "boss", "do": "fall_back", "at": "w1"},
      {"who": "boss", "do": "sfx", "name": "punch_light", "gain": 0.9, "at": "w1"}],
     props=[{"prop": "soccer_ball", "name": "ball", "pos": [-14, 2, 4],
             "path": [[0, -14, 2, 0, 4], ["w1", -0.6, 0.2, 300, 5.0], ["w1+0.5", -4, 4, 500, 0.5]]}])
beat("The cherry shot into the air.", "driveway",
     {"jax": [0, 0, 0], "nora": [-4.5, 2.5, 20], "kai": [4.5, 2.5, -20]},
     [{"who": "jax", "do": "lie", "x": 0, "y": 0, "yaw": 0, "face": "dizzy", "at": 0},
      {"who": "nora", "do": "pose", "pose": "both_arms_up", "face": "shock", "at": "w1"},
      {"who": "kai", "do": "shock", "at": "w2"},
      {"who": "kai", "do": "sfx", "name": "whoosh", "gain": 0.7, "at": "w1"}],
     props=[{"prop": "cherry_hat", "name": "cherry", "pos": [0, 0, 1],
             "path": [[0, 0.3, 0.5, 0, 1], ["w4", 0.3, 0.5, 540, 13]]}],
     shots=[{"at": 0, "on": ["nora", "kai"], "size": "wide", "height": "ground", "az": 0}])
beat("Everybody jumped for it. Even Jax.", "driveway",
     {"nora": [-4.5, 1.5, 0], "kai": [4.5, 1.5, 0], "me_bare": [-1.5, 3, 0], "jax": [1.5, -0.5, 0]},
     [{"who": "nora", "do": "jump", "at": "w1"}, {"who": "kai", "do": "jump", "at": "w1+0.12"},
      {"who": "me_bare", "do": "jump", "at": "w1+0.2"}, {"who": "jax", "do": "jump", "at": "w5"},
      {"who": "jax", "do": "face", "face": "angry", "at": "w4"}],
     props=[{"prop": "cherry_hat", "name": "cherry", "pos": [0, 1, 11],
             "path": [[0, 0, 1, 0, 11.5], ["w5", 0, 1, 180, 10.5]]}])
beat("I caught it with one hand.", "driveway",
     {"me_bare": [0, 1, 0], "me": [0, 1, 0]},
     [{"who": "me", "do": "hide", "at": 0},
      {"who": "me_bare", "do": "pose", "pose": "wave", "face": "shock", "at": 0}]
     + swap("me_bare", "me", "w1")
     + [{"who": "me", "do": "pose", "pose": "both_arms_up", "face": "joy", "at": "w1"}],
     props=[{"prop": "cherry_hat", "name": "cherry", "pos": [0, 1, 9], "hide": "w1",
             "path": [[0, 0.6, 1, 180, 10], ["w1", 0.6, 1, 270, 5.6]]}],
     contacts=[["me", "me_bare", 0, "end"]])
# ---- the orders
beat("My first order? Everybody pops back up.", "driveway",
     {"me": [1, 2, -20], "mom": [-4, 0, 15, 3.3], "kid1": [5, -1, -15, 4.0]},
     [{"who": "me", "do": "point", "xy": [-4, 0], "face": "happy", "at": 0},
      {"who": "mom", "do": "pop", "at": "w4"},
      {"who": "kid1", "do": "pop", "at": "w4+0.2"},
      {"who": "mom", "do": "face", "face": "joy", "at": "w4"}])
beat("My second order? Jax washes the bike. Forever.", "driveway",
     {"me": [-4.5, 2.5, 20], "jax": [1.5, 0.8, -60]},
     [{"who": "me", "do": "pose", "pose": "hips", "face": "smug", "at": 0, "keep": True},
      {"who": "jax", "do": "loop", "kind": "scrub", "at": "w3"},
      {"who": "jax", "do": "face", "face": "sob", "at": "w3"}],
     props=[{"prop": "bike", "name": "bike", "pos": [3.2, -0.6, 0], "yaw": 90}])

# ---------------------------------------------------------------- fixes from make_video.py check (round 1)
def S(at, on, size="medium", az=0, **kw):
    d = dict(at=at, on=on, size=size, az=az); d.update(kw); return d

FW = dict(cols=4, gap=2.7, row=3.0, back=3.4)
B[0]["followers"][0].update(FW); B[1]["followers"][0].update(FW); B[13]["followers"][0].update(FW)
B[0]["shots"] = [S(0, "kid1", az=-35, follow=True, amount=0.45), S("w5", ["boss", "kid1"], "wide"),
                 S("w10-0.15", "kid1", "medium", 20, height="ground", kick="w10")]
B[2]["shots"] = [S(0, "kid3", az=10), S("w4-0.3", "kid3", "wide", -15, height="ground", kick="w4")]
B[3]["life"] = [2, 0]
B[4]["place"]["lily"] = [3.5, 1.5, -120]
B[4]["do"].insert(1, {"who": "teacher", "do": "give", "to": "lily", "item": "homework", "at": "w2", "until": "w5"})
B[4]["do"] = [d for d in B[4]["do"] if d.get("do") != "hold"]
B[4]["shots"] = [S(0, "teacher", az=15), S("w5", "teacher", "wide", -20, height="ground", kick="w6")]
B[5]["do"][2]["to"] = 4.6
B[5]["shots"] = [S(0, "mayor", az=20), S("w6+0.25", "mayor", "close", -25, height="ground")]
B[6]["place"] = {"nora": [-3.5, -1, 0], "kai": [3.5, -1, 0], "lily": [0, 1.5, 0]}
B[6]["shots"] = [S(0, "lily", az=0), S("w7", ["nora", "kai", "lily"], "wide", 0)]
B[8]["shots"] = [S(0, "me", az=10), S("w4", "me", "close", -10), S("w10", "me", "medium", 15)]
B[9]["shots"] = [S(0, "me", az=20), S("w6", ["me", "prop:ball"], "wide", 0)]
B[10]["life"] = [2, 0]
B[11]["shots"] = [S(0, "me", az=50, follow=True), S("w3-0.35", "me", "wide", 60, height="ground", kick="w3")]
B[12]["shots"] = [S(0, "boss", az=0), S("w3", "boss", "close", 10, punch="w3")]
B[13]["shots"] = [S(0, "boss", az=0, follow=True), S("w5", "boss", "wide", 30, follow=True)]
B[14]["place"] = {"boss": [-6, 0, -35], "kid1": [-1, 1, 0], "kid3": [3.5, -1, 10], "kid2": [-2.5, -2.5, 50]}
B[14]["do"][2]["to"] = [0.5, 5]
B[14]["shots"] = [S(0, "boss", az=10), S("w2", ["kid1", "kid3"], "wide", 0), S("w5", ["kid2", "boss"], "medium", 0)]
B[15]["life"] = [1, 0]
B[18]["shots"] = [S(0, "me_bare", az=0), S("w5", "me_bare", "close", 15)]
B[19]["shots"] = [S(0, ["me_bare", "prop:soccer ball"], az=50), S("w6-0.1", "me_bare", "wide", 60, height="ground")]
B[20]["shots"] = [S(0, "boss", "wide", 0, kick="w1")]
B[21]["props"][0]["pos"] = [0.3, 0.5, 4]
B[21]["shots"] = [S(0, ["nora", "kai"], "wide", 0, height="ground"), S("w2", "prop:cherry", "wide", 0, height="ground")]
B[22]["place"] = {"nora": [-6, 1, 0], "kai": [6, 1, 0], "me_bare": [-2, 3, 0], "jax": [2, -1, 0]}
B[24]["place"] = {"me": [0, -2, 0], "mom": [-4, 1.5, 15, 3.3], "kid1": [4, 1.5, -15, 4.0]}
B[24]["do"][0]["xy"] = [-4, 1.5]
B[24]["shots"] = [S(0, "me", az=0), S("w4-0.1", ["mom", "kid1"], "wide", 0)]
B[25]["shots"] = [S(0, "me", az=0), S("w3", ["jax", "prop:bike"], "medium", 40)]

# ---------------------------------------------------------------- round 2
FW2 = dict(cols=4, gap=3.0, row=3.6, back=3.6)
for k, n in ((0, 10), (1, 16), (13, 16)):
    B[k]["followers"][0].update(FW2, n=n)
B[0]["shots"][2] = S("w10-0.15", "kid1", "wide", 20, kick="w10")
for k, lf in ((2, [0, 1]), (5, [2, 0]), (6, [2, 0]), (8, [2, 0]), (11, [0, 1])):
    B[k]["life"] = lf
B[4]["place"]["lily"] = [5, -1, -60]
B[11]["place"]["jax"] = [-4, -5, -20]
B[11]["shots"] = [S(0, "me", az=-40, follow=True), S("w3-0.35", "me", "wide", -50, height="ground", kick="w3")]
B[14]["place"]["kid2"] = [-2, 0.5, 90]
B[22]["place"].update(me_bare=[-1, 4, 0], nora=[-7, 0, 0])

# ---------------------------------------------------------------- round 3
FW3 = dict(cols=3, gap=4.3, row=3.2, back=3.6)
for k, n in ((0, 9), (1, 12), (13, 12)):
    B[k]["followers"][0].update(FW3, n=n)
B[0]["place"]["boss"] = [-7, 0, -90]
B[4]["shots"] = [S(0, "teacher", az=15, world_az=True), S("w5", "teacher", "wide", -20, height="ground", kick="w6", world_az=True)]
B[14]["place"].update(kid2=[-3.5, 1.5, 90], kid1=[0, 1, 0])
B[14]["do"][2]["to"] = [1.5, 5]
B[14]["shots"][2] = S("w5", ["kid2", "boss"], "medium", 0, world_az=True)
B[22]["place"]["nora"] = [-6, 0.5, 0]
B[22]["shots"] = [S(0, ["nora", "kai", "me_bare", "jax"], "wide", 0)]

# ---------------------------------------------------------------- round 4
B[4]["place"]["lily"] = [4.5, 2, -110]
B[14]["place"]["kid2"] = [-3, 0, 90]
B[14]["contacts"] = [["kid2", "boss", "w6-0.5", "end"]]

# ---------------------------------------------------------------- round 5
B[4]["shots"][0] = S(0, "teacher", az=-20, world_az=True)
B[14]["shots"][2] = S("w5", "kid2", "medium", 35)

# ---------------------------------------------------------------- round 6: keep the flying cherry and the kids in frame
B[21]["props"][0].update(pos=[0.3, 0.5, 4], path=[[0, 0.3, 0.5, 0, 1.5], ["w4", 0.3, 0.5, 540, 8.5]])
B[21]["shots"] = [S(0, ["nora", "kai", "prop:cherry"], "wide", 0, height="ground")]

B[21]["props"][0].update(pos=[0.3, 0.5, 6.5], scale=1.4)
B[21]["shots"].append(S("w2", "prop:cherry", "medium", 0, height="ground"))

# ---------------------------------------------------------------- round 7 (after watching the preview)
B[9]["shots"][1] = S("w6", ["me", "prop:ball"], "medium", 20)      # was wide: camera ended inside a park tree
B[13]["shots"][1] = S("w5", "boss", "medium", -20, follow=True)    # was wide az 30: camera inside the wall
B[20]["shots"] = [S(0, "boss", "medium", 20, kick="w1")]           # the hit was too small to read

words = [w for b in B for w in b["text"].split()]
assert words == script, [(i, a, b) for i, (a, b) in enumerate(zip(words, script)) if a != b][:3]
json.dump({"cast": cast, "belly": False, "beats": B}, open(clip + "/plan.json", "w"), indent=1)
print(len(B), "beats written")
