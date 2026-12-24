# Concepts

How things work, explained for builders: the idea, the formula, an example with real numbers, and a calculator for your own.

<!-- index:start -->
| Concept | Area | Summary | Calculator |
|---|---|---|---|
| [Size a drive motor](size-a-drive-motor.md) | control | How much torque, speed and power the wheels of a robot need, from its mass, its wheels, the steepest ramp and how fast it starts; with a calculator. | [drive_motor](../../tools/calc/drive_motor.py) |
<!-- index:end -->

## How this list is kept

- Template: [templates/concept.md](../../templates/concept.md). One concept per page, named after it: `pid-control.md`.
- Show the working: formulas with units, a worked example, and a calculator in `tools/calc/` where there is something to compute. The example is a
  test: the lint runs it. [How a calculator is made](../../docs/frontmatter.md#type-concept).
- Link the skills and parts that apply the concept.
