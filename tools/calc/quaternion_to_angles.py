"""Turn a quaternion into roll, pitch and yaw, the fixed-axis angles that ROS uses (REP 103).

  python tools/calc/quaternion_to_angles.py --x 0 --y 0 --z 0.7071 --w 0.7071

The order is x, y, z, w, as in the messages of ROS. MuJoCo, Eigen's constructor and many papers put w first. angles_to_quaternion.py goes the other
way. The page wiki/concepts/frames-units-and-rotations.md explains the formula.
"""

import math

from calculator import Input, Output, run

INPUTS = [
    Input("x", "", "the first number in ROS", -1e6, 1e6),
    Input("y", "", "the second", -1e6, 1e6),
    Input("z", "", "the third", -1e6, 1e6),
    Input("w", "", "the last one in ROS, the first one in MuJoCo: 1 when nothing is turned", -1e6, 1e6),
]
OUTPUTS = [
    Output("roll", "°", "about x, which points forward: right side down is positive"),
    Output("pitch", "°", "about y, which points left: nose down is positive"),
    Output("yaw", "°", "about z, which points up: a turn to the left is positive"),
    Output("turned", "°", "in all, about one slanted axis"),
    Output("length", "", "of the quaternion as given. It must be 1; the angles are computed as if it were", 4),
]


def calculate(x, y, z, w):
    length = math.sqrt(x * x + y * y + z * z + w * w)
    if length < 1e-9:
        raise ValueError("four zeros are no rotation: the message was never filled in")
    a = x / length
    b = y / length
    c = z / length
    d = w / length
    slope = max(-1, min(1, 2 * (d * b - c * a)))  # the sine of the pitch
    roll = math.atan2(2 * (d * a + b * c), 1 - 2 * (a * a + b * b))
    yaw = math.atan2(2 * (d * c + a * b), 1 - 2 * (b * b + c * c))
    if abs(slope) > 0.9999999:  # straight up or down: roll and yaw turn about the same axis, so all of it is called yaw
        roll = 0
        yaw = math.atan2(2 * (d * c - a * b), 1 - 2 * (a * a + c * c))
    return {
        "roll": math.degrees(roll),
        "pitch": math.degrees(math.asin(slope)),
        "yaw": math.degrees(yaw),
        "turned": math.degrees(2 * math.atan2(math.sqrt(a * a + b * b + c * c), abs(d))),
        "length": length,
    }


if __name__ == "__main__":
    run()
