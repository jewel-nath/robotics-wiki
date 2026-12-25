---
type: part
name: mjbots moteus (r4.11, c1, n1)
summary: Thumb-sized open controllers that turn one brushless motor into a joint for a leg or an arm, with position, speed and torque in one command over CAN-FD, a magnet encoder on the board and Python, C++ and Arduino libraries.
tags: [can-bus, torque-control]
keywords: [moteus, moteus-r4, moteus-c1, moteus-n1, moteus-x1, moteus-r5, mjbots, foc, bldc, motor-controller, can-fd, qdd, quasi-direct-drive, legged, tview, pi3hat, fdcanusb]
kind: bldc-driver
alternatives: [odrive, vesc, damiao-dm-j]
evidence: researched
last_verified: 2026-12-25
---

# mjbots moteus (r4.11, c1, n1)

A board that you screw behind a flat brushless motor, with a magnet on the shaft. Together they are a joint that yields, pushes back and holds. Program and
boards are open, under Apache-2.0 [1]; the program 1.2.1 is of 2026-12-04 [2].

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Supply (V) | Channels | Rated current (A) | Peak current (A) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| moteus r4.11 | 10-44 | 1 | 12 | 100 | 14.2 | 46 × 53 | CAN | [$94](https://mjbots.com/collections/moteus-r4), 2026-12-25 | [2026-12-25](https://mjbots.github.io/moteus/reference/hardware/) | 44 V is the very most. 12 A uncooled, 32 A cooled; at most 900 W, and less above 30 V |
| moteus-c1 | 10-51 | 1 | 5 | 20 | 8.9 | 38 × 38 × 9 | CAN | [$69](https://mjbots.com/collections/moteus-c1), 2026-12-25 | [2026-12-25](https://mjbots.github.io/moteus/reference/hardware/) | 51 V is the very most. 5 A uncooled, 14 A cooled; at most 250 W, and less above 28 V |
| moteus-n1 | 10-54 | 1 | 9 | 100 | 14.6 | 46 × 46 × 8 | CAN | [$149](https://mjbots.com/collections/moteus-n1), 2026-12-25 | [2026-12-25](https://mjbots.github.io/moteus/reference/hardware/) | Sold out on 2026-12-25. 54 V is the very most. 9 A uncooled, 26 A cooled; at most 1333 W, and less above 36 V |
<!-- models:end -->

## Which one

- **r4.11:** the usual one, on up to 8 lithium cells. Its 44 V are an absolute limit, and braking raises the voltage [3][4].
- **c1:** for small motors, where 5 A without cooling are enough.
- **n1:** for higher voltage, and for encoders that sit elsewhere.
- **x1 and r5** are not in the table, because the shop refused to be read by a script on 2026-12-25: the x1 bears the most, 25 A without cooling and 62 A with it, the r5 is the lightest strong one, for at most 34 V [1].

Read the current **without cooling** first: a joint that stands and holds lives on that number, not on the 100 A of the title.

## Using it

- **From a computer** you need a CAN-FD adapter, not a plain CAN one: mjbots sells one for USB and the pi3hat for a Raspberry Pi. The bus runs at 5 Mbit/s [4]. [CAN adapters](../communication/can.md).
- **Calibrate once** with the motor free to turn; it spins fast in both directions: `python -m moteus.moteus_tool --target 1 --calibrate` [5]. Do it before the gears are on.
- **In code** `pip install moteus`. Version 1.1.3 was installed here, and it wrote the CAN frame for "half a turn, at most 0.3 N·m, stop after 0.2 s". No motor was there to hear it.
- **Positions are in turns, not in radians,** and speeds in turns per second.

[Upkie](../../robots/upkie.md) balances and walks on six of them.

## Traps

- **The supply has no protection against swapped wires** [4]. Measure before you plug in.
- **Never plug in an XT30 under power.** The spark can destroy the board. Connect first, then switch the supply on; with several boards use a pre-charge switch [4].
- **Braking can kill every board on the bus.** The energy goes back into the supply. An ordinary lab supply cannot take it, the voltage climbs, and the transistors can burst. Use a battery that is not
  full, stay at 8 cells or fewer, and set `servo.max_regen_power_W` and an acceleration limit [4].
- **It stops when the commands stop,** in "mode 11", and then hears nothing but a stop command first [6]. That is what you want on a robot: send each command again, fifty times a second, and do not switch the watch off.
- **Commands typed into its program tview have no such watch** [6].

## Alternatives

- [ODrive](odrive.md): for heavy wheels, with a brake resistor. It takes plain CAN too.
- [VESC](vesc.md): more power for the money, made for driving, not for holding.
- [Damiao DM-J](../motors/damiao-dm-j.md): motor, gears and controller in one, with nothing to calibrate.

## Sources

1. [moteus repository: README with the table of figures, licence](https://github.com/mjbots/moteus), accessed 2026-12-25
2. [moteus: releases](https://github.com/mjbots/moteus/releases), accessed 2026-12-25
3. [moteus: hardware](https://mjbots.github.io/moteus/reference/hardware/), accessed 2026-12-25
4. [moteus: electrical setup](https://mjbots.github.io/moteus/guides/electrical-setup/), accessed 2026-12-25
5. [moteus: calibration](https://mjbots.github.io/moteus/guides/calibration/), accessed 2026-12-25
6. [moteus: mode 11, timeout](https://mjbots.github.io/moteus/troubleshooting/timeout-mode-11/), accessed 2026-12-25
