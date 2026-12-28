"""How far below its goal a position servo of an arm comes to rest under a load, and how far to move the goal so that it does not.

  python tools/calc/servo_sag.py --torque 0.45 --voltage 12 --stall-current 2.7 --no-load-speed 45 --gain 32 --lever 291

For Feetech's STS servos, whose P gain gives a quarter of a thousandth of full power for each count of error, and without their I gain.
Friction is left out: the servo stops a few tenths of a degree higher or lower, by the side from which it came. The page
wiki/concepts/why-a-servo-arm-sags.md explains the sum.
"""

import math

from calculator import Input, Output, run

COUNTS = 4096
POWER_PER_COUNT = 0.001 / 4  # of full power, for one count of error and a P of 1

INPUTS = [
    Input("torque", "N·m", "that the load and the arm's own weight ask of this joint, here and now", 0, 1000),
    Input("voltage", "V", "that the servo gets", 1, 100),
    Input("stall_current", "A", "from the servo's data sheet, at this voltage", 0.01, 1000),
    Input("no_load_speed", "rpm", "from the servo's data sheet, at this voltage", 0.1, 10000),
    Input("gain", "", "P of the servo's position loop: 32 as Feetech sends it, 16 after LeRobot has connected", 1, 254),
    Input("lever", "mm", "from this joint to the hand", 0, 5000),
]
OUTPUTS = [
    Output("motor_torque", "N·m", "of the motor at full power, before the gears' friction takes its part. The stall torque of the sheet is what is left behind it"),
    Output("power", "%", "of full power, only to hold still"),
    Output("sag", "°", "that the joint stays below its goal"),
    Output("sag_counts", "counts", "the same, of 4,096 in a turn: add this to the goal to come to rest where you want"),
    Output("hand_low", "mm", "that this joint alone puts the hand off its place"),
]


def calculate(torque, voltage, stall_current, no_load_speed, gain, lever):
    motor = voltage * stall_current / (no_load_speed * 2 * math.pi / 60)
    power = torque / motor
    if power > 1:
        return {"motor_torque": motor, "power": power * 100, "sag": "it falls", "sag_counts": "it falls", "hand_low": "it falls"}
    counts = power / (gain * POWER_PER_COUNT)
    angle = counts * 2 * math.pi / COUNTS
    return {"motor_torque": motor, "power": power * 100, "sag": math.degrees(angle), "sag_counts": counts, "hand_low": angle * lever}


if __name__ == "__main__":
    run()
