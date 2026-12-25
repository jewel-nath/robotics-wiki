"""The slope and the braking at which a robot tips over, and how the braking that you want compares.

  python tools/calc/tipping.py --height 400 --edge 120 --speed 0.8 --braking 1

Braking forwards tips it over the front; use the same numbers sideways for a curve. The robot counts as one stiff block on hard ground: soft
tyres, an arm that swings, a sill or somebody's push tip it earlier. The page wiki/concepts/tipping-and-braking.md explains the formula.
"""

import math

from calculator import Input, Output, run

GRAVITY = 9.80665  # m/s²

INPUTS = [
    Input("height", "mm", "of the centre of mass above the floor, with load and with the arm where it is worst", 1, 10000),
    Input("edge", "mm", "level from the centre of mass to the line between the wheels over which it tips", 0.1, 10000),
    Input("speed", "m/s", "the highest one", 0, 20),
    Input("braking", "m/s²", "that you command, or that a sudden stop gives", 0.01, 100),
    Input("slope", "°", "down which it drives while it brakes; 4.76 is a wheelchair ramp of 1:12", 0, 45, default=4.76),
]
OUTPUTS = [
    Output("tips_at_slope", "°", "standing still"),
    Output("tips_at_braking", "m/s²", "on level ground"),
    Output("tips_on_the_slope_at", "m/s²", "of braking while it drives down your slope"),
    Output("margin", "×", "that braking divided by yours. Below 1 it tips; plan with 2 or more"),
    Output("stopping_way", "m", "from the highest speed at your braking, after the robot has reacted"),
    Output("tightest_curve", "m", "radius at the highest speed on level ground before it tips, if the edge is the one at the side"),
    Output("grip", "", "friction that the tyres need for your braking on the slope. If the floor gives less, it slides first"),
]


def calculate(height, edge, speed, braking, slope):
    lean = math.radians(slope)
    ratio = edge / height
    if math.tan(lean) >= ratio:
        raise ValueError("it tips on this slope while it stands still: lower the mass or widen the stance")
    level = GRAVITY * ratio
    on_slope = GRAVITY * (ratio * math.cos(lean) - math.sin(lean))
    return {
        "tips_at_slope": math.degrees(math.atan(ratio)),
        "tips_at_braking": level,
        "tips_on_the_slope_at": on_slope,
        "margin": on_slope / braking,
        "stopping_way": speed**2 / (2 * braking),
        "tightest_curve": speed**2 / level,
        "grip": braking / (GRAVITY * math.cos(lean)) + math.tan(lean),
    }


if __name__ == "__main__":
    run()
