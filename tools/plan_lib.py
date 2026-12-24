"""Shared helpers for the plan writers. Camera sits at +y; the picture's right is -x; yaw 0 faces the camera."""
import json
import re


def S(at, on, size="medium", az=0, **kw):
    return dict(dict(at=at, on=on, size=size, az=az, world_az=True), **kw)


def D(who, do, at=0, **kw):
    return dict(who=who, do=do, at=at, **kw)


def face(who, f, at=0):
    return D(who, "face", at, face=f)


def pose(who, p, f, at=0, **kw):
    return D(who, "pose", at, pose=p, face=f, **kw)


def gasp(who, at=0, f="shock"):              # like the shock verb, but the feet stay put
    return pose(who, "hands_on_head", f, at)


def turn(who, yaw, at):
    return D(who, "turn", at, yaw=yaw)


def spot(x, y, yaw=0):
    return dict(x=x, y=y, yaw=yaw)


def by_index(b):
    """The engine counts words from w0. A beat written with "w1" = first word is moved one word earlier."""
    b.update(json.loads(re.sub(r'"w(\d+)', lambda m: '"w%d' % max(0, int(m.group(1)) - 1), json.dumps(b))))


class Plan:
    def __init__(self, clip, cast, set_):
        self.clip, self.cast, self.set, self.beats = clip, cast, set_, []

    def beat(self, text, do, place, shots, set_=None, life=(0, 0), **kw):
        self.beats.append(dict(text=text, set=set_ or self.set, place=place, do=do, shots=shots, life=list(life), **kw))

    def write(self):
        script = open(self.clip + "/script.txt").read().split()
        words = [w for b in self.beats for w in b["text"].split()]
        assert words == script, [(i, a, b) for i, (a, b) in enumerate(zip(words, script)) if a != b][:3] or (len(words), len(script))
        json.dump({"cast": self.cast, "belly": False, "beats": self.beats}, open(self.clip + "/plan.json", "w"), indent=1)
        print(len(self.beats), "beats written")
