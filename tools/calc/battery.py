"""How long a battery lasts, and the current that it must give at the worst moment.

  python tools/calc/battery.py --average-power 165 --peak-power 1300 --capacity 24 --nominal-voltage 25.6 --empty-voltage 22.4

The peak current is counted at the empty pack, because the same power then takes the most amperes. Compare it with the pack, its BMS, the
main fuse, the plug and the wire. The page wiki/concepts/battery-run-time-and-peak-current.md explains the formula.
"""

from calculator import Input, Output, run

INPUTS = [
    Input("average_power", "W", "of the whole robot over a working hour, best measured", 0.001, 100000),
    Input("peak_power", "W", "when everything pulls at once: for motors, stall current × voltage", 0.001, 200000),
    Input("capacity", "Ah", "that is printed on the pack", 0.01, 5000),
    Input("nominal_voltage", "V", "that is printed on the pack", 1, 60),
    Input("empty_voltage", "V", "at which the robot or the BMS switches off", 0.5, 60),
    Input("usable", "%", "of the capacity that you plan to use; an old or cold pack has less", 5, 100, default=85),
]
OUTPUTS = [
    Output("run_time", "h", "at the average power"),
    Output("energy", "Wh", "in the full pack. More than 100 Wh needs an airline's word, more than 160 Wh does not fly"),
    Output("average_current", "A", "at the nominal voltage"),
    Output("peak_current", "A", "at the empty pack: the pack and its BMS must give this much, with room to spare"),
    Output("peak_rate", "C", "the peak current for each amp-hour, to compare with the pack's own figure"),
    Output("capacity_for_an_hour", "Ah", "that this robot needs; times the hours you want"),
]


def calculate(average_power, peak_power, capacity, nominal_voltage, empty_voltage, usable):
    if empty_voltage > nominal_voltage:
        raise ValueError("empty voltage must be below the nominal voltage")
    if peak_power < average_power:
        raise ValueError("peak power must be at least the average power")
    energy = capacity * nominal_voltage
    peak = peak_power / empty_voltage
    return {
        "run_time": energy * usable / 100 / average_power,
        "energy": energy,
        "average_current": average_power / nominal_voltage,
        "peak_current": peak,
        "peak_rate": peak / capacity,
        "capacity_for_an_hour": average_power / nominal_voltage / (usable / 100),
    }


if __name__ == "__main__":
    run()
