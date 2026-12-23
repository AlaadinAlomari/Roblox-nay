"""Thumbnail still for Dance or Pigeon (render: SUBJ=me SIZE=0.40 FOV=100 TOPY=0.72 H=ground python bounce/run.py <this> --res 1080x1920 --samples 24 --quality final --frames 7-7 --sheet-only), then the title text is drawn on top."""
import os, sys
B = "/home/user/town-story-engine/bounce"
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera")]
import anim, shots as C, act as A

AZ = float(os.environ.get("AZ", "0")); SIZE = os.environ.get("SIZE", "wide")
SIZE = float(SIZE) if SIZE[0].isdigit() else SIZE; H = os.environ.get("H", "ground")
FOV = float(os.environ.get("FOV", "0")) or None
Y_DANCE = {"larm.swing": 172, "rarm.swing": 172, "larm.raise": -35, "rarm.raise": -35, "head.nod": -10}


def build():
    S = anim.Scene("thumb", duration=0.5, set_name="school_front")
    me = S.actor("me", avatar="cherry", x=0.0, y=2.0, yaw=0)
    me.key(0.0, dict(Y_DANCE, **{"torso.roll": -6, "head.tilt": 8, "lleg.raise": 14}))
    me.face(0.0, "joy")
    crowd = [("nora", -6.5, -2.0, {"larm.swing": 110, "larm.raise": -15, "larm.twist": 70, "rarm.swing": 140,
                                   "rarm.raise": -65, "head.nod": 28, "head.turn": 30}),             # dab
             ("kai", 6.5, -2.0, Y_DANCE), ("lily", -3.5, -5.5, Y_DANCE), ("zoe", 3.5, -5.5, Y_DANCE)]
    for name, x, y, pose in crowd:
        a = S.actor(name, avatar=name, x=x, y=y, yaw=0)
        a.key(0.0, pose)
        a.face(0.0, "joy")
    for a in S.actors:
        a.held = []
    sc = 4.5
    S.props.append(dict(kind="turkey", style="monster", pos=(0, -16, 0), yaw=0, scale=sc, dance=True,
                        path=[(i / 24.0, 0, -16, 0, 0, 0) for i in range(13)]))
    S.props.append(dict(kind="turkey", style="pigeon", pos=(2.2, 3.6, 0), yaw=-25, scale=0.45,
                        path=[(0, 2.2, 3.6, -25, 0, 0), (0.5, 2.2, 3.6, -25, 0, 0)]))
    box = dict(pos=(0, -16, 0), size=(5.2 * sc, 3.4 * sc, 9.6 * sc))
    subj = me if os.environ.get("SUBJ") == "me" else [me, box]
    C.shot(S, 0.0, subj, size=SIZE, height=H, az=AZ, fov=FOV, move="hold", world_az=True,
           top_y=float(os.environ["TOPY"]) if os.environ.get("TOPY") else None)
    return S
