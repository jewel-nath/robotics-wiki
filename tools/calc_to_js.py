"""Translate a calculator of tools/calc/ into JavaScript, so that the website computes with the same formula and nobody writes it twice.

It knows the plain part of Python that a formula needs: numbers, text, lists and dictionaries; + - * / // % **; comparisons, and, or, not;
`a if b else c`; variables, if, while, `for x in range(...)` or over a list; functions of the same file; raise ValueError("..."); abs, min, max,
sum, len, and the functions of `math` in MATH. Anything else stops the build with its line. calculators_test.py compares the answers of both.
"""

from __future__ import annotations

import ast
import json
from pathlib import Path

MATH = {"pi", "e", "sin", "cos", "tan", "asin", "acos", "atan", "atan2", "sqrt", "exp", "log", "log10", "hypot", "floor", "ceil", "radians", "degrees"}
OPERATORS = {ast.Add: "+", ast.Sub: "-", ast.Mult: "*", ast.Div: "/", ast.Pow: "**"}
COMPARISONS = {ast.Lt: "<", ast.LtE: "<=", ast.Gt: ">", ast.GtE: ">=", ast.Eq: "===", ast.NotEq: "!=="}
HELPERS = """const math = { ...Object.fromEntries(Object.getOwnPropertyNames(Math).map((name) => [name, Math[name]])), pi: Math.PI, e: Math.E, radians: (x) => (x * Math.PI) / 180, degrees: (x) => (x * 180) / Math.PI };
const wrong = (text) => { throw new Error(text); };
const divide = (a, b) => (b === 0 ? wrong("division by zero") : a / b);
const mod = (a, b) => a - b * Math.floor(divide(a, b));
const range = (a, b, step = 1) => { const [from, to] = b === undefined ? [0, a] : [a, b]; const all = []; for (let i = from; step > 0 ? i < to : i > to; i += step) all.push(i); return all; };
const list = (x) => (x.length === 1 && Array.isArray(x[0]) ? x[0] : x);
const abs = Math.abs, len = (x) => x.length, sum = (x) => x.reduce((a, b) => a + b, 0), min = (...x) => Math.min(...list(x)), max = (...x) => Math.max(...list(x));
"""
KNOWN = {"abs", "len", "sum", "min", "max", "range"}


class Script:
    """One file, whose functions and constants in capitals become JavaScript of the same names."""

    def __init__(self, path: Path) -> None:
        self.path = path
        tree = ast.parse(path.read_text(encoding="utf-8"))
        self.functions = [node for node in tree.body if isinstance(node, ast.FunctionDef)]
        self.constants = [node for node in tree.body if isinstance(node, ast.Assign) and node.targets[0].id not in ("INPUTS", "OUTPUTS", "CURVE")]
        self.names = {node.name for node in self.functions}

    def javascript(self) -> str:
        constants = [f"const {node.targets[0].id} = {self.value(node.value)};" for node in self.constants]
        offered = ", ".join(name for name in ("calculate", "curve") if name in self.names)
        return "\n".join([HELPERS, *constants, *map(self.function, self.functions), f"export {{ {offered} }};", ""])

    def unknown(self, node: ast.AST) -> SystemExit:
        return SystemExit(f"{self.path.name}, line {node.lineno}: tools/calc_to_js.py cannot translate {ast.unparse(node)[:60]!r}")

    def function(self, node: ast.FunctionDef) -> str:
        names = [one.arg for one in node.args.args]
        used = {one.id for one in ast.walk(node) if isinstance(one, ast.Name) and isinstance(one.ctx, ast.Store)} - set(names)
        variables = f"  let {', '.join(sorted(used))};\n" if used else ""
        return f"function {node.name}({', '.join(names)}) {{\n{variables}{self.block(node.body)}\n}}"

    def block(self, lines: list[ast.stmt]) -> str:
        return "\n".join(filter(None, map(self.line, lines)))

    def line(self, node: ast.stmt) -> str:
        match node:
            case ast.Expr(value=ast.Constant()):  # a docstring
                return ""
            case ast.Expr(value=ast.Call(func=ast.Attribute(value=ast.Name(id=name), attr="append"), args=[one])):
                return f"{name}.push({self.value(one)});"
            case ast.Expr(value=ast.Call(func=ast.Name(id=name))) if name in self.names:  # a function that changes a list
                return f"{self.value(node.value)};"
            case ast.Assign(targets=[target]):
                return f"{self.value(target)} = {self.value(node.value)};"
            case ast.AugAssign() if type(node.op) in OPERATORS:
                return f"{self.value(node.target)} = {self.value(ast.copy_location(ast.BinOp(node.target, node.op, node.value), node))};"
            case ast.Return():
                return f"return {self.value(node.value)};"
            case ast.If():
                other = f" else {{\n{self.block(node.orelse)}\n}}" if node.orelse else ""
                return f"if ({self.value(node.test)}) {{\n{self.block(node.body)}\n}}{other}"
            case ast.While(orelse=[]):
                return f"while ({self.value(node.test)}) {{\n{self.block(node.body)}\n}}"
            case ast.For(orelse=[]):
                return f"for ({self.value(node.target)} of {self.value(node.iter)}) {{\n{self.block(node.body)}\n}}"
            case ast.Break():
                return "break;"
            case ast.Raise(exc=ast.Call(func=ast.Name(id="ValueError"), args=[ast.Constant()])):
                return f"wrong({self.value(node.exc.args[0])});"
        raise self.unknown(node)

    def value(self, node: ast.expr) -> str:
        match node:
            case ast.Constant(value=bool()):
                return str(node.value).lower()
            case ast.Constant(value=str()):
                return json.dumps(node.value, ensure_ascii=False)
            case ast.Constant(value=int() | float()):
                return repr(node.value)
            case ast.Name():
                return node.id
            case ast.Attribute(value=ast.Name(id="math"), attr=name) if name in MATH:
                return f"math.{name}"
            case ast.BinOp(op=ast.Div()):
                return f"divide({self.value(node.left)}, {self.value(node.right)})"
            case ast.BinOp(op=ast.Mod()):
                return f"mod({self.value(node.left)}, {self.value(node.right)})"
            case ast.BinOp(op=ast.FloorDiv()):
                return f"Math.floor(divide({self.value(node.left)}, {self.value(node.right)}))"
            case ast.BinOp() if type(node.op) in OPERATORS:
                return f"(({self.value(node.left)}) {OPERATORS[type(node.op)]} ({self.value(node.right)}))"
            case ast.UnaryOp(op=ast.USub()):
                return f"(-{self.value(node.operand)})"
            case ast.UnaryOp(op=ast.Not()):
                return f"(!{self.value(node.operand)})"
            case ast.BoolOp():
                return "(" + (" && " if isinstance(node.op, ast.And) else " || ").join(map(self.value, node.values)) + ")"
            case ast.Compare() if all(type(op) in COMPARISONS for op in node.ops):
                ends = [node.left, *node.comparators]
                return "(" + " && ".join(f"{self.value(a)} {COMPARISONS[type(op)]} {self.value(b)}" for a, op, b in zip(ends, node.ops, ends[1:])) + ")"
            case ast.IfExp():
                return f"({self.value(node.test)} ? {self.value(node.body)} : {self.value(node.orelse)})"
            case ast.Call(func=ast.Name(id=name), keywords=[]) if name in KNOWN | self.names:
                return f"{name}({', '.join(map(self.value, node.args))})"
            case ast.Call(func=ast.Attribute(attr=name), keywords=[]) if name != "log" or len(node.args) == 1:  # JavaScript's log knows no base
                return f"{self.value(node.func)}({', '.join(map(self.value, node.args))})"
            case ast.List() | ast.Tuple():
                return f"[{', '.join(map(self.value, node.elts))}]"
            case ast.Dict() if None not in node.keys:
                return "{" + ", ".join(f"{self.value(key)}: {self.value(value)}" for key, value in zip(node.keys, node.values)) + "}"
            case ast.Subscript(slice=ast.UnaryOp(op=ast.USub(), operand=ast.Constant(value=int()))):  # the last ones: x[-1]
                return f"{self.value(node.value)}.at({self.value(node.slice)})"
            case ast.Subscript() if not isinstance(node.slice, ast.Slice):
                return f"{self.value(node.value)}[{self.value(node.slice)}]"
        raise self.unknown(node)


def to_javascript(path: Path) -> str:
    return Script(path).javascript()
