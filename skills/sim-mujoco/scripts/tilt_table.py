"""Tilt a table under a parked robot until it tips: the first test to run on any new model.

The robot's model must have a free joint named "root" on a body named "chassis", wheel
bodies named as mujoco_sim.WHEEL_PREFIXES say, and stand on the floor at the origin.

    spec = mujoco_sim.spec_from_xml(xml)
    tilt_table.add_table(spec)             # a mocap table; floor moved out of the way
    mujoco_sim.lock(spec, ...)             # brakes on, casters pinned: it tips, it does not roll
    model = spec.compile(); data = mujoco.MjData(model)
    tilt_table.sim_angle(model, data, 180, guess)    # steepest table it stands on, deg

A direction is the way the robot tips: 0 forward, 90 to its left, 180 backward.
"""

import math

import mujoco
import numpy as np

import mujoco_sim as ms

TABLE_MU = 1.5          # a gripping top, so it tips rather than slides; it must exceed tan(tip angle)
RAMP_PEAK_DEG_S = 2.0   # each trial's tilt, smooth from level
HOLD_S = 4.0
TIPPED_DEG = 10.0       # leaning this far off the table, it is going over
SLID_MM = 30.0          # moved this far during the hold
SLID_FAR_MM = 300.0     # or this far at any time
FLAT_DEG = 2.0          # leaning less than this, it is sitting flat on the table
RESOLUTION_DEG = 0.05


def add_table(spec, mu=TABLE_MU, half=1.6):
    """Add the table; the floor drops below its edge at its steepest. The no-slip pass
    stops MuJoCo's soft friction letting a parked body creep."""
    spec.geom("floor").pos = [0.0, 0.0, -half]
    spec.option.noslip_iterations = 20
    table = spec.worldbody.add_body(name="table", mocap=True)
    table.add_geom(name="table", type=mujoco.mjtGeom.mjGEOM_BOX, size=[half, half, 0.02],
                   pos=[0.0, 0.0, -0.02], friction=[mu, 0.005, 0.0001],
                   rgba=[0.62, 0.52, 0.40, 1.0], contype=1, conaffinity=1)


def tilt_axis(direction):
    # Turning about z x u lowers the table's +u side.
    a = math.radians(direction)
    return (-math.sin(a), math.cos(a), 0.0)


def set_table(model, data, direction, deg):
    q = ms.axis_quat(tilt_axis(direction), deg)
    data.mocap_quat[model.body("table").mocapid[0]] = q
    normal = np.zeros(3)
    mujoco.mju_rotVecQuat(normal, np.array([0.0, 0.0, 1.0]), q)
    return q, normal


def place(model, data, direction, deg):
    """The robot parked on the table, already tilted; the table pivots under its origin."""
    mujoco.mj_resetData(model, data)
    q, normal = set_table(model, data, direction, deg)
    data.joint("root").qpos[3:7] = q
    mujoco.mj_forward(model, data)
    return normal


def outcome(model, data, direction, deg):
    """'tips', 'slides' or 'stands'. The table tilts smoothly from level: a robot set down
    on a tilted table gets a jolt that tips it early. The soft friction creeps the robot
    some tens of mm while the table tilts and then holds, so a slide is SLID_MM moved
    during the hold, or SLID_FAR_MM at any time while flat, before it can slide off the
    table's edge and fall as a false tip."""
    place(model, data, direction, 0.0)
    ramp = max(1.0, 1.5 * deg / RAMP_PEAK_DEG_S)
    origin = start = data.body("chassis").xpos.copy()
    held = False
    while data.time < ramp + HOLD_S:
        tau = min(1.0, data.time / ramp)
        _, normal = set_table(model, data, direction, deg * tau * tau * (3.0 - 2.0 * tau))
        mujoco.mj_step(model, data)
        lean = ms.angle_between(ms.up(data), normal)
        if lean > TIPPED_DEG:
            return "tips"
        here = data.body("chassis").xpos
        if tau >= 1.0 and not held:
            start, held = here.copy(), True
        # A tip pivots the origin about the tipping edge, so only a still-flat robot has slid.
        if lean < FLAT_DEG and (np.linalg.norm(here - origin) * 1000.0 > SLID_FAR_MM or
                                (held and np.linalg.norm(here - start) * 1000.0 > SLID_MM)):
            return "slides"
    return "stands"


def sim_angle(model, data, direction, guess):
    """The steepest table the robot stands on, found by halving around a guess, deg."""
    lo, hi = max(0.0, guess - 6.0), guess + 6.0
    if outcome(model, data, direction, lo) != "stands":
        lo = 0.0
    if outcome(model, data, direction, hi) != "tips":
        hi = 60.0
    top = outcome(model, data, direction, hi)
    assert top == "tips", ("at %.1f deg it %s: the table's grip must exceed tan(tip angle), "
                           "so a steep tip needs a mu above 1.5" % (hi, top))
    while hi - lo > RESOLUTION_DEG:
        mid = (lo + hi) / 2.0
        result = outcome(model, data, direction, mid)
        assert result != "slides", "slid at %.1f deg: the table's grip is too low" % mid
        lo, hi = (mid, hi) if result == "stands" else (lo, mid)
    return (lo + hi) / 2.0


def paper_angle(model, data, direction):
    """Tip angle from geometry alone: where the wheels touch the level table, and the CG."""
    place(model, data, direction, 0.0)
    while data.time < 1.0:
        mujoco.mj_step(model, data)
    touch = ms.wheel_contacts(model, data)
    assert len(touch) == len(ms.wheels(model)), "a wheel is off the table: %s" % sorted(touch)
    poly = ms.hull([p[:2] for p in touch.values()])
    cg = data.subtree_com[model.body("chassis").id]
    r = ms.exit_distance(cg[:2], ms.heading(direction), poly)
    return math.degrees(math.atan2(r, cg[2]))
