"""How fast each wheel must turn for the robot to drive and turn as you want: two wheels, omni wheels, mecanum wheels or swerve modules.

  python tools/calc/wheel_speeds.py --drive mecanum --forward 0.3 --left 0.2 --turn 0 --wheel-diameter 96 --width 300 --length 250

Forward is x, left is y, and a turn to the left is positive, as in ROS (REP 103). robot_speed.py goes the other way. The page
wiki/concepts/wheels-and-odometry.md numbers the wheels and explains the formula.
"""

import math

from calculator import Input, Output, run

DRIVES = ("two-wheels", "omni-3", "omni-4", "mecanum", "swerve")
SIDES = [[1, 1], [1, -1], [-1, 1], [-1, -1]]  # front left, front right, rear left, rear right
SLANTS = [-1, 1, 1, -1]  # of a mecanum wheel's rollers

INPUTS = [
    Input("drive", "", "two-wheels also stands for tracks and four fixed wheels", choices=DRIVES),
    Input("forward", "m/s", "of the robot; backward is negative", -20, 20),
    Input("left", "m/s", "of the robot, sideways; to the right is negative. 0 for two wheels", -20, 20, default=0),
    Input("turn", "°/s", "of the robot; to the right is negative", -3600, 3600),
    Input("wheel_diameter", "mm", "across the wheel with its tyre", 5, 2000),
    Input("width", "mm", "from the left to the right wheel; for omni wheels twice the way from the robot's centre to a wheel", 10, 10000),
    Input("length", "mm", "from the front to the rear axle; only for mecanum and swerve", 0, 10000, default=0),
]
OUTPUTS = [
    Output("wheel_1", "rpm", "left; omni-3 and omni-4: front left; mecanum and swerve: front left"),
    Output("wheel_2", "rpm", "right; omni-3: rear; omni-4: rear left; mecanum and swerve: front right"),
    Output("wheel_3", "rpm", "omni-3: front right; omni-4: rear right; mecanum and swerve: rear left"),
    Output("wheel_4", "rpm", "omni-4: front right; mecanum and swerve: rear right"),
    Output("angle_1", "°", "only swerve: where the wheel points, counted from forward to the left"),
    Output("angle_2", "°", "only swerve"),
    Output("angle_3", "°", "only swerve"),
    Output("angle_4", "°", "only swerve"),
]


def calculate(drive, forward, left, turn, wheel_diameter, width, length):
    if drive == "two-wheels" and left != 0:
        raise ValueError("two wheels cannot drive sideways: set left to 0")
    if (drive == "mecanum" or drive == "swerve") and length == 0:
        raise ValueError("length is missing: this drive needs the way from the front to the rear axle")
    spin = math.radians(turn)
    half_width = width / 2000
    half_length = length / 2000
    speeds = []
    angles = []
    if drive == "two-wheels":
        speeds = [forward - spin * half_width, forward + spin * half_width]
    elif drive == "omni-3" or drive == "omni-4":
        count = 3 if drive == "omni-3" else 4
        for at in range(count):
            place = math.pi / count + 2 * math.pi / count * at  # of the wheel, counted from forward to the left
            speeds.append(-math.sin(place) * forward + math.cos(place) * left + spin * half_width)
    elif drive == "mecanum":
        for at in range(4):
            speeds.append(forward + SLANTS[at] * left - SIDES[at][1] * spin * (half_width + half_length))
    else:
        for at in range(4):
            along = forward - spin * SIDES[at][1] * half_width
            across = left + spin * SIDES[at][0] * half_length
            speeds.append(math.hypot(along, across))
            angles.append(math.degrees(math.atan2(across, along)))
    to_rpm = 60 / (math.pi * wheel_diameter / 1000)
    return {
        "wheel_1": speeds[0] * to_rpm,
        "wheel_2": speeds[1] * to_rpm,
        "wheel_3": speeds[2] * to_rpm if len(speeds) > 2 else "no such wheel",
        "wheel_4": speeds[3] * to_rpm if len(speeds) > 3 else "no such wheel",
        "angle_1": angles[0] if len(angles) > 0 else "fixed",
        "angle_2": angles[1] if len(angles) > 0 else "fixed",
        "angle_3": angles[2] if len(angles) > 0 else "fixed",
        "angle_4": angles[3] if len(angles) > 0 else "fixed",
    }


if __name__ == "__main__":
    run()
