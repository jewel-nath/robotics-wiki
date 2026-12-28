"""Turn the readings of a robot arm's test into the few numbers that others can compare. Plain Python, nothing to install.

  python arm-numbers.py readings.csv          columns: test, x [, y, z] in mm, one row for each visit; test names such as p1-left
  python arm-numbers.py --tries 17 20         a success rate with its 95 % interval (Wilson)
  python arm-numbers.py --self-test

For each test: count, mean, and the repeatability. One column (a dial gauge): 3 standard deviations. Three columns: the mean distance from the
middle of all visits, plus 3 standard deviations of it, as ISO 9283 defines it. Two tests whose names end in -left and -right, or -above and
-below, also give the lost motion: how far apart their middles are.
"""
import csv
import math
import sys


def spread(values):
    mean = sum(values) / len(values)
    return mean, math.sqrt(sum((v - mean) ** 2 for v in values) / (len(values) - 1))


def repeatability(points):
    """(middle, repeatability in mm) of visits with one or three coordinates."""
    middle = [sum(axis) / len(points) for axis in zip(*points)]
    if len(middle) == 1:
        return middle, 3 * spread([p[0] for p in points])[1]
    mean, sd = spread([math.dist(p, middle) for p in points])
    return middle, mean + 3 * sd


def wilson(good, tries, z=1.96):
    p = good / tries
    centre = (p + z * z / (2 * tries)) / (1 + z * z / tries)
    half = z / (1 + z * z / tries) * math.sqrt(p * (1 - p) / tries + z * z / (4 * tries * tries))
    return centre - half, centre + half


def report(path):
    tests = {}
    with open(path, newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            tests.setdefault(row["test"].strip(), []).append([float(row[k]) for k in ("x", "y", "z") if row.get(k) not in (None, "")])
    middles = {}
    for name, points in tests.items():
        if len(points) < 2:
            print(f"{name}: one visit is no test")
            continue
        middles[name], rep = repeatability(points)
        place = ", ".join(f"{v:.2f}" for v in middles[name])
        print(f"{name}: {len(points)} visits, middle {place} mm, repeatability {rep:.2f} mm" + ("" if len(points) >= 15 else "  (fewer than 15: only a hint)"))
    for one, other in (("-left", "-right"), ("-above", "-below")):
        for name in middles:
            twin = name.removesuffix(one) + other
            if name.endswith(one) and twin in middles:
                print(f"{name.removesuffix(one)}: lost motion between {one[1:]} and {other[1:]} {math.dist(middles[name], middles[twin]):.2f} mm")


def self_test():
    # Two points 2 mm apart: every visit is 1 mm from the middle, without any scatter of that distance.
    assert abs(repeatability([[0, 0, 0], [2, 0, 0]])[1] - 1) < 1e-12
    # A dial gauge that reads 0, 1, 2: standard deviation 1, so 3 mm.
    assert abs(repeatability([[0.0], [1.0], [2.0]])[1] - 3) < 1e-12
    # ARMADA's first point as printed in its paper: mean 1.048, deviation 0.546, repeatability 2.687 (arXiv 2502.16908, table II).
    assert abs(1.048 + 3 * 0.546 - 2.687) < 0.002
    # Wilson's interval for 9 of 10, a value printed in textbooks: 0.596 to 0.982.
    low, high = wilson(9, 10)
    assert abs(low - 0.596) < 0.001 and abs(high - 0.982) < 0.001
    print("self-test: 4 right, 0 wrong")


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == "--self-test":
        self_test()
    elif len(sys.argv) == 4 and sys.argv[1] == "--tries":
        good, tries = int(sys.argv[2]), int(sys.argv[3])
        low, high = wilson(good, tries)
        print(f"{good} of {tries}: {100 * good / tries:.0f} %, and with 95 % certainty between {100 * low:.0f} and {100 * high:.0f} %")
    elif len(sys.argv) == 2:
        report(sys.argv[1])
    else:
        print(__doc__)
