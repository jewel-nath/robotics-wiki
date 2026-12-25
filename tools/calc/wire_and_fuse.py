"""The fuse and the thinnest copper wire for a branch of a battery robot, up to 60 V direct current.

  python tools/calc/wire_and_fuse.py --current 12 --length 1 --voltage 24

The fuse protects the wire, not the motor and not a person. The currents are those of IEC 60204-1, table 6, for copper with PVC insulation at
40 °C; thin wire gets less. Not covered: the starting current of motors and capacitors, the short-circuit current that the fuse can break, plugs, and anything on mains
voltage. The page wiki/concepts/wire-voltage-drop-and-fuse.md explains the sum.
"""

import math

from calculator import Input, Output, run

AREAS = [0.2, 0.5, 0.75, 1, 1.5, 2.5, 4, 6, 10, 16, 25, 35]  # mm²
CLOSED = [1.7, 5.3, 7.6, 10.3, 13.5, 18.3, 24, 31, 44, 59, 77, 96]  # A, method B1, the lower one where two editions differ. The first two are half of what thin wire bears in free air: the standard names it only for signals
FREE = [3.5, 7.1, 9.1, 12.4, 16.1, 22, 30, 37, 52, 70, 88, 110]  # A, method E
GAUGES = [24, 22, 20, 18, 16, 14, 12, 10, 8, 6, 4, 2]
GAUGE_NAMES = ["24 AWG", "22 AWG", "20 AWG", "18 AWG", "16 AWG", "14 AWG", "12 AWG", "10 AWG", "8 AWG", "6 AWG", "4 AWG", "2 AWG"]
METRIC = [0.25, 0.34, 0.5, 0.75, 1, 1.5, 2.5, 4, 6, 10, 16, 25, 35]
FUSES = [1, 2, 3, 5, 7.5, 10, 15, 20, 25, 30, 40, 50, 60, 80, 100]
COPPER = 0.017241 * (1 + 0.00393 * 50)  # Ω·mm²/m, warm: at 70 °C

INPUTS = [
    Input("current", "A", "the most that flows for longer than a few seconds", 0.01, 100),
    Input("length", "m", "of the cable, one way; the sum counts the way back too", 0.01, 100),
    Input("voltage", "V", "of the supply, direct current; for a battery its empty voltage", 1, 60),
    Input("voltage_drop", "%", "of the voltage that may get lost in the wire", 0.1, 20, default=3),
    Input("place", "", "closed: in a tube, a cable chain or the robot's body. free: alone in open air", default="closed", choices=("closed", "free")),
    Input("circuits", "", "how many loaded pairs lie in the same bundle, this one included", 1, 20, default=1, whole=True),
    Input("air", "°C", "around the wire, inside the robot", -20, 60, default=40),
]
OUTPUTS = [
    Output("fuse", "A", "the next size above 1.25 times the current; put it at the battery's end of the wire", 1),
    Output("wire", "", "the thinnest that carries the fuse's current and keeps the voltage"),
    Output("metric_wire", "mm²", "the metric size to buy instead", 2),
    Output("wire_carries", "A", "all day, in this place, bundle and heat"),
    Output("lost_voltage", "V", "at your current, there and back, with warm copper"),
    Output("lost_share", "%", "of the voltage"),
    Output("wire_heat", "W", "that the pair gives off over its whole length"),
]


def area_of(gauge):
    return math.pi / 4 * (0.127 * 92 ** ((36 - gauge) / 39)) ** 2


def carried(area, table):
    """Between two sizes of the table, on a straight line of the logarithms."""
    at = 0
    while AREAS[at + 1] < area:
        at += 1
    part = math.log(area / AREAS[at]) / math.log(AREAS[at + 1] / AREAS[at])
    return table[at] * (table[at + 1] / table[at]) ** part


def calculate(current, length, voltage, voltage_drop, place, circuits, air):
    fuse = 0
    for size in FUSES:
        if fuse == 0 and size >= 1.25 * current:
            fuse = size
    if fuse == 0:
        raise ValueError("this current needs a fuse above 100 A, which is beyond this table: ask an electrician")
    weaker = math.sqrt(min(1, (70 - air) / 30)) / math.sqrt(circuits)  # no bonus for cool air; a bundle cools like one wire
    table = CLOSED if place == "closed" else FREE
    for at in range(len(GAUGES)):
        area = area_of(GAUGES[at])
        carries = carried(area, table) * weaker
        lost = 2 * length * COPPER / area * current
        if carries >= fuse and lost <= voltage * voltage_drop / 100:
            metric = 0
            for size in METRIC:
                if metric == 0 and size >= area * 0.99:
                    metric = size
            return {
                "fuse": fuse,
                "wire": GAUGE_NAMES[at],
                "metric_wire": metric,
                "wire_carries": carries,
                "lost_voltage": lost,
                "lost_share": lost / voltage * 100,
                "wire_heat": lost * current,
            }
    raise ValueError("this needs a wire thicker than 2 AWG, which is beyond this table: shorten it, split the load, raise the voltage or ask an electrician")


if __name__ == "__main__":
    run()
