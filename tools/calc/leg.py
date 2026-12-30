"""What the knee of a walking robot must hold, and how fast its joints must turn, for a leg of two links with the foot under the hip.

  python tools/calc/leg.py --mass 1.55 --thigh 100 --shank 94 --hip-height 148 --speed 0.2 --stride-rate 1.9 --foot-lift 25

For a robot with four legs that trots: two legs carry it at a time, each for half of a stride. The page wiki/concepts/work-out-a-leg.md
explains the sums. Left out: the friction of the gears, a joint for sideways steps, feet that push inwards, landings and pushes.
"""

import math

from calculator import Input, Output, run

GRAVITY = 9.80665  # m/s²

INPUTS = [
    Input("mass", "kg", "of the whole robot, with battery and motors", 0.01, 500),
    Input("thigh", "mm", "from the hip's axis to the knee's axis", 5, 2000),
    Input("shank", "mm", "from the knee's axis to where the foot touches the ground", 5, 2000),
    Input("hip_height", "mm", "of the hip's axis over the ground when it stands; 80 to 85 % of thigh and shank together spares the knee", 5, 4000),
    Input("speed", "m/s", "that it shall walk", 0, 20),
    Input("stride_rate", "1/s", "how often each foot steps in a second. Small robots take 1.5 to 3", 0.1, 20, default=2),
    Input("foot_lift", "mm", "how high the foot goes over the ground", 0, 1000, default=20),
    Input("crouch", "%", "of the standing height, for the deep crouch before it gets up", 5, 100, default=70),
]
OUTPUTS = [
    Output("knee_standing", "N·m", "on four legs, all day: compare it with the rated torque"),
    Output("knee_trot", "N·m", "on two legs, as in a slow trot"),
    Output("knee_peak", "N·m", "at the middle of a step, when the force on the foot rises and falls like half a wave"),
    Output("knee_crouch", "N·m", "on four legs with bent knees, to get up"),
    Output("knee_speed", "rad/s", "at the fastest moment, to lift the foot and put it down again"),
    Output("hip_speed", "rad/s", "at the fastest moment, to bring the leg forward"),
    Output("fastest_joint", "rpm", "the faster of the two: compare it with the speed that the motor still has under load"),
    Output("knee_acceleration", "rad/s²", "to get the knee up to that speed in time: a servo that ramps more slowly never gets there"),
]


def lever(thigh, shank, height):
    half = (thigh + shank + height) / 2
    return 2 * math.sqrt(half * (half - thigh) * (half - shank) * (half - height)) / height  # twice the triangle's area over its base


def bend(thigh, shank, height):
    return math.acos((height**2 - thigh**2 - shank**2) / (2 * thigh * shank))  # of the knee, from the straight leg


def calculate(mass, thigh, shank, hip_height, speed, stride_rate, foot_lift, crouch):
    low = hip_height * crouch / 100
    lifted = hip_height - foot_lift
    if hip_height >= thigh + shank:
        raise ValueError("hip height must be less than thigh and shank together")
    if min(low, lifted) <= abs(thigh - shank):
        raise ValueError("this leg cannot fold so far: give a smaller foot lift or a higher crouch")
    quarter = mass * GRAVITY / 4
    standing = quarter * lever(thigh, shank, hip_height) / 1000
    air = 0.5 / stride_rate  # seconds that a foot is off the ground
    swing = 2 * math.atan(speed * air / 2 / (hip_height / 1000))
    fold = bend(thigh, shank, lifted) - bend(thigh, shank, hip_height)
    knee = math.pi * fold / air  # up in one half of that time and down in the other, each as half a wave
    hip = math.pi * swing / (2 * air)
    return {
        "knee_standing": standing,
        "knee_trot": 2 * standing,
        "knee_peak": 2 * standing * math.pi / 2,
        "knee_crouch": quarter * lever(thigh, shank, low) / 1000,
        "knee_speed": knee,
        "hip_speed": hip,
        "fastest_joint": max(knee, hip) * 30 / math.pi,
        "knee_acceleration": 2 * math.pi**2 * fold / air**2,
    }


if __name__ == "__main__":
    run()
