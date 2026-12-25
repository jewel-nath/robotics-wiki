"""What every calculator of this folder shares: its inputs and results with their units, the command line, and how a number is written.

A calculator is one script with a docstring, INPUTS, OUTPUTS and one function `calculate`, which takes the inputs in their order and returns
the results by name. It may also have CURVE and a function `curve`, which takes the same inputs and returns the points of a drawing. Copy
drive_motor.py to begin, or pid.py for one with a curve. The website runs the same `calculate`: tools/calc_to_js.py translates it, and names
what it cannot translate.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from dataclasses import dataclass


@dataclass(frozen=True)
class Input:
    """A number that somebody gives, or one word of `choices`. Without a `default` it must be given."""

    name: str
    unit: str
    help: str
    low: float = 0
    high: float = 1e9
    default: float | str | None = None
    whole: bool = False
    choices: tuple[str, ...] = ()

    @property
    def label(self) -> str:
        return self.name.replace("_", " ")

    def read(self, text: str) -> float | str:
        """The value of a text, or a ValueError that says what is wrong with it."""
        if self.choices:
            if text not in self.choices:
                raise ValueError(f"{self.label} must be one of: {', '.join(self.choices)}")
            return text
        value = number(text, self.label)
        if not self.low <= value <= self.high:  # also false for nan
            raise ValueError(f"{self.label} must be from {self.low:g} to {self.high:g}{f' {self.unit}' if self.unit else ''}")
        if self.whole and value != int(value):
            raise ValueError(f"{self.label} must be a whole number")
        return int(value) if self.whole else value


def number(text: str, label: str) -> float:
    """A number as people write it: 0.5 or 0,5. But 1,200 may be a thousand or a little more than one, so it is refused. calculator.js does the same."""
    text = text.strip()
    if re.fullmatch(r"[+-]?[1-9]\d{0,2}(,\d{3})+(\.\d*)?", text):
        raise ValueError(f"{label}: write {text} without a comma, or with a point if it is a decimal")
    try:
        return float(text.replace(",", ".") if "." not in text else text)
    except ValueError:
        raise ValueError(f"{label} must be a number") from None


@dataclass(frozen=True)
class Output:
    """A result: a number, or a word when there is no number to give. Its unit is left out behind a word. `places` is for a number that three digits
    would spoil, such as the size of a fuse or a part of a quaternion: it gets at most so many places behind the point."""

    name: str
    unit: str
    help: str
    places: int | None = None

    @property
    def label(self) -> str:
        return self.name.replace("_", " ")


@dataclass(frozen=True)
class Curve:
    """A drawing over the results. `curve` returns its points: [x, first line, second line, ...]."""

    across: str
    across_unit: str
    up: str
    up_unit: str
    lines: tuple[str, ...]


def shown(value: float | str, places: int | None = None) -> str:
    """A result with three digits that count: 0.0381, 3.81, 38.1, 381, 3812. tools/site/calculator.js writes numbers in the same way."""
    if isinstance(value, str):
        return value
    size = abs(value) if abs(value) > 1e-9 else 0  # what is left of a sum that should be 0
    if places is not None:
        text = f"{size:.{places}f}"
        text = text.rstrip("0").rstrip(".") if places else text
        return f"-{text}" if value < 0 and float(text) else text
    places = 0 if size >= 100 else 1 if size >= 10 else 2 if size >= 1 or size == 0 else min(9, 2 - math.floor(math.log10(size)))
    text = f"{math.floor(size * 10**places + 0.5) / 10**places:.{places}f}"
    return f"-{text}" if value < 0 and float(text) else text


def results(script, given: dict[str, str]) -> tuple[dict, dict]:
    """The inputs that count, those with a default too, and the results. A ValueError says what is wrong."""
    values = {}
    for one in script.INPUTS:
        if one.name in given:
            values[one.name] = one.read(str(given[one.name]))
        elif one.default is None:
            raise ValueError(f"--{one.name.replace('_', '-')} is missing: {one.help}")
        else:
            values[one.name] = one.default
    found = script.calculate(*values.values())
    for name, value in found.items():
        if not isinstance(value, str) and not math.isfinite(value):
            raise ValueError(f"{name.replace('_', ' ')} has no value for these numbers")
    return values, {one.name: found[one.name] for one in script.OUTPUTS}


def in_words(script, values: dict, found: dict, given: dict) -> str:
    """The answer as the command line prints it. What was not given but assumed says so."""

    def line(one, value: str, more: str = "", unit: bool = True) -> str:
        return f"{one.label:<{wide}}  {f'{value} {one.unit}'.strip() if unit else value}{more}"

    wide = max(len(one.label) for one in (*script.INPUTS, *script.OUTPUTS))
    lines = [line(one, f"{values[one.name]:g}" if not one.choices else values[one.name], "" if one.name in given else "  (assumed)") for one in script.INPUTS]
    return "\n".join([*lines, "", *(line(one, shown(found[one.name], one.places), unit=not isinstance(found[one.name], str)) for one in script.OUTPUTS)])


def parser_of(script) -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=script.__doc__, formatter_class=argparse.RawDescriptionHelpFormatter, allow_abbrev=False)
    for one in script.INPUTS:
        kind = "|".join(one.choices) or one.unit or "number"
        assumed = f" [assumed: {one.default}]" if one.default is not None else ""
        parser.add_argument(f"--{one.name.replace('_', '-')}", metavar=kind, help=f"{one.help}{assumed}".replace("%", "%%"))
    parser.add_argument("--json", action="store_true", help="print the inputs and the exact results as JSON, with their units")
    if hasattr(script, "CURVE"):
        parser.add_argument("--curve", action="store_true", help=f"print the points of the curve instead, as CSV: {', '.join(curve_heads(script))}")
    parser.epilog = "results:\n" + "\n".join(f"  {one.label} ({one.unit}): {one.help}" if one.unit else f"  {one.label}: {one.help}" for one in script.OUTPUTS)
    return parser


def curve_heads(script) -> list[str]:
    curve = script.CURVE
    return [f"{curve.across} ({curve.across_unit})", *(f"{line} ({curve.up_unit})" for line in curve.lines)]


def given_in(script, arguments: list[str]) -> tuple[dict[str, str], str]:
    """What a command line gives, and how it wants the answer: words, json or curve."""
    asked = vars(parser_of(script).parse_args(arguments))
    form = [name for name in ("json", "curve") if asked.pop(name, False)]
    return {name: text for name, text in asked.items() if text is not None}, form[0] if form else "words"


def answer(script, arguments: list[str]) -> str:
    """What the script prints for these words of a command line."""
    given, form = given_in(script, arguments)
    values, found = results(script, given)
    if form == "curve":
        return "\n".join([",".join(curve_heads(script)), *(",".join(f"{one:.6g}" for one in point) for point in script.curve(*values.values()))])
    if form == "words":
        return in_words(script, values, found, given)

    def with_units(ones, numbers: dict) -> dict:
        return {one.name: {"value": numbers[one.name], "unit": one.unit} for one in ones}

    return json.dumps({"inputs": with_units(script.INPUTS, values), "results": with_units(script.OUTPUTS, found)}, ensure_ascii=False, indent=2)


def run() -> None:
    """The command line of the script that calls this. Exit code 2 when an input makes no sense."""
    script = sys.modules["__main__"]
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    try:
        print(answer(script, sys.argv[1:]))
    except ValueError as wrong:
        print(f"error: {wrong}", file=sys.stderr)
        raise SystemExit(2) from None
