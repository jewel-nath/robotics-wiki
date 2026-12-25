"""Where the hand of an arm is, from the angles of its joints: an arm that turns on its base and bends in shoulder, elbow and wrist.

  python tools/calc/forward_kinematics.py --turn 0 --shoulder 90 --elbow -90 --wrist 0 --upper-arm 116 --forearm 135 --hand 159

With all angles at 0 the arm lies stretched out, level and forward. Up is positive. Your servos count from another zero. inverse_kinematics.py goes
the other way. The page wiki/concepts/forward-and-inverse-kinematics.md explains the formula.
"""

import math

from calculator import Input, Output, run

INPUTS = [
    Input("turn", "°", "of the whole arm about the upright axis; to the left is positive", -360, 360),
    Input("shoulder", "°", "of the upper arm above level", -360, 360),
    Input("elbow", "°", "that the forearm bends up from the line of the upper arm", -360, 360),
    Input("wrist", "°", "that the hand bends up from the line of the forearm", -360, 360),
    Input("upper_arm", "mm", "from the shoulder's axis to the elbow's", 1, 10000),
    Input("forearm", "mm", "from the elbow's axis to the wrist's", 1, 10000),
    Input("hand", "mm", "from the wrist's axis to the point between the fingers", 0, 10000),
    Input("shoulder_height", "mm", "of the shoulder's axis above the point that you count from", -10000, 10000, default=0),
    Input("shoulder_ahead", "mm", "of the shoulder's axis from the upright axis", -10000, 10000, default=0),
]
OUTPUTS = [
    Output("x", "mm", "of the hand, forward"),
    Output("y", "mm", "of the hand, to the left"),
    Output("z", "mm", "of the hand, up"),
    Output("pitch", "°", "of the hand above level; -90 points straight down"),
]


def calculate(turn, shoulder, elbow, wrist, upper_arm, forearm, hand, shoulder_height, shoulder_ahead):
    first = math.radians(shoulder)
    second = first + math.radians(elbow)
    third = second + math.radians(wrist)
    out = shoulder_ahead + upper_arm * math.cos(first) + forearm * math.cos(second) + hand * math.cos(third)
    return {
        "x": out * math.cos(math.radians(turn)),
        "y": out * math.sin(math.radians(turn)),
        "z": shoulder_height + upper_arm * math.sin(first) + forearm * math.sin(second) + hand * math.sin(third),
        "pitch": shoulder + elbow + wrist,
    }


if __name__ == "__main__":
    run()
