---
type: concept
name: Motor heat
summary: Why a motor gives three times its rated torque for a second and burns after a minute, how long an overload may last, and how much of the time a joint may work that hard; with a calculator that errs on the careful side.
tags: [safety, torque-control]
keywords: [motor-gets-hot, motor, heat, hot, overheating, overload, thermal, time-constant, i2t, rated-torque, peak-torque, stall, duty-cycle, winding, temperature, burn, calculator]
area: control
calculator: tools/calc/motor_heat.py
prerequisites: [size-an-arm-joint]
related: [choose-a-joint-motor, size-a-drive-motor, current-sensor]
evidence: researched
last_verified: 2026-12-25
---

# Motor heat

A motor does not know its rated torque. It gives what you ask, gets hot, and one day its winding is a short circuit. The rated torque is the one at which the heat still
gets out.

## The idea

Torque follows the current, and heat follows the current **squared**. Twice the torque is four times the heat. The copper winding is small and warms within seconds; the housing
takes many minutes. So a short overload is allowed, and it must be followed by rest.

**Standing still is harder than turning.** In a turning motor without brushes the three windings share the heat. In one that holds a joint, a single winding may carry the
whole current and gets up to twice the average heat (computed for sine-shaped currents). The calculator counts with that unless you say `turning`.

## The math

| Symbol | Is | Unit |
|---|---|---|
| k | torque asked for, divided by the rated torque | |
| h | heat, as a share of what the motor bears all day: k², or 2 · k² when it stands still | |
| s | the same for what it did before: (earlier torque / rated torque)² | |
| τ | thermal time constant of the winding | s |

```text
longest time (s)      = τ · ln((h − s) / (h − 1))     when h is above 1
share of time (1)     = 1 / h       for many short pushes with rest between
```

The heat I² · R that must stay below what the motor gives off is the base of every such protection [1]. The logarithm is the usual curve of a body that warms up,
solved for the time.

## Worked example

A maxon RE 26 bears 27.7 mN·m all day; its winding has a time constant of 15.9 s [2]. It shall give 60 mN·m for a lift, after working at half its rated torque:

```bash
python tools/calc/motor_heat.py --torque 0.06 --rated-torque 0.0277 --time-constant 15.9 --motion turning
```

```text
torque          0.06 N·m
rated torque    0.0277 N·m
time constant   15.9 s
earlier torque  50 %  (assumed)
motion          turning

heat            469 %
longest time    2.94 s
share of time   21.3 %
```

**Three seconds, then rest.** If the motor holds without turning, take away `--motion turning`: 1.4 seconds are left.

**Without a time constant** the last line still helps. The shoulder of an [SO-101 with 100 g](size-an-arm-joint.md#worked-example) needs 1.27 N·m of a servo rated at 0.98: the
heat is (1.27 / 0.98)² = 1.7, so it may stay stretched out for less than 60 % of the time.

## In practice

- **Find the time constant.** maxon prints it: 15.9 s for the RE 26 [2], 45.5 s for the F 2140 [3]. Most makers of servos do not. If the sheet allows three times the rated torque
  for 2 s from cold, then τ = 2 / ln(9 / 8) = 17 s (computed).
- **Or measure it carefully:** read the motor's own temperature sensor while it holds a known weight. Without a sensor stop when the case is too hot to touch; the winding
  inside is hotter still.
- **Let the driver watch.** Set its current limit to the rated current, and its I²t or temperature limit if it has one.
- **The result is on the short side.** It lets the whole warming run at the pace of the quick copper. We compared it with a model of winding and housing with the data of the RE 26: in each
  of 15 cases that one bore the load at least as long.

**What the sum leaves out:** a room hotter than the data sheet's 25 °C, a motor inside a closed or printed body, gears and magnets that fail before the winding, brushes, and the driver.
Each makes the time shorter. The rated torque in a sheet is often measured on a metal plate that carries the heat away. This is an estimate, and no protection.

## Common mistakes

- **"Peak" without its time.** A peak torque is worth nothing before you know for how many seconds.
- **Five short pushes without rest** are one long push.
- **A printed motor mount.** Plastic keeps the heat in, and PLA gets soft before the motor complains.
- **The time constant of the housing** taken for that of the winding. It is up to fifty times as long, and the motor is dead by then.

<!-- papers:start -->
## Papers

- **[Battery-limited walking](../papers/walking.md#battery-limited-walking),** 2026: Punish the temperature that each motor is heading for, worked out from torque and speed, and the walk lowers and spreads its heat by itself.
<!-- papers:end -->

## Sources

1. [Copley Controls: protecting motors with I²T methods](https://www.servo.jp/member/admin/document_upload/IsqT-Algorithm.pdf), accessed 2026-12-25
2. [maxon: data sheet of the RE 26, the 24 V version, at Stanford](http://bdml.stanford.edu/twiki/pub/HSR/ArmRebuild/MaxonRE26Datasheet.pdf), accessed 2026-12-25
3. [maxon: data sheet of the F 2140, at Farnell](https://www.farnell.com/datasheets/317000.pdf), accessed 2026-12-25
