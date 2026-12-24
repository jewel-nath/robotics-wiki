"""Size the motors of a wheeled robot: the torque, speed and power that each driven wheel needs.

  python tools/calc/drive_motor.py --mass 12 --wheel-diameter 101 --speed 0.5

The torque for driving steadily must be below what the motor gives all day, and the torque for starting below what it gives for a
short time. The page wiki/concepts/size-a-drive-motor.md explains the formula.
"""

import math

from calculator import Input, Output, run

GRAVITY = 9.80665  # m/s²

INPUTS = [
    Input("mass", "kg", "the whole robot with battery and load", 0.05, 5000),
    Input("wheel_diameter", "mm", "across the driven wheel with its tyre", 5, 2000),
    Input("speed", "m/s", "the highest speed that you want", 0.01, 20),
    Input("driven_wheels", "", "how many wheels have a motor", 1, 12, default=2, whole=True),
    Input("slope", "°", "the steepest ramp; 4.76 is a wheelchair ramp of 1:12", 0, 45, default=4.76),
    Input("acceleration", "m/s²", "how fast it starts", 0, 20, default=0.5),
    Input("rolling_resistance", "%", "of the weight: about 3 on hard floors and 18 on thick carpet, both on the safe side", 0, 60, default=3),
]
OUTPUTS = [
    Output("push", "N", "of all driven wheels together, when it starts on the ramp"),
    Output("steady_torque", "N·m", "for each wheel, up the ramp at one speed: the motor must give it all day"),
    Output("start_torque", "N·m", "for each wheel, when it starts on the ramp"),
    Output("wheel_speed", "rpm", "at the highest speed"),
    Output("power", "W", "for each wheel, at the shaft, at the moment when it still speeds up near the highest speed"),
]


def calculate(mass, wheel_diameter, speed, driven_wheels, slope, acceleration, rolling_resistance):
    angle = math.radians(slope)
    radius = wheel_diameter / 1000 / 2
    weight = mass * GRAVITY
    steady = weight * math.sin(angle) + weight * math.cos(angle) * rolling_resistance / 100
    push = steady + mass * acceleration
    return {
        "push": push,
        "steady_torque": steady * radius / driven_wheels,
        "start_torque": push * radius / driven_wheels,
        "wheel_speed": speed / (2 * math.pi * radius) * 60,
        "power": push * speed / driven_wheels,
    }


if __name__ == "__main__":
    run()
