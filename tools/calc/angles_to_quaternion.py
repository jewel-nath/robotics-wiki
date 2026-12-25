"""Turn roll, pitch and yaw into a quaternion, in the order x, y, z, w of ROS.

  python tools/calc/angles_to_quaternion.py --roll 0 --pitch 0 --yaw 90

The angles turn about fixed axes: first roll about x, then pitch about y, then yaw about z, as in REP 103 and in the `rpy` of a URDF.
quaternion_to_angles.py goes the other way. The page wiki/concepts/frames-units-and-rotations.md explains the formula.
"""

import math

from calculator import Input, Output, run

INPUTS = [
    Input("roll", "", "about x, which points forward: right side down is positive", -1e5, 1e5),
    Input("pitch", "", "about y, which points left: nose down is positive", -1e5, 1e5),
    Input("yaw", "", "about z, which points up: a turn to the left is positive", -1e5, 1e5),
    Input("unit", "", "of the three angles; a URDF and all of ROS use radians", default="degrees", choices=("degrees", "radians")),
]
OUTPUTS = [
    Output("x", "", "the first number in ROS", 6),
    Output("y", "", "the second", 6),
    Output("z", "", "the third", 6),
    Output("w", "", "the last one in ROS, the first one in MuJoCo", 6),
]


def calculate(roll, pitch, yaw, unit):
    half = math.pi / 360 if unit == "degrees" else 0.5
    cr = math.cos(roll * half)
    sr = math.sin(roll * half)
    cp = math.cos(pitch * half)
    sp = math.sin(pitch * half)
    cy = math.cos(yaw * half)
    sy = math.sin(yaw * half)
    return {
        "x": sr * cp * cy - cr * sp * sy,
        "y": cr * sp * cy + sr * cp * sy,
        "z": cr * cp * sy - sr * sp * cy,
        "w": cr * cp * cy + sr * sp * sy,
    }


if __name__ == "__main__":
    run()
