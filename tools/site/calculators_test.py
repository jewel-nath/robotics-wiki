#!/usr/bin/env python3
# /// script
# requires-python = ">=3.12"
# dependencies = ["pyyaml>=6"]
# ///
"""Compare each calculator of tools/calc/ with its translation for the website: the same numbers in, the same answers out.

  uv run tools/site/calculators_test.py

Each gets 300 sets of numbers, always the same ones: half of them anywhere between the limits of its inputs, half near the call in its docstring. It needs Node.js 18 or newer (https://nodejs.org), as
search_test.py does, but no built site. tools/lint.py runs the example on the page of each calculator, without Node.
"""

from __future__ import annotations

import json
import math
import random
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from calc_to_js import to_javascript  # noqa: E402
from common import ROOT, calculators, load_calculator, utf8_output  # noqa: E402

SETS = 300
ASK = """
import { readFileSync } from "node:fs";
const { calculate, curve } = await import("./script.mjs");
const { shown } = await import("./calculator.mjs");
const { sets, places } = JSON.parse(readFileSync("sets.json", "utf8"));
const answers = sets.map((values) => {
  try {
    const found = calculate(...values);
    if (Object.values(found).some((value) => typeof value !== "string" && !Number.isFinite(value))) return null;
    const lines = curve?.(...values);
    if (lines) found.curve = lines.flat().reduce((sum, one) => sum + Math.abs(one), lines.length); // one number stands for all its points
    return Object.fromEntries(Object.entries(found).map(([name, value]) => [name, [value, shown(value, places[name])]]));
  } catch {
    return null;
  }
});
console.log(JSON.stringify(answers));
"""


def some_value(one, chance: random.Random):
    """A value between the limits of an input. Small ones are as likely as large ones."""
    if one.choices:
        return chance.choice(one.choices)
    if one.low > 0:
        value = math.exp(chance.uniform(math.log(one.low), math.log(one.high)))
    else:
        value = chance.uniform(one.low, one.high) if chance.random() < 0.5 or one.low < 0 else math.exp(chance.uniform(math.log(1e-3), math.log(one.high)))
    return min(int(one.high), max(math.ceil(one.low), round(value))) if one.whole else min(one.high, max(one.low, value))


def near_the_example(script, call: list[str], chance: random.Random) -> list:
    """The numbers of an example, each up to a quarter larger or smaller, and one word in four another one."""
    import calculator

    values, _ = calculator.results(script, calculator.given_in(script, call)[0])
    near = []
    for one in script.INPUTS:
        value = values[one.name]
        if one.choices:
            near.append(chance.choice(one.choices) if chance.random() < 0.25 else value)
        else:
            value = min(one.high, max(one.low, value * chance.uniform(0.75, 1.25)))
            near.append(math.ceil(value) if one.whole else value)
    return near


def places_of(script) -> dict[str, int]:
    return {one.name: one.places for one in script.OUTPUTS if one.places is not None}


def in_python(script, values: list, shown) -> dict | None:
    try:
        found = script.calculate(*values)
        if any(not isinstance(value, str) and not math.isfinite(value) for value in found.values()):
            return None
    except (ValueError, ZeroDivisionError, OverflowError):
        return None
    if hasattr(script, "curve"):
        points = script.curve(*values)
        found["curve"] = len(points) + sum(abs(one) for point in points for one in point)
    return {name: [value, shown(value, places_of(script).get(name))] for name, value in found.items()}


def in_javascript(path: Path, sets: list[list], places: dict[str, int]) -> list[dict | None]:
    with tempfile.TemporaryDirectory() as folder:
        for name, text in {"script.mjs": to_javascript(path), "calculator.mjs": Path(__file__).with_name("calculator.js").read_text(encoding="utf-8"), "sets.json": json.dumps({"sets": sets, "places": places}), "ask.mjs": ASK}.items():
            Path(folder, name).write_text(text, encoding="utf-8")
        answer = subprocess.run([shutil.which("node"), "ask.mjs"], cwd=folder, capture_output=True, encoding="utf-8")
    if answer.returncode:
        raise SystemExit(f"{path.name}: {answer.stderr}")
    return json.loads(answer.stdout)


def alike(one: dict | None, other: dict | None) -> bool:
    if one is None or other is None:
        return one is other
    return one.keys() == other.keys() and all(
        a == b if isinstance(a, str) else math.isclose(a, b, rel_tol=1e-6, abs_tol=1e-9) and (text == words or near_a_half(a)) for (a, text), (b, words) in zip(one.values(), (other[name] for name in one))
    )


def near_a_half(value: float) -> bool:
    """The sines of Python and JavaScript differ in the last bit. Two such results may be rounded apart when they lie between two shown numbers."""
    size = max(abs(value), 1e-9)
    digits = size * 10 ** (0 if size >= 100 else 2 - math.floor(math.log10(size)))
    return abs(digits % 1 - 0.5) < 1e-3


def main() -> int:
    utf8_output()
    if not shutil.which("node"):
        raise SystemExit("This test needs Node.js (https://nodejs.org), which is not here.")
    wrong = 0
    for path in calculators():
        script, chance = load_calculator(path), random.Random(1)
        import calculator  # beside the script, so load_calculator has made it known

        call = re.search(rf"^  python tools/calc/{path.name} (.+)$", script.__doc__, re.M)[1].split()
        sets = [[some_value(one, chance) for one in script.INPUTS] if at % 2 else near_the_example(script, call, chance) for at in range(SETS)]
        pairs = list(zip(sets, (in_python(script, values, calculator.shown) for values in sets), in_javascript(path, sets, places_of(script))))
        apart = [pair for pair in pairs if not alike(*pair[1:])]
        answered = sum(pair[1] is not None for pair in pairs)
        wrong += len(apart)
        print(f"{'WRONG' if apart else 'ok   '} {path.relative_to(ROOT).as_posix()}: {SETS - len(apart)} of {SETS} sets alike, {answered} of them with a result")
        for values, one, other in apart[:3]:
            print(f"      {values}\n      Python     {one}\n      JavaScript {other}")
        if not answered:
            print("      no set has a result, so nothing was compared: narrow the limits of the inputs")
            wrong += 1
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
