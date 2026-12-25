"""What a wheel does under a PID loop: how near it gets to its speed, how far it shoots past, and what a brake does to it.

  python tools/calc/pid.py --p 0.01 --i 0.05 --d 0 --target 100

A simulated motor that takes a moment to follow, with full power as its limit. Halfway through somebody holds it back. Your motor differs, so
begin with the gains found here and turn them down. The page wiki/concepts/pid-control.md explains the loop.
"""

import math

from calculator import Curve, Input, Output, run

INPUTS = [
    Input("p", "1/rpm", "share of full power for each rpm of error", 0, 10),
    Input("i", "1/(rpm·s)", "share of full power for each rpm of error that lasts a second", 0, 100),
    Input("d", "s/rpm", "share of full power against each rpm that the speed gains in a second", 0, 1),
    Input("target", "rpm", "the speed that you want", 1, 100000),
    Input("top_speed", "rpm", "of the motor at full power, without load", 1, 100000, default=200),
    Input("time_constant", "s", "until the motor alone has 63 % of a new speed", 0.005, 10, default=0.15),
    Input("brake", "rpm", "that a load takes away from the second half on", 0, 100000, default=40),
    Input("loop_rate", "Hz", "how often the loop measures and corrects", 5, 1000, default=100),
    Input("delay", "ms", "from the measurement to the motor", 0, 500, default=10),
    Input("seconds", "s", "that the test lasts", 0.5, 20, default=4),
]
OUTPUTS = [
    Output("speed_before_brake", "rpm", "at the end of the first half"),
    Output("overshoot", "%", "of the target, how far it shot past before the brake"),
    Output("settling_time", "s", "until it stays within 5 % of the target, before the brake"),
    Output("speed_after_brake", "rpm", "at the end"),
    Output("highest_power", "%", "of full power that the loop asked for; 100 is the limit"),
]
CURVE = Curve("time", "s", "speed", "rpm", ("speed", "target"))


def simulate(p, i, d, target, top_speed, time_constant, brake, loop_rate, delay, seconds):
    """[time, speed, power] after each round of the loop. Between two rounds the motor follows exactly."""
    step = 1 / loop_rate
    keeps = math.exp(-step / time_constant)
    late = math.floor(delay / 1000 * loop_rate + 0.5)
    count = math.floor(seconds * loop_rate)
    speed = 0
    total = 0
    last = 0
    rows = []
    for at in range(count):
        error = target - speed
        ask = p * error + i * (total + error * step) - d * (speed - last) / step
        if -1 < ask and ask < 1:  # at full power the integral waits, so that it does not run away
            total += error * step
        last = speed
        power = max(-1, min(1, ask))
        rows.append([(at + 1) * step, 0, power])
        given = 0
        if at >= late:
            given = rows[at - late][2]
        load = brake if at >= count / 2 else 0
        speed = top_speed * given - load + (speed - top_speed * given + load) * keeps
        rows[at][1] = speed
    return rows


def calculate(p, i, d, target, top_speed, time_constant, brake, loop_rate, delay, seconds):
    rows = simulate(p, i, d, target, top_speed, time_constant, brake, loop_rate, delay, seconds)
    half = math.ceil(len(rows) / 2)
    highest = 0
    strongest = 0
    settled = 0
    for at in range(len(rows)):
        strongest = max(strongest, abs(rows[at][2]))
        if at < half:
            highest = max(highest, rows[at][1])
            if abs(rows[at][1] - target) > 0.05 * target:
                settled = rows[at][0]
    settling = settled if abs(rows[half - 1][1] - target) <= 0.05 * target else "never"
    return {
        "speed_before_brake": rows[half - 1][1],
        "overshoot": max(0, highest / target - 1) * 100,
        "settling_time": settling,
        "speed_after_brake": rows[-1][1],
        "highest_power": strongest * 100,
    }


def curve(p, i, d, target, top_speed, time_constant, brake, loop_rate, delay, seconds):
    points = [[0, 0, target]]
    for row in simulate(p, i, d, target, top_speed, time_constant, brake, loop_rate, delay, seconds):
        points.append([row[0], row[1], target])
    return points


if __name__ == "__main__":
    run()
