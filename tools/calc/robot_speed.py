"""Where a robot drives when its wheels turn: its speed, and its new place after a while. This is odometry.

  python tools/calc/robot_speed.py --drive two-wheels --wheel-1 50 --wheel-2 60 --wheel-diameter 66 --width 160 --time 2

The opposite of wheel_speeds.py, with the same numbers of the wheels. Wheels that slip make every result wrong, and no formula sees it. The page
wiki/concepts/wheels-and-odometry.md explains the formula.
"""

import math

from calculator import Input, Output, run

DRIVES = ("two-wheels", "omni-3", "omni-4", "mecanum", "swerve")
SIDES = [[1, 1], [1, -1], [-1, 1], [-1, -1]]  # front left, front right, rear left, rear right
SLANTS = [-1, 1, 1, -1]  # of a mecanum wheel's rollers

INPUTS = [
    Input("drive", "", "two-wheels also stands for tracks and four fixed wheels", choices=DRIVES),
    Input("wheel_1", "rpm", "left; omni: front left; mecanum and swerve: front left", -20000, 20000),
    Input("wheel_2", "rpm", "right; omni-3: rear; omni-4: rear left; mecanum and swerve: front right", -20000, 20000),
    Input("wheel_3", "rpm", "omni-3: front right; omni-4: rear right; mecanum and swerve: rear left", -20000, 20000, default=0),
    Input("wheel_4", "rpm", "omni-4: front right; mecanum and swerve: rear right", -20000, 20000, default=0),
    Input("angle_1", "°", "only swerve: where the wheel points, counted from forward to the left", -360, 360, default=0),
    Input("angle_2", "°", "only swerve", -360, 360, default=0),
    Input("angle_3", "°", "only swerve", -360, 360, default=0),
    Input("angle_4", "°", "only swerve", -360, 360, default=0),
    Input("wheel_diameter", "mm", "across the wheel with its tyre", 5, 2000),
    Input("width", "mm", "from the left to the right wheel; for omni wheels twice the way from the robot's centre to a wheel", 10, 10000),
    Input("length", "mm", "from the front to the rear axle; only for mecanum and swerve", 0, 10000, default=0),
    Input("time", "s", "that the wheels keep these speeds", 0, 600, default=1),
]
OUTPUTS = [
    Output("forward", "m/s", "of the robot"),
    Output("left", "m/s", "of the robot, sideways"),
    Output("turn", "°/s", "of the robot; to the left is positive"),
    Output("x", "m", "ahead of where it started, after the time"),
    Output("y", "m", "to the left of where it started"),
    Output("heading", "°", "how far it has turned"),
    Output("fight", "m/s", "by how much a wheel's speed differs from what the others say: near 0, or a wheel slips or its number is wrong"),
]


def calculate(drive, wheel_1, wheel_2, wheel_3, wheel_4, angle_1, angle_2, angle_3, angle_4, wheel_diameter, width, length, time):
    if (drive == "mecanum" or drive == "swerve") and length == 0:
        raise ValueError("length is missing: this drive needs the way from the front to the rear axle")
    rim = math.pi * wheel_diameter / 1000 / 60
    speeds = [wheel_1 * rim, wheel_2 * rim, wheel_3 * rim, wheel_4 * rim]
    points = [math.radians(angle_1), math.radians(angle_2), math.radians(angle_3), math.radians(angle_4)]
    half_width = width / 2000
    half_length = length / 2000
    forward = 0
    left = 0
    spin = 0
    fight = 0
    if drive == "two-wheels":
        forward = (speeds[0] + speeds[1]) / 2
        spin = (speeds[1] - speeds[0]) / (2 * half_width)
    elif drive == "omni-3" or drive == "omni-4":
        count = 3 if drive == "omni-3" else 4
        for at in range(count):
            place = math.pi / count + 2 * math.pi / count * at
            forward -= 2 / count * math.sin(place) * speeds[at]
            left += 2 / count * math.cos(place) * speeds[at]
            spin += speeds[at] / count / half_width
        for at in range(count):
            place = math.pi / count + 2 * math.pi / count * at
            fight = max(fight, abs(speeds[at] + math.sin(place) * forward - math.cos(place) * left - spin * half_width))
    elif drive == "mecanum":
        lever = half_width + half_length
        for at in range(4):
            forward += speeds[at] / 4
            left += SLANTS[at] * speeds[at] / 4
            spin -= SIDES[at][1] * speeds[at] / 4 / lever
        for at in range(4):
            fight = max(fight, abs(speeds[at] - forward - SLANTS[at] * left + SIDES[at][1] * spin * lever))
    else:
        for at in range(4):
            along = speeds[at] * math.cos(points[at])
            across = speeds[at] * math.sin(points[at])
            forward += along / 4
            left += across / 4
            spin += (across * SIDES[at][0] * half_length - along * SIDES[at][1] * half_width) / (4 * (half_length**2 + half_width**2))
        for at in range(4):
            along = speeds[at] * math.cos(points[at]) - forward + spin * SIDES[at][1] * half_width
            across = speeds[at] * math.sin(points[at]) - left - spin * SIDES[at][0] * half_length
            fight = max(fight, math.hypot(along, across))
    turned = spin * time
    ahead = time  # the way of a curve, seen from its start: for a straight line speed times time
    aside = 0
    if abs(turned) > 1e-6:
        ahead = math.sin(turned) / spin
        aside = (1 - math.cos(turned)) / spin
    return {
        "forward": forward,
        "left": left,
        "turn": math.degrees(spin),
        "x": forward * ahead - left * aside,
        "y": forward * aside + left * ahead,
        "heading": math.degrees(turned),
        "fight": fight,
    }


if __name__ == "__main__":
    run()
