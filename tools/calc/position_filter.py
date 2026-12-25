"""Join wheels, gyro and camera with a Kalman filter, on a drive that is made up here, and see what each sensor adds.

  python tools/calc/position_filter.py --wheel-error 3 --gyro-error 0.3 --camera-error 20

A robot drives figures of eight for two minutes at 0.5 m/s, with its wheels 300 mm apart, and measures ten times a second. Its sensors err at random by
as much as you say. The filter never sees the true place, but this script does, so it can print the errors. Put --curve to print them over time. The
page wiki/concepts/kalman-filter.md explains the filter.
"""

import math

from calculator import Curve, Input, Output, run

STEP = 0.1  # s
COUNT = 1200  # steps, two minutes
SPEED = 0.5  # m/s
TURN = 0.5  # rad/s, to the left in one ring and to the right in the next
TRACK = 0.3  # m

INPUTS = [
    Input("wheel_error", "%", "of the speed, by which each wheel errs at random in each measurement: slip and bumps", 0.01, 50),
    Input("gyro_error", "°/s", "by which the gyro errs at random in each measurement", 0.001, 100),
    Input("camera_error", "mm", "by which a camera that sees a marker, or a lidar with a map, errs in x and in y", 0.1, 5000),
    Input("camera_every", "s", "how often it gives a place", 0.1, 120, default=1),
    Input("believed", "×", "what the filter believes of the camera's error: 1 is the truth, 0.1 trusts it far too much", 0.01, 100, default=1),
    Input("example", "", "another number gives another run of chance", 1, 10000, default=1, whole=True),
]
OUTPUTS = [
    Output("wheels_only", "cm", "typical error of the place, from the wheels alone. It grows with every metre"),
    Output("wheels_and_gyro", "cm", "typical error with the turning from the gyro too. It grows more slowly"),
    Output("camera_alone", "cm", "typical error of one picture, without a filter"),
    Output("filter", "cm", "typical error of all three together"),
    Output("filter_believes", "cm", "what the filter itself says that its error is. Much less than the truth means that it is told too good an error"),
]
CURVE = Curve("time", "s", "error", "cm", ("wheels only", "wheels and gyro", "filter"))


def chance(state):
    """A random number around 0 with a spread of 1. The same `state` gives the same row of them in Python and on the website."""
    state[0] = state[0] * 16807 % 2147483647
    first = state[0] / 2147483647
    state[0] = state[0] * 16807 % 2147483647
    return math.sqrt(-2 * math.log(first)) * math.cos(2 * math.pi * state[0] / 2147483647)


def move(place, speed, turn):
    """One step of dead reckoning: x, y and the direction."""
    ahead = place[2] + turn * STEP / 2
    place[0] = place[0] + speed * STEP * math.cos(ahead)
    place[1] = place[1] + speed * STEP * math.sin(ahead)
    place[2] = place[2] + turn * STEP


def spread(p, direction, speed, speed_error, turn_error):
    """The filter's doubt grows with each step: P = F P Fᵀ + Q, where p holds xx, xy, xa, yy, ya, aa."""
    a = -speed * STEP * math.sin(direction)
    b = speed * STEP * math.cos(direction)
    xa = p[2] + a * p[5]
    ya = p[4] + b * p[5]
    along = (speed_error * STEP) ** 2
    aside = (turn_error * STEP) ** 2
    p[0] = p[0] + a * p[2] + a * xa + along * math.cos(direction) ** 2 + aside * a * a / 4
    p[1] = p[1] + b * p[2] + a * ya + along * math.cos(direction) * math.sin(direction) + aside * a * b / 4
    p[3] = p[3] + b * p[4] + b * ya + along * math.sin(direction) ** 2 + aside * b * b / 4
    p[2] = xa + aside * a / 2
    p[4] = ya + aside * b / 2
    p[5] = p[5] + aside


def correct(place, p, axis, seen, variance):
    """Pull the place towards what the camera saw in x (axis 0) or y (axis 1): K = P Hᵀ / (H P Hᵀ + R)."""
    row = [p[0], p[1], p[2]] if axis == 0 else [p[1], p[3], p[4]]
    whole = row[axis] + variance
    surprise = seen - place[axis]
    for at in range(3):
        place[at] = place[at] + row[at] / whole * surprise
    p[0] = p[0] - row[0] * row[0] / whole
    p[1] = p[1] - row[0] * row[1] / whole
    p[2] = p[2] - row[0] * row[2] / whole
    p[3] = p[3] - row[1] * row[1] / whole
    p[4] = p[4] - row[1] * row[2] / whole
    p[5] = p[5] - row[2] * row[2] / whole


def drive(wheel_error, gyro_error, camera_error, camera_every, believed, example):
    """[time, error of the wheels, of wheels and gyro, of the filter, the filter's own guess of it], in metres."""
    state = [example * 7919]
    eye = [example * 7919 + 1000003]  # a row of its own, so that another camera leaves the wheels as they are
    for warm in range(20):
        chance(state)
        chance(eye)
    truth = [0, 0, 0]
    wheels = [0, 0, 0]
    both = [0, 0, 0]
    joined = [0, 0, 0]
    p = [0, 0, 0, 0, 0, 0]
    wheel = wheel_error / 100 * SPEED
    gyro = math.radians(gyro_error)
    camera = camera_error / 1000
    speed_error = wheel / math.sqrt(2)
    wheel_turn_error = wheel * math.sqrt(2) / TRACK
    share = wheel_turn_error**2 / (wheel_turn_error**2 + gyro**2)  # of the gyro in the turning: the better sensor counts more
    turn_error = wheel_turn_error * gyro / math.sqrt(wheel_turn_error**2 + gyro**2)
    ring = 2 * math.pi / TURN
    next_look = camera_every
    rows = []
    for at in range(COUNT):
        turn = TURN if math.floor(at * STEP / ring) % 2 == 0 else -TURN
        move(truth, SPEED, turn)
        left = SPEED - turn * TRACK / 2 + wheel * chance(state)
        right = SPEED + turn * TRACK / 2 + wheel * chance(state)
        speed = (left + right) / 2
        wheel_turn = (right - left) / TRACK
        felt_turn = turn + gyro * chance(state)
        best_turn = share * felt_turn + (1 - share) * wheel_turn
        move(wheels, speed, wheel_turn)
        move(both, speed, best_turn)
        spread(p, joined[2] + best_turn * STEP / 2, speed, speed_error, turn_error)
        move(joined, speed, best_turn)
        now = (at + 1) * STEP
        if now + 0.000001 >= next_look:
            next_look += camera_every
            variance = (camera * believed) ** 2
            correct(joined, p, 0, truth[0] + camera * chance(eye), variance)
            correct(joined, p, 1, truth[1] + camera * chance(eye), variance)
        rows.append([now, math.hypot(wheels[0] - truth[0], wheels[1] - truth[1]), math.hypot(both[0] - truth[0], both[1] - truth[1]), math.hypot(joined[0] - truth[0], joined[1] - truth[1]), math.sqrt(p[0] + p[3])])
    return rows


def typical(rows, column):
    """The root of the mean square, in cm."""
    total = 0
    for row in rows:
        total += row[column] ** 2
    return math.sqrt(total / len(rows)) * 100


def calculate(wheel_error, gyro_error, camera_error, camera_every, believed, example):
    rows = drive(wheel_error, gyro_error, camera_error, camera_every, believed, example)
    return {
        "wheels_only": typical(rows, 1),
        "wheels_and_gyro": typical(rows, 2),
        "camera_alone": camera_error / 10 * math.sqrt(2),
        "filter": typical(rows, 3),
        "filter_believes": typical(rows, 4),
    }


def curve(wheel_error, gyro_error, camera_error, camera_every, believed, example):
    points = []
    for row in drive(wheel_error, gyro_error, camera_error, camera_every, believed, example):
        points.append([row[0], row[1] * 100, row[2] * 100, row[3] * 100])
    return points


if __name__ == "__main__":
    run()
