"""The angles of an arm's joints that bring its hand to a point: an arm that turns on its base and bends in shoulder, elbow and wrist.

  python tools/calc/inverse_kinematics.py --x 250 --y 0 --z 20 --pitch -90 --upper-arm 116 --forearm 135 --hand 159 --shoulder-height 117 --shoulder-ahead 30

With all angles at 0 the arm lies stretched out, level and forward. Up is positive. Your servos count from another zero and have limits, and the
sum sees neither the table nor the arm itself in the way. forward_kinematics.py goes the other way. The page
wiki/concepts/forward-and-inverse-kinematics.md explains the formula.
"""

import math

from calculator import Input, Output, run

INPUTS = [
    Input("x", "mm", "of the point, forward", -20000, 20000),
    Input("y", "mm", "of the point, to the left", -20000, 20000),
    Input("z", "mm", "of the point, up", -20000, 20000),
    Input("pitch", "°", "of the hand above level; -90 comes straight from above", -360, 360),
    Input("upper_arm", "mm", "from the shoulder's axis to the elbow's", 1, 10000),
    Input("forearm", "mm", "from the elbow's axis to the wrist's", 1, 10000),
    Input("hand", "mm", "from the wrist's axis to the point between the fingers", 0, 10000),
    Input("shoulder_height", "mm", "of the shoulder's axis above the point that you count from", -10000, 10000, default=0),
    Input("shoulder_ahead", "mm", "of the shoulder's axis from the upright axis", -10000, 10000, default=0),
    Input("bend", "", "most points have two answers: with the elbow above or below the line from shoulder to wrist", default="elbow-up", choices=("elbow-up", "elbow-down")),
]
OUTPUTS = [
    Output("turn", "°", "of the whole arm about the upright axis; to the left is positive"),
    Output("shoulder", "°", "of the upper arm above level"),
    Output("elbow", "°", "that the forearm bends up from the line of the upper arm"),
    Output("wrist", "°", "that the hand bends up from the line of the forearm"),
    Output("stretched", "%", "of the way that upper arm and forearm can reach; above about 95 the joints begin to race"),
]


def short_way(angle):
    """The same angle from -180 to 180."""
    return (angle + 180) % 360 - 180


def calculate(x, y, z, pitch, upper_arm, forearm, hand, shoulder_height, shoulder_ahead, bend):
    if math.hypot(x, y) < 0.001:
        raise ValueError("this point lies on the upright axis of the arm, where every turn is right: move it a little")
    down = math.radians(pitch)
    out = math.hypot(x, y) - shoulder_ahead - hand * math.cos(down)  # of the wrist, from the shoulder
    up = z - shoulder_height - hand * math.sin(down)
    far = math.hypot(out, up)
    if far > upper_arm + forearm:
        raise ValueError("out of reach: the wrist would have to be farther from the shoulder than the arm is long")
    if far < abs(upper_arm - forearm) or far < 0.001:
        raise ValueError("out of reach: the wrist would have to be nearer to the shoulder than the arm can fold")
    fold = math.acos(max(-1, min(1, (far**2 - upper_arm**2 - forearm**2) / (2 * upper_arm * forearm))))
    elbow = fold if (bend == "elbow-up") == (out < 0) else -fold  # behind the shoulder, up is the other way round
    shoulder = math.atan2(up, out) - math.atan2(forearm * math.sin(elbow), upper_arm + forearm * math.cos(elbow))
    return {
        "turn": math.degrees(math.atan2(y, x)),
        "shoulder": short_way(math.degrees(shoulder)),
        "elbow": math.degrees(elbow),
        "wrist": short_way(pitch - math.degrees(shoulder) - math.degrees(elbow)),
        "stretched": far / (upper_arm + forearm) * 100,
    }


if __name__ == "__main__":
    run()
