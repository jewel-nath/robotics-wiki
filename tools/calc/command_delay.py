"""How far the hand moves before the robot can react to what the camera saw, from the delay of each part on the way.

  python tools/calc/command_delay.py --picture-rate 30 --picture-delay 30 --thinking 370 --motor-delay 50 --hand-speed 0.2 --command-rate 30

Measure the delays: the ones above are only an example. The page wiki/concepts/delay-from-policy-to-motor.md says how, and explains the sum.
"""

import math

from calculator import Input, Output, run

INPUTS = [
    Input("picture_rate", "Hz", "pictures a second", 0.1, 10000),
    Input("picture_delay", "ms", "from the light to the picture in the program's hands", 0, 10000),
    Input("thinking", "ms", "that the policy or program needs for one answer", 0, 60000),
    Input("motor_delay", "ms", "from the answer until the joint moves: bus, driver and motor", 0, 10000),
    Input("hand_speed", "m/s", "of the hand, or of the robot", 0.0001, 100),
    Input("command_rate", "Hz", "targets a second that go to the motors", 0.1, 100000),
    Input("allowed_error", "mm", "by which the hand may be wrong", 0.01, 10000, default=5),
]
OUTPUTS = [
    Output("delay", "ms", "at worst, from something that happens until the robot answers"),
    Output("moved_blind", "mm", "by the hand in that time"),
    Output("between_commands", "mm", "by the hand from one target to the next"),
    Output("speed_for_error", "m/s", "at which the hand moves no farther than allowed before the robot answers"),
    Output("steps_to_cover", "", "commands that one answer must hold, so that the robot never waits for the next one", 0),
]


def calculate(picture_rate, picture_delay, thinking, motor_delay, hand_speed, command_rate, allowed_error):
    delay = 1000 / picture_rate + picture_delay + thinking + motor_delay  # just missed by one picture, so it waits for the next
    return {
        "delay": delay,
        "moved_blind": hand_speed * delay,
        "between_commands": hand_speed * 1000 / command_rate,
        "speed_for_error": allowed_error / delay,
        "steps_to_cover": math.ceil((thinking + 1000 / picture_rate) / 1000 * command_rate),
    }


if __name__ == "__main__":
    run()
