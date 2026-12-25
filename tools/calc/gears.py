"""What a gearbox makes of a motor: torque, speed, and the inertia that somebody feels who pushes the joint.

  python tools/calc/gears.py --motor-torque 0.4 --motor-speed 300 --ratio 5 --efficiency 90 --rotor-inertia 57 --load-inertia 0.02

The page wiki/concepts/gears-and-quasi-direct-drive.md explains the formula.
"""

import math

from calculator import Input, Output, run

INPUTS = [
    Input("motor_torque", "N·m", "of the bare motor, before the gears", 0.0001, 1000),
    Input("motor_speed", "rpm", "of the bare motor at that torque", 0.1, 200000),
    Input("ratio", ": 1", "turns of the motor for one turn of the joint; 60 and 20 teeth make 3", 0.05, 5000),
    Input("efficiency", "%", "of the whole gearbox, from its data sheet", 1, 100),
    Input("rotor_inertia", "g·cm²", "of the motor's rotor, from its data sheet; 1 kg·m² is 10,000,000 g·cm²", 0.001, 1e7),
    Input("load_inertia", "kg·m²", "of what the joint turns: mass × distance², added up", 0.000001, 10000),
]
OUTPUTS = [
    Output("torque", "N·m", "at the joint"),
    Output("speed", "rpm", "at the joint"),
    Output("felt_inertia", "kg·m²", "of the rotor, as the joint feels it: ratio² times its own"),
    Output("rotor_share", "%", "of the whole inertia that comes from the rotor: the higher, the harder a knock hits the gears"),
    Output("quickest_ratio", ": 1", "at which this motor starts this load fastest, without friction and gravity"),
]


def calculate(motor_torque, motor_speed, ratio, efficiency, rotor_inertia, load_inertia):
    rotor = rotor_inertia / 1e7
    felt = ratio**2 * rotor
    return {
        "torque": motor_torque * ratio * efficiency / 100,
        "speed": motor_speed / ratio,
        "felt_inertia": felt,
        "rotor_share": felt / (felt + load_inertia) * 100,
        "quickest_ratio": math.sqrt(load_inertia / rotor),
    }


if __name__ == "__main__":
    run()
