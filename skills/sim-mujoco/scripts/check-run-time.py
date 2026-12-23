"""Do things to a robot while MuJoCo runs, each against an answer worked out by hand: limp, held, pushed, tilted, slippery.

    python check-run-time.py

Eleven cases on two small models, a second or two in all. It must end with `0 wrong`: run it after a MuJoCo upgrade, and copy
the lines you need. What each trick is for is in references/at-run-time.md.
"""
import math

import mujoco

G = 9.81
LIFT_KG, KP, KV = 5.0, 2000.0, 200.0

# a 5 kg lift on a position servo, carrying a camera
LIFT = f"""
<mujoco>
  <option timestep="0.001" integrator="implicitfast"/>
  <worldbody>
    <body name="lift" pos="0 0 1">
      <joint name="lift" type="slide" axis="0 0 1"/>
      <geom type="box" size="0.05 0.05 0.05" mass="{LIFT_KG}"/>
      <camera name="eye" pos="0 0 0.1"/>
    </body>
  </worldbody>
  <actuator><position name="lift" joint="lift" kp="{KP}" kv="{KV}"/></actuator>
</mujoco>"""

# a 10 kg block, 0.2 m wide and 0.4 m high, loose on a floor with much grip
BLOCK = """
<mujoco>
  <option timestep="0.001" integrator="implicitfast" cone="elliptic" impratio="10"/>
  <worldbody>
    <geom name="floor" type="plane" size="5 5 0.1" friction="1.5 0.005 0.0001"/>
    <body name="block" pos="0 0 0.2">
      <freejoint/>
      <geom name="block" type="box" size="0.1 0.1 0.2" mass="10" friction="{grip} 0.005 0.0001" priority="{priority}"/>
    </body>
  </worldbody>
</mujoco>"""

wrong = 0


def check(name, got, want, within):
    global wrong
    ok = abs(got - want) <= within
    wrong += not ok
    print("%-5s %-58s %10.4f, by hand %10.4f" % ("ok" if ok else "WRONG", name, got, want))


def load(xml):
    model = mujoco.MjModel.from_xml_string(xml)
    return model, mujoco.MjData(model)


def run(model, data, seconds, each=None):
    for _ in range(round(seconds / model.opt.timestep)):
        if each:
            each()
        mujoco.mj_step(model, data)


def lift_cases():
    model, data = load(LIFT)
    sag = LIFT_KG * G / KP
    run(model, data, 3)
    check("a loaded servo stands below its setpoint, m", -data.qpos[0], sag, 1e-5)

    data.ctrl[0] = data.actuator_length[0]      # "hold where you are"
    run(model, data, 3)
    check("asked to hold where it stands, it drops as much again, m", -data.qpos[0], 2 * sag, 1e-5)

    worst = {}
    for when in ("before the step", "between its halves"):
        model, data = load(LIFT)
        worst[when] = 0.0
        for _ in range(300):                    # damping only: the setpoint follows the joint
            if when == "before the step":
                data.ctrl[0] = data.actuator_length[0]      # still the last step's length
            mujoco.mj_step1(model, data)
            if when == "between its halves":
                data.ctrl[0] = data.actuator_length[0]
            speed = data.actuator_velocity[0]
            mujoco.mj_step2(model, data)
            worst[when] = max(worst[when], abs(data.actuator_force[0] + KV * speed))
    check("setpoint on its own length: only damping is left, N", worst["between its halves"], 0.0, 1e-9)
    check("and it sinks at weight / damping, m/s", -data.qvel[0], LIFT_KG * G / KV, 2e-3)
    print("      set before mj_step instead, the length is one step old and the force %.2f N off" % worst["before the step"])

    model, data = load(LIFT)
    model.actuator_group[0] = 1                 # limp at run time, with no new compile
    model.opt.disableactuator = 1 << 1
    run(model, data, 0.2)
    check("its group switched off: no force at all, N", data.actuator_force[0], 0.0, 0.0)
    check("so it falls, m/s", -data.qvel[0], G * 0.2, 1e-3)

    model, data = load(LIFT)
    data.qpos[0] = 0.5
    mujoco.mj_forward(model, data)
    data.qpos[0] = 0.0
    mujoco.mj_kinematics(model, data)
    check("mj_kinematics moves the body and leaves the camera behind, m", data.cam_xpos[0, 2] - data.xpos[1, 2], 0.6, 1e-9)
    mujoco.mj_comPos(model, data)
    mujoco.mj_camlight(model, data)
    check("mj_comPos and mj_camlight bring the camera too, m", data.cam_xpos[0, 2] - data.xpos[1, 2], 0.1, 1e-9)


def leans(degrees):
    """Does the block fall when gravity is turned, as on a floor tipped by that angle?"""
    model, data = load(BLOCK.format(grip=1.5, priority=0))
    a = math.radians(degrees)
    model.opt.gravity[:] = G * math.sin(a), 0, -G * math.cos(a)
    run(model, data, 2)
    return data.xmat[1].reshape(3, 3)[2, 2] < 0.9


def block_cases():
    low, high = 0.0, 45.0
    while high - low > 0.1:
        middle = (low + high) / 2
        low, high = (low, middle) if leans(middle) else (middle, high)
    check("gravity turned instead of the floor: it tips at, degrees", high, math.degrees(math.atan(0.1 / 0.2)), 0.5)

    model, data = load(BLOCK.format(grip=1.5, priority=0))
    data.xfrc_applied[1, 2] = 1.5 * 10 * G      # a push at the centre of mass, in the world's frame, until changed
    run(model, data, 0.5)
    check("pushed up with 1.5 times its weight, it rises at, m/s2", data.qvel[2] / 0.5, 0.5 * G, 0.02)

    slid = []
    for priority in (0, 1):                     # its own grip of 0.01 counts only when it outranks the floor
        model, data = load(BLOCK.format(grip=0.01, priority=priority))
        model.opt.gravity[:] = G * math.sin(math.radians(10)), 0, -G * math.cos(math.radians(10))
        run(model, data, 0.5)
        slid.append(data.qpos[0])
    want = 0.5 * G * (math.sin(math.radians(10)) - 0.01 * math.cos(math.radians(10))) * 0.5 ** 2
    check("grip 0.01 on a 10 degree floor, priority 1: it slides, m", slid[1], want, 0.005)
    print("      with priority 0 the floor's grip of 1.5 counts, and it moved %.4f m" % slid[0])


print("MuJoCo", mujoco.__version__)
lift_cases()
block_cases()
print("%d wrong" % wrong)
raise SystemExit(wrong > 0)
