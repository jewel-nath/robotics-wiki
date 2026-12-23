"""Prove the sim helpers on a robot whose answers can be worked out by hand.

    python -B check-tilt-table.py                  # every case; exit 1 if one is wrong
    python -B check-tilt-table.py --video tip.mp4  # also record the backward tip
    python -B check-tilt-table.py --view           # watch it in the viewer

Each case states what it expects. A sim that agrees with itself proves nothing, so the
tip angles are compared with atan(distance from the CG to the tipping edge / CG height)
worked from the model's own numbers, and two cases must come out differently: a robot
with a higher CG tips earlier, and one on a slippery table slides instead of tipping.
"""

import argparse
import math
import os
import sys

import mujoco

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import example_robot as R
import mujoco_sim as ms
import tilt_table as T

BACKWARD, FORWARD = 180, 0
TOL_DEG = 0.3
LOAD_TOL = 0.01
wrong = []


def build(mu=0.8, cg_z=R.CG_Z, table_mu=3.0):
    """The robot on the tilt table, every wheel braked and caster pinned."""
    spec = ms.spec_from_xml(R.xml(mu, cg_z))
    T.add_table(spec, table_mu, half=0.7)
    for joint in ms.wheel_joints(spec):
        ms.lock(spec, joint)
    model = spec.compile()
    return model, mujoco.MjData(model)


def settle(model, data, seconds=2.0):
    T.place(model, data, BACKWARD, 0.0)
    while data.time < seconds:
        mujoco.mj_step(model, data)
    return data.subtree_com[model.body("chassis").id].copy()


def report(name, ok, detail):
    print("[%s] %-38s %s" % ("ok " if ok else "WRONG", name, detail))
    if not ok:
        wrong.append(name)


def check_model():
    model, data = build()
    cg = settle(model, data)
    mass = sum(model.body_mass[model.body(n).id] for n in ("chassis", "wheel_L", "wheel_R", "caster_FL", "caster_FR"))
    lean = ms.angle_between(ms.up(data), [0, 0, 1])
    loads = ms.wheel_loads(model, data)
    rear = (loads["wheel_L"] + loads["wheel_R"]) / sum(loads.values())
    statics = (R.CASTER_X - cg[0]) / (R.CASTER_X - R.AXLE_X)
    declared = R.CHASSIS_MASS + 2 * R.WHEEL_MASS + 2 * R.CASTER_MASS
    report("mass", abs(mass - declared) < 1e-9, "model %.3f kg, declared %.3f kg" % (mass, declared))
    report("parked lean", lean < 0.5, "%.3f deg" % lean)
    report("load on the drive wheels", abs(rear - statics) < LOAD_TOL,
           "sim %.1f %%, statics %.1f %%" % (100 * rear, 100 * statics))


def check_tip(name, direction, mu=0.8, cg_z=R.CG_Z):
    model, data = build(mu, cg_z)
    cg = settle(model, data)
    edge = (cg[0] - R.AXLE_X) if direction == BACKWARD else (R.CASTER_X - cg[0])
    by_hand = math.degrees(math.atan2(edge, cg[2]))
    from_contacts = T.paper_angle(model, data, direction)
    found = T.sim_angle(model, data, direction, by_hand)
    report(name, abs(found - by_hand) < TOL_DEG and abs(from_contacts - by_hand) < TOL_DEG,
           "sim %.2f, by hand %.2f, from contacts %.2f deg" % (found, by_hand, from_contacts))
    return found


def check_sensitivity(low_cg):
    model, data = build(cg_z=0.20)
    cg = settle(model, data)
    by_hand = math.degrees(math.atan2(cg[0] - R.AXLE_X, cg[2]))
    found = T.sim_angle(model, data, BACKWARD, by_hand)
    report("higher CG tips earlier (backward)", abs(found - by_hand) < TOL_DEG and found < low_cg - 5,
           "sim %.2f, by hand %.2f deg, lower CG gave %.2f" % (found, by_hand, low_cg))


def check_slip():
    # Grip 0.3 on the tyres and the table: it slides at about atan(0.3) = 16.7 deg, long before 40 deg.
    model, data = build(mu=0.3, table_mu=0.3)
    steps = [(10.0, "stands"), (25.0, "slides"), (45.0, "slides")]
    got = [T.outcome(model, data, BACKWARD, deg) for deg, _ in steps]
    report("slippery table slides, no tip", got == [w for _, w in steps],
           "at 10/25/45 deg: %s" % "/".join(got))
    grip = build()
    at25 = T.outcome(*grip[:2], BACKWARD, 25.0)
    report("same table, grippy: stands at 25 deg", at25 == "stands", at25)


def demo(video=None):
    model, data = build()
    rate = 2.0
    state = {"deg": 0.0, "over": False}
    cg = settle(model, data)
    tip = math.degrees(math.atan2(cg[0] - R.AXLE_X, cg[2]))
    T.place(model, data, BACKWARD, 0.0)

    def control(m, d):
        if not state["over"] and d.time > 1.0:
            state["deg"] = rate * (d.time - 1.0)
        _, normal = T.set_table(m, d, BACKWARD, state["deg"])
        if ms.angle_between(ms.up(d), normal) > T.TIPPED_DEG:
            state["over"] = True

    def overlay(d):
        return ("Tilt table, tipping backward\nTable angle\nBy hand\nRobot",
                "\n%.1f deg\n%.1f deg\n%s" % (state["deg"], tip, "TIPPED OVER" if state["over"] else "standing"))

    close_at = 1.0 + tip / rate + 3.0
    ms.play(model, data, control, overlay, camera=((0.0, 0.0, 0.1), 2.0, 90.0, -8.0),
            close_at=close_at, video=video)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", metavar="FILE", help="record the backward tip to an .mp4, then also run the checks")
    ap.add_argument("--view", action="store_true", help="watch the backward tip in the viewer, then stop")
    args = ap.parse_args()
    if args.view:
        return demo()
    check_model()
    back = check_tip("tips backward over the drive axle", BACKWARD)
    check_tip("tips forward over the front casters", FORWARD)
    check_sensitivity(back)
    check_slip()
    if args.video:
        demo(args.video)
    print("%d wrong" % len(wrong))
    sys.exit(1 if wrong else 0)


if __name__ == "__main__":
    main()
