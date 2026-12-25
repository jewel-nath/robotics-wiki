"""Size the motor of an arm's joint: the torque at full reach, and how much of the motor's all-day torque it takes.

  python tools/calc/arm_joint.py --load 0.1 --reach 410 --arm-mass 0.385 --rated-torque 0.98

The arm is stretched out level, which is the hardest pose. Run it once for each joint, from the hand inwards; reach and arm mass count from
that joint. The page wiki/concepts/size-an-arm-joint.md explains the formula.
"""

import math

from calculator import Input, Output, run

GRAVITY = 9.80665  # m/s²

INPUTS = [
    Input("load", "kg", "the thing that the hand carries", 0, 500),
    Input("reach", "mm", "from the joint to the middle of the load, with the arm stretched out level", 5, 10000),
    Input("arm_mass", "kg", "everything beyond the joint: links, motors, gripper, cables", 0, 500),
    Input("rated_torque", "N·m", "what the motor holds all day, behind its gears. Not the stall or peak torque; 10 kg·cm are 0.98 N·m", 0.001, 5000),
    Input("arm_middle", "%", "of the reach: where the arm's centre of mass is", 1, 100, default=50),
    Input("acceleration", "°/s²", "how fast the joint starts; 180 brings it to half a turn a second in one second", 0, 20000, default=180),
]
OUTPUTS = [
    Output("holding_torque", "N·m", "to hold the arm still, level"),
    Output("holding_torque_kg_cm", "kg·cm", "the same in the unit of the servo shops"),
    Output("moving_torque", "N·m", "to start upwards from there: compare it with the peak torque"),
    Output("share_of_rated", "%", "of the rated torque, only for holding. Plan with 67 or less"),
    Output("heaviest_load", "kg", "that keeps half of the holding torque in reserve; 0 when the bare arm is too heavy already"),
]


def calculate(load, reach, arm_mass, rated_torque, arm_middle, acceleration):
    far = reach / 1000
    middle = far * arm_middle / 100
    arm = arm_mass * GRAVITY * middle
    hold = load * GRAVITY * far + arm
    inertia = load * far**2 + arm_mass * middle**2 * 4 / 3  # the arm as an even rod whose middle is there
    return {
        "holding_torque": hold,
        "holding_torque_kg_cm": hold / GRAVITY * 100,
        "moving_torque": hold + inertia * math.radians(acceleration),
        "share_of_rated": hold / rated_torque * 100,
        "heaviest_load": max(0, (rated_torque / 1.5 - arm) / (GRAVITY * far)),
    }


if __name__ == "__main__":
    run()
