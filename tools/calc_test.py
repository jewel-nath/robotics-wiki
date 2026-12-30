#!/usr/bin/env python3
# /// script
# requires-python = ">=3.12"
# dependencies = ["pyyaml>=6"]
# ///
"""Check the calculators of tools/calc/ against something that is not their own formula: there and back, an energy balance, a simulation,
a limit that must come out, a packet printed by its maker, or a figure that somebody else published.

  uv run tools/calc_test.py

A few seconds, without Node and without a network. It runs on GitHub. tools/site/calculators_test.py is another test: it compares each calculator with
its translation for the website, and would not see a formula that is wrong in both.
"""

from __future__ import annotations

import math
import random
import sys
import traceback

from common import calculators, load_calculator, utf8_output

SCRIPTS = {path.stem: load_calculator(path) for path in calculators()}
import calculator  # noqa: E402  beside the scripts, so load_calculator has made it known

GRAVITY = 9.80665
CHECKS = []


def check(what: str):
    """Register a function that raises AssertionError when a calculator is wrong. `what` is the script and how it is checked."""

    def keep(function):
        CHECKS.append((what, function))
        return function

    return keep


def ask(name: str, **given) -> dict:
    """The results of a calculator, with its own defaults for what is not given."""
    return calculator.results(SCRIPTS[name], {key: str(value) for key, value in given.items()})[1]


def near(one: float, other: float, share: float = 1e-6, least: float = 1e-9) -> None:
    assert math.isclose(one, other, rel_tol=share, abs_tol=least), f"{one} is not {other}"


def refused(name: str, **given) -> None:
    try:
        found = ask(name, **given)
    except ValueError:
        return
    raise AssertionError(f"{name} answers {found} where it should refuse")


def times(one: list, other: list) -> list:
    return [[sum(a * b for a, b in zip(row, column)) for column in zip(*other)] for row in one]


def flipped(one: list) -> list:
    return [list(row) for row in zip(*one)]


@check("drive_motor: the power is the climb, the rolling and the gain of speed in one second")
def drive_motor() -> None:
    found = ask("drive_motor", mass=12, wheel_diameter=101, speed=0.5, slope=6, acceleration=0.4, rolling_resistance=5)
    climb = 12 * GRAVITY * 0.5 * math.sin(math.radians(6))
    rolling = 0.05 * 12 * GRAVITY * math.cos(math.radians(6)) * 0.5
    near(found["power"] * 2, climb + rolling + 12 * 0.4 * 0.5)
    near(found["start_torque"] * found["wheel_speed"] * 2 * math.pi / 60, found["power"])


@check("arm_joint: the slope of the energy when the arm rises a little; the SO-101 link by link from its URDF")
def arm_joint() -> None:
    found = ask("arm_joint", load=0.8, reach=500, arm_mass=0.6, rated_torque=9, acceleration=100)
    little = 1e-6  # radians
    near(found["holding_torque"], (0.8 * 0.5 + 0.6 * 0.25) * GRAVITY * math.sin(little) / little)
    parts = sum(0.6 / 1000 * (0.5 * (at + 0.5) / 1000) ** 2 for at in range(1000)) + 0.8 * 0.5**2  # the arm in a thousand slices
    near(found["moving_torque"] - found["holding_torque"], parts * math.radians(100), 1e-5)
    links = [(0.103, 0.0902), (0.104, 0.2142), (0.079, 0.2896), (0.087, 0.3372), (0.012, 0.3522)]  # kg, m from the shoulder
    mass = sum(one for one, _ in links)
    middle = sum(one * at for one, at in links) / mass / 0.41 * 100
    bare = ask("arm_joint", load=0, reach=410, arm_mass=mass, arm_middle=middle, rated_torque=0.98)
    near(bare["holding_torque"], sum(one * at for one, at in links) * GRAVITY)
    limit = ask("arm_joint", load=found["heaviest_load"], reach=500, arm_mass=0.6, rated_torque=9)
    near(limit["share_of_rated"], 100 / 1.5)


@check("leg: the work done when the body rises a little, a step played through in small bits, and the knees of the dog mcdog by its maker's own model")
def leg() -> None:
    given = {"mass": 1, "thigh": 80, "shank": 80, "hip_height": 136, "speed": 0.3, "stride_rate": 2, "foot_lift": 20, "crouch": 60}
    found = ask("leg", **given)
    near(found["knee_standing"], GRAVITY / 4 * math.sqrt(0.08**2 - 0.068**2), 1e-5)  # by hand: the knee of two equal links

    def height(bend: float) -> float:
        return math.sqrt(0.08**2 + 0.08**2 + 2 * 0.08 * 0.08 * math.cos(bend))

    bend = 2 * math.acos(0.068 / 0.08)
    little = 1e-6  # radians. A quarter of the weight rises, and only the knee works, because the foot stays under the hip
    near(found["knee_standing"], GRAVITY / 4 * (height(bend - little) - height(bend + little)) / (2 * little), 1e-5)
    force = [math.pi / 2 * math.sin(math.pi * (at + 0.5) / 1000) for at in range(1000)]  # over a step, for a force of 1 on average
    near(sum(force) / 1000, 1, 1e-5)
    near(found["knee_peak"] / found["knee_trot"], max(force), 1e-5)
    folded = 2 * math.acos(0.058 / 0.08)
    ways = [bend + (folded - bend) * (1 - math.cos(math.pi * at / 1000)) / 2 for at in range(1001)]  # up in an eighth of a second
    speeds = [(b - a) * 8000 for a, b in zip(ways, ways[1:])]
    near(found["knee_speed"], max(speeds), 1e-4)
    near(found["knee_acceleration"], max(abs(b - a) for a, b in zip(speeds, speeds[1:])) * 8000, 0.01)
    # chriremm/mcdog, docs/kinematics-dynamics.md, 4.3: 0.189 to 0.233 N*m on the four knees when it stands, checked by its maker against MuJoCo.
    # There the feet push inwards too, which takes about a tenth off the knees.
    near(ask("leg", mass=1.553, thigh=100, shank=94, hip_height=148.4, speed=0.2)["knee_standing"], 0.211, 0.15)
    refused("leg", **given | {"hip_height": 160})


@check("gears: no energy is won, and no other ratio starts the load faster")
def gears() -> None:
    given = {"motor_torque": 0.4, "motor_speed": 300, "efficiency": 100, "rotor_inertia": 57, "load_inertia": 0.02}
    found = ask("gears", ratio=5, **given)
    near(found["torque"] * found["speed"], 0.4 * 300)
    turning = 0.5 * 57e-7 * (300 * math.pi / 30) ** 2  # the rotor's own energy
    near(0.5 * found["felt_inertia"] * (found["speed"] * math.pi / 30) ** 2, turning)

    def start(ratio: float) -> float:
        one = ask("gears", ratio=ratio, **given)
        return one["torque"] / (one["felt_inertia"] + 0.02)

    best = found["quickest_ratio"]
    assert start(best) > start(best * 1.01) and start(best) > start(best * 0.99)


@check("servo_sag: the compliance that so101-calib measured on a real arm, Rhoban's identified motor and gain")
def servo_sag() -> None:
    sheet = {"voltage": 12, "stall_current": 2.7, "no_load_speed": 45}
    # hujunhan/so101-calib, 16 poses with and without a load at P 32: 1.62, 1.79 and 1.81 degrees for each N*m (read 2026-12-27).
    for measured in (1.62, 1.79, 1.81):
        near(measured, ask("servo_sag", torque=1, gain=32, lever=0, **sheet)["sag"], 0.13)
    # Rhoban's bam for the 12 V STS3215: 2.226 N*m/A and 4.062 ohm; 0.166 of full power for each radian and each unit of P.
    near(2.226 * 12 / 4.062, ask("servo_sag", torque=1, gain=32, lever=0, **sheet)["motor_torque"], 0.06)
    for gain in (8, 16, 32):
        found = ask("servo_sag", torque=0.3, gain=gain, lever=0, **sheet)
        near(found["power"] / 100 / (0.166 * gain), math.radians(found["sag"]), 0.03)
    assert ask("servo_sag", torque=9, gain=16, lever=100, **sheet)["sag"] == "it falls"


@check("motor_heat: never longer than a motor of two heated bodies bears it, with the data sheet of a maxon RE 26")
def motor_heat() -> None:
    to_housing, to_air, winding_time, motor_time, hottest, room = 4.2, 9.7, 15.9, 728, 125, 25  # K/W, s, °C
    rated_heat = (hottest - room) / (to_housing + to_air)  # W in the winding that end at 125 °C
    winding, housing = winding_time / to_housing, motor_time / to_air  # J/K

    def warm(copper: float, steel: float, heat: float, step: float) -> tuple[float, float]:
        loss = heat * rated_heat * (1 + 0.00393 * (copper - 20)) / (1 + 0.00393 * (hottest - 20))  # warm copper resists more
        across = (copper - steel) / to_housing
        return copper + (loss - across) / winding * step, steel + (across - (steel - room) / to_air) / housing * step

    for overload in (1.2, 1.5, 2, 3, 5):
        for earlier in (0, 50, 90):
            copper = steel = room
            for _ in range(8000):
                copper, steel = warm(copper, steel, (earlier / 100) ** 2, 1)
            bears = 0.0
            while copper < hottest and bears < 5000:
                copper, steel = warm(copper, steel, overload**2, 0.02)
                bears += 0.02
            says = ask("motor_heat", torque=overload, rated_torque=1, time_constant=winding_time, earlier_torque=earlier, motion="turning")["longest_time"]
            assert says <= bears + 0.02, f"{overload} times after {earlier} %: says {says:.1f} s, bears {bears:.1f} s"
    still = ask("motor_heat", torque=1 / math.sqrt(2), rated_torque=1, time_constant=10)
    near(still["heat"], 100)
    assert ask("motor_heat", torque=0.7, rated_torque=1, time_constant=10)["longest_time"] == "no limit from heat"


@check("battery: taking out the energy minute by minute")
def battery() -> None:
    given = {"average_power": 165, "peak_power": 1300, "nominal_voltage": 25.6, "empty_voltage": 22.4}
    found = ask("battery", capacity=24, **given)
    left, hours = 24 * 25.6 * 0.85, 0.0
    while left > 0:
        left -= 165 / 60
        hours += 1 / 60
    near(found["run_time"], hours, 0.01)
    near(ask("battery", capacity=found["capacity_for_an_hour"], **given)["run_time"], 1)
    assert found["peak_current"] >= 1300 / 25.6
    refused("battery", capacity=24, average_power=165, peak_power=100, nominal_voltage=25.6, empty_voltage=22.4)
    refused("battery", capacity=24, average_power=165, peak_power=1300, nominal_voltage=22.4, empty_voltage=25.6)


@check("wire_and_fuse: copper by the wire tables of NBS handbook 100, the bolder table of PowerStream, and in 2000 cases a fuse below its wire")
def wire_and_fuse() -> None:
    script = SCRIPTS["wire_and_fuse"]
    for gauge, ohms, area in ((10, 3.277, 5.261), (12, 5.211, 3.309), (14, 8.286, 2.081), (20, 33.31, 0.5176)):  # Ω for a km at 20 °C, mm²
        near(script.area_of(gauge), area, 0.001)
        near(0.017241 / script.area_of(gauge) * 1000, ohms, 0.002)
    for area, amps in zip(script.AREAS[:-1], script.CLOSED):
        near(script.carried(area, script.CLOSED), amps)
    chance = random.Random(2)
    for _ in range(2000):
        given = {"current": chance.uniform(0.1, 70), "length": chance.uniform(0.1, 5), "voltage": chance.uniform(5, 60), "circuits": chance.randint(1, 6), "air": chance.uniform(10, 60)}
        try:
            found = ask("wire_and_fuse", **given)
        except ValueError:
            continue
        assert 1.25 * given["current"] <= found["fuse"] <= found["wire_carries"]
        assert found["lost_share"] <= 3 + 1e-9
        area = script.area_of(int(found["wire"].split()[0]))
        assert found["metric_wire"] >= area * 0.99
        near(found["wire_heat"], given["current"] ** 2 * 2 * given["length"] * 0.017241 / area * 1.1965, 1e-4)
    for gauge, chassis in ((24, 3.5), (22, 7), (20, 11), (18, 16), (16, 22), (14, 32), (12, 41), (10, 55), (8, 73), (6, 101), (4, 135)):  # the bolder table of PowerStream
        assert script.carried(script.area_of(gauge), script.FREE) < 1.03 * chassis
        assert script.carried(script.area_of(gauge), script.CLOSED) < 0.62 * chassis
    for more in ({"circuits": 3}, {"air": 55}):
        assert ask("wire_and_fuse", current=12, length=1, voltage=24, **more)["wire_carries"] >= 15
    refused("wire_and_fuse", current=90, length=1, voltage=24)
    refused("wire_and_fuse", current=12, length=1, voltage=230)


@check("pid: the end of a P loop on paper, the gain at which it starts to swing, and the ten lines on the page Motion")
def pid() -> None:
    quiet = {"d": 0, "target": 100, "delay": 0}
    for gain in (0.002, 0.01, 0.02):
        found = ask("pid", p=gain, i=0, **quiet)
        near(found["speed_before_brake"], 100 * 200 * gain / (1 + 200 * gain), 1e-3)
        near(found["speed_after_brake"], (100 * 200 * gain - 40) / (1 + 200 * gain), 1e-3, 1e-3)
    near(ask("pid", p=0.01, i=0.05, **quiet)["speed_after_brake"], 100, 1e-3)
    keeps = math.exp(-0.01 / 0.15)
    limit = (1 + keeps) / (1 - keeps) / 200  # where the error of one round comes back just as large with the other sign
    calm = ask("pid", p=limit * 0.9, i=0, top_speed=200, brake=0, seconds=10, **quiet)
    near(calm["speed_before_brake"], 100 * 200 * limit * 0.9 / (1 + 200 * limit * 0.9), 0.01)
    wild = SCRIPTS["pid"].simulate(limit * 1.1, 0, 0, 100, 200, 0.15, 0, 100, 0, 10)
    assert abs(wild[-1][1] - wild[-2][1]) > 5
    speed = total = 0.0  # the program of wiki/education/motion.md
    for step in range(400):
        error = 100 - speed
        total += error * 0.01
        power = max(-1.0, min(1.0, 0.01 * error + 0.05 * total))
        speed += 0.01 / 0.15 * (200.0 * power - (40.0 if step >= 200 else 0.0) - speed)
    near(ask("pid", p=0.01, i=0.05, **quiet)["speed_after_brake"], speed, 0.002)


DRIVES = {"two-wheels": 0, "omni-3": 1, "omni-4": 1, "mecanum": 1, "swerve": 1}


@check("wheel_speeds and robot_speed: there and back; LeKiwi's own code; Modern Robotics 13.10; the path in small steps")
def wheels() -> None:
    chance = random.Random(3)
    size = {"wheel_diameter": 100, "width": 250, "length": 400}
    for drive, sideways in DRIVES.items():
        for _ in range(50):
            forward, left, turn = chance.uniform(-1, 1), sideways * chance.uniform(-1, 1), chance.uniform(-200, 200)
            wheel = ask("wheel_speeds", drive=drive, forward=forward, left=left, turn=turn, **size)
            given = {name: value for name, value in wheel.items() if not isinstance(value, str)}
            back = ask("robot_speed", drive=drive, time=2, **given, **size)
            for one, other in ((back["forward"], forward), (back["left"], left), (back["turn"], turn), (back["fight"], 0)):
                near(one, other, 1e-6, 1e-6)
            x = y = 0.0
            for at in range(20000):  # the same drive in steps of 0.1 ms
                way = math.radians(turn) * (at + 0.5) * 1e-4
                x += (forward * math.cos(way) - left * math.sin(way)) * 1e-4
                y += (forward * math.sin(way) + left * math.cos(way)) * 1e-4
            near(back["x"], x, 1e-4, 1e-5)
            near(back["y"], y, 1e-4, 1e-5)
            to_rad = 2 * math.pi / 60
            if drive == "omni-3":  # LeRobot, lekiwi.py: rows [cos a, sin a, 0.125] with a = 150°, -90°, 30°, wheels of 50 mm radius
                for name, a in (("wheel_1", 150), ("wheel_2", -90), ("wheel_3", 30)):
                    near(wheel[name] * to_rad, (math.cos(math.radians(a)) * forward + math.sin(math.radians(a)) * left + 0.125 * math.radians(turn)) / 0.05, 1e-6, 1e-6)
            if drive == "mecanum":  # its wheels run front left, front right, rear right, rear left
                both, spin = 0.2 + 0.125, math.radians(turn)
                for name, row in (("wheel_1", (-both, 1, -1)), ("wheel_2", (both, 1, 1)), ("wheel_4", (both, 1, -1)), ("wheel_3", (-both, 1, 1))):
                    near(wheel[name] * to_rad, (row[0] * spin + row[1] * forward + row[2] * left) / 0.05, 1e-6, 1e-6)
    assert ask("robot_speed", drive="mecanum", wheel_1=50, wheel_2=50, wheel_3=50, wheel_4=20, **size)["fight"] > 0.03
    refused("wheel_speeds", drive="two-wheels", forward=0, left=1, turn=0, **size)
    refused("wheel_speeds", drive="mecanum", forward=0, turn=0, wheel_diameter=100, width=250)


def matrix(roll: float, pitch: float, yaw: float) -> list:
    """Rz(yaw) · Ry(pitch) · Rx(roll): first about x, all axes fixed."""
    (cr, sr), (cp, sp), (cy, sy) = ((math.cos(one), math.sin(one)) for one in map(math.radians, (roll, pitch, yaw)))
    return times([[cy, -sy, 0], [sy, cy, 0], [0, 0, 1]], times([[cp, 0, sp], [0, 1, 0], [-sp, 0, cp]], [[1, 0, 0], [0, cr, -sr], [0, sr, cr]]))


def turned_by(q: dict, point: list) -> list:
    """The point after q · p · q*, by plain multiplication of quaternions."""

    def product(a, b):
        return [a[0] * b[0] - a[1] * b[1] - a[2] * b[2] - a[3] * b[3], a[0] * b[1] + a[1] * b[0] + a[2] * b[3] - a[3] * b[2], a[0] * b[2] - a[1] * b[3] + a[2] * b[0] + a[3] * b[1], a[0] * b[3] + a[1] * b[2] - a[2] * b[1] + a[3] * b[0]]

    one = [q["w"], q["x"], q["y"], q["z"]]
    return product(product(one, [0, *point]), [one[0], -one[1], -one[2], -one[3]])[1:]


@check("quaternion_to_angles and angles_to_quaternion: three rotation matrices multiplied, there and back, straight up and down too")
def rotations() -> None:
    chance = random.Random(4)
    for at in range(500):
        roll, pitch, yaw = chance.uniform(-180, 180), 90 * (-1) ** at if at < 40 else chance.uniform(-89.9, 89.9), chance.uniform(-180, 180)
        q = ask("angles_to_quaternion", roll=roll, pitch=pitch, yaw=yaw)
        expected = matrix(roll, pitch, yaw)
        for column in range(3):
            for one, other in zip(turned_by(q, [float(column == at) for at in range(3)]), flipped(expected)[column]):
                near(one, other, 1e-6, 1e-9)
        back = ask("quaternion_to_angles", **{name: value * 3 for name, value in q.items()})
        near(back["length"], 3)
        for row, other in zip(matrix(back["roll"], back["pitch"], back["yaw"]), expected):
            for one, two in zip(row, other):
                near(one, two, 1e-5, 1e-3 if at < 40 else 1e-7)
        near(math.cos(math.radians(back["turned"])), (expected[0][0] + expected[1][1] + expected[2][2] - 1) / 2, 1e-5, 1e-7)
    left = turned_by(ask("angles_to_quaternion", roll=0, pitch=0, yaw=90), [1, 0, 0])
    near(left[1], 1)  # REP 103: yaw 90° turns what points forward to the left
    refused("quaternion_to_angles", x=0, y=0, z=0, w=0)


@check("inverse_kinematics and forward_kinematics: there and back with both elbows, and turning matrices joint by joint")
def kinematics() -> None:
    chance = random.Random(5)
    arm = {"upper_arm": 116, "forearm": 135, "hand": 159, "shoulder_height": 117, "shoulder_ahead": 30}
    done = 0
    while done < 400:
        point = {"x": chance.uniform(-450, 450), "y": chance.uniform(-450, 450), "z": chance.uniform(-200, 500), "pitch": chance.uniform(-180, 180)}
        try:
            up, low = (ask("inverse_kinematics", bend=bend, **point, **arm) for bend in ("elbow-up", "elbow-down"))
        except ValueError:
            continue
        done += 1
        out = math.hypot(point["x"], point["y"]) - 30 - 159 * math.cos(math.radians(point["pitch"]))
        line = math.atan2(point["z"] - 117 - 159 * math.sin(math.radians(point["pitch"])), out)  # from shoulder to wrist
        for found, side in ((up, 1), (low, -1)):
            joints = {name: found[name] for name in ("turn", "shoulder", "elbow", "wrist")}
            hand = ask("forward_kinematics", **joints, **arm)
            for name in ("x", "y", "z"):
                near(hand[name], point[name], 1e-6, 1e-5)
            near(math.cos(math.radians(hand["pitch"] - point["pitch"])), 1)
            place = [159.0, 0, 0]  # from the hand back to the base, each joint a matrix. A joint that bends up turns about -y
            for angle, ahead in ((found["wrist"], 135), (found["elbow"], 116), (found["shoulder"], 30)):
                place = [row[0] for row in times(matrix(0, -angle, 0), [[one] for one in place])]
                place[0] += ahead
            place = [row[0] for row in times(matrix(0, 0, found["turn"]), [[place[0]], [place[1]], [place[2] + 117]])]
            for one, name in zip(place, ("x", "y", "z")):
                near(one, point[name], 1e-6, 1e-5)
            assert side * math.sin(math.radians(found["shoulder"]) - line) * math.cos(line) > -1e-9, "the elbow is on the wrong side"
    refused("inverse_kinematics", x=500, y=0, z=0, pitch=0, **arm)
    refused("inverse_kinematics", x=0, y=0, z=300, pitch=0, **arm)


@check("tipping: the two poses that the maker of the robot Haller computed, and a block that is just lifted")
def tipping() -> None:
    for edge, slope, braking in ((167, 31.3, 5.97), (104, 17.7, 3.14)):  # wiki/robots/haller.md
        height = edge / math.tan(math.radians(slope))
        found = ask("tipping", height=height, edge=edge, speed=1, braking=1)
        near(found["tips_at_braking"], braking, 0.005)
    found = ask("tipping", height=326, edge=104, speed=0.8, braking=1, slope=5)
    lean = math.radians(5)  # moments about the line of the front wheels, with weight and inertia split along and across the ramp
    near(GRAVITY * math.cos(lean) * 0.104, (GRAVITY * math.sin(lean) + found["tips_on_the_slope_at"]) * 0.326)
    flat = ask("tipping", height=326, edge=104, speed=0.8, braking=1, slope=0)
    near(0.8**2 / flat["tightest_curve"], flat["tips_at_braking"])
    near(flat["stopping_way"], sum(0.8 * (1 - (at + 0.5) / 1000) * 0.8 / 1000 for at in range(1000)))
    refused("tipping", height=1000, edge=50, speed=1, braking=1, slope=5)


@check("position_filter: its own doubt fits its errors over 150 runs, wrong trust is worse, and with a useless camera it is dead reckoning")
def position_filter() -> None:
    def mean(name: str, runs: int, **given) -> float:
        return math.sqrt(sum(ask("position_filter", **(sensors | given), example=at + 1)[name] ** 2 for at in range(runs)) / runs)

    sensors = {"wheel_error": 5, "gyro_error": 1, "camera_error": 50, "camera_every": 2}
    truth = mean("filter", 150)
    near(truth, mean("filter_believes", 150), 0.05)
    assert truth < mean("filter", 150, believed=0.1) and truth < mean("filter", 150, believed=10)
    blind = ask("position_filter", **(sensors | {"camera_error": 5000}), believed=100)
    near(blind["filter"], blind["wheels_and_gyro"], 0.01)
    sharp = ask("position_filter", **(sensors | {"camera_error": 0.1, "camera_every": 0.1}))
    assert sharp["filter"] < 0.03
    assert mean("filter", 50) < mean("camera_alone", 1) and mean("filter", 50) < mean("wheels_and_gyro", 50) < mean("wheels_only", 50)


@check("bus_speed: the packets that ROBOTIS prints, and the longest CAN message bit by bit")
def bus_speed() -> None:
    exact = {"answer_delay": 0, "usb_delay": 0}
    found = ask("bus_speed", bus="dynamixel", joints=2, bit_rate=1000, rate=10, read_bytes=4, write_bytes=4, **exact)
    near(found["round_time"], (16 + 15 + 15 + 24) * 10 / 1000)  # sync read, two answers, sync write
    one = ask("bus_speed", bus="feetech", joints=1, bit_rate=1000, rate=10, read_bytes=2, write_bytes=2, asked="one-by-one", **exact)
    near(one["round_time"], (8 + 8 + 9 + 6) * 10 / 1000)
    for held in range(1, 9):
        open_to_stuffing = 1 + 11 + 1 + 1 + 1 + 4 + 8 * held + 15  # start, address, three flags, length, data, checksum
        longest = open_to_stuffing + (open_to_stuffing - 1) // 4 + 1 + 1 + 1 + 7 + 3  # and end of checksum, answer, end, pause
        can = ask("bus_speed", bus="can", joints=1, bit_rate=1000, rate=10, read_bytes=held, write_bytes=held, **exact)
        near(can["round_time"], 2 * longest / 1000)
    refused("bus_speed", bus="can", joints=1, bit_rate=1000, rate=10, read_bytes=12)


@check("camera_view: a point that is projected into both eyes and measured back")
def camera_view() -> None:
    found = ask("camera_view", distance=2, view_width=87, pixels_across=848, pixels_down=480, baseline=50)
    focal = found["focal_length"]
    near(math.degrees(2 * math.atan(found["sees_across"] / 2 / 2)), 87)
    near(focal * found["sees_across"] / 2 / 2, 424)  # the edge of the view falls on the edge of the picture
    left, right = focal * 0.3 / 2, focal * (0.3 - 0.05) / 2
    measured = focal * 0.05 / (left - right - 0.08)
    near((measured - 2) * 1000, found["depth_error"], 0.02)


@check("command_delay: a hand that is followed millisecond by millisecond")
def command_delay() -> None:
    found = ask("command_delay", picture_rate=20, picture_delay=30, thinking=100, motor_delay=20, hand_speed=0.25, command_rate=50)
    worst = 0
    for happens in range(1, 1000):
        picture = math.ceil(happens / 50) * 50  # one every 50 ms
        worst = max(worst, picture + 30 + 100 + 20 - happens)
    near(worst + 1, found["delay"])  # it happens just after a picture, so one more than whole milliseconds show
    near(found["moved_blind"], 0.25 * found["delay"])
    near(found["speed_for_error"] * found["delay"], 5)
    assert found["steps_to_cover"] / 50 >= 0.1 + 1 / 20 > (found["steps_to_cover"] - 1) / 50


@check("every calculator: the example of its docstring runs, a comma is a decimal point, and 1,200 is refused")
def all_of_them() -> None:
    for name, script in SCRIPTS.items():
        call = next(line for line in script.__doc__.splitlines() if line.startswith(f"  python tools/calc/{name}.py ")).split()[2:]
        assert calculator.answer(script, call)
    near(calculator.number("0,5", "it"), 0.5)
    near(calculator.number("0,125", "it"), 0.125)
    for text in ("1,200", "nonsense", "", "1.200,5"):
        try:
            calculator.number(text, "it")
        except ValueError:
            continue
        raise AssertionError(f"{text!r} is taken for a number")


def main() -> int:
    utf8_output()
    tested = {word for what, _ in CHECKS for word in what.partition(":")[0].replace(" and ", " ").split()}
    wrong = 0
    for name in SCRIPTS.keys() - tested:
        print(f"WRONG {name}: nothing here checks it")
        wrong += 1
    for what, function in CHECKS:
        try:
            function()
        except (AssertionError, ValueError) as fault:
            line = traceback.extract_tb(fault.__traceback__)[1]
            print(f"WRONG {what}\n      line {line.lineno}: {fault or line.line}")
            wrong += 1
        else:
            print(f"ok    {what}")
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
