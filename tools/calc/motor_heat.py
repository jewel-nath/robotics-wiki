"""How long a motor may give more than its rated torque before its winding is as hot as it may get.

  python tools/calc/motor_heat.py --torque 2 --rated-torque 1 --time-constant 16

An estimate on the careful side. It says nothing about gears, magnets, the driver or a hot room, and it replaces no temperature
sensor. The page wiki/concepts/motor-heat.md explains the formula.
"""

import math

from calculator import Input, Output, run

INPUTS = [
    Input("torque", "N·m", "that the motor shall give for a while", 0.0001, 10000),
    Input("rated_torque", "N·m", "what it gives all day, at the same place: both before or both behind the gears", 0.0001, 10000),
    Input("time_constant", "s", "of the winding, not of the housing, from the data sheet; a few seconds to a minute. The page says how to find it", 0.1, 3600),
    Input("earlier_torque", "%", "of the rated torque, which it gave for a long time before; 0 is a cold motor", 0, 100, default=50),
    Input("motion", "", "a motor without brushes that stands still heats one of its three windings twice as much", default="standing", choices=("standing", "turning")),
]
OUTPUTS = [
    Output("heat", "%", "of the heat that the motor can bear all day"),
    Output("longest_time", "s", "until the winding reaches its limit"),
    Output("share_of_time", "%", "of each cycle that may be spent at this torque, with rest between, when a cycle is much shorter than the time constant"),
]


def calculate(torque, rated_torque, time_constant, earlier_torque, motion):
    heat = (torque / rated_torque) ** 2
    if motion == "standing":
        heat = heat * 2
    before = (earlier_torque / 100) ** 2
    longest = "no limit from heat"
    if heat > 1:
        longest = time_constant * math.log((heat - before) / (heat - 1))
    return {"heat": heat * 100, "longest_time": longest, "share_of_time": min(100, 100 / heat)}


if __name__ == "__main__":
    run()
