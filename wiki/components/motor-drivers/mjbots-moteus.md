---
type: part
name: mjbots moteus (r5, r4.11, c1, n1, x1)
summary: Thumb-sized open controllers that turn one brushless motor into a joint for a leg or an arm, with position, speed and torque in one command over CAN-FD, a magnet encoder on the board and Python, C++ and Arduino libraries.
tags: [can-bus, torque-control]
keywords: [moteus, moteus-r4, moteus-c1, moteus-n1, moteus-x1, moteus-r5, mjbots, foc, bldc, motor-controller, can-fd, qdd, quasi-direct-drive, legged, tview, pi3hat, fdcanusb]
kind: bldc-driver
alternatives: [odrive, vesc, damiao-dm-j]
evidence: researched
last_verified: 2026-12-25
---

# mjbots moteus (r5, r4.11, c1, n1, x1)

A board that you screw behind a flat brushless motor, with a magnet on the shaft. Together they are a joint that yields, pushes back and holds. Program and
boards are open, under Apache-2.0 [1]; the program 1.2.1 is of 2026-12-04 [2].

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Supply (V) | Channels | Rated current (A) | Peak current (A) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| moteus-r5 | 10-34 | 1 | 15 | 100 | 10 | 40 × 40 × 9 | CAN | [$89](https://mjbots.com/products/moteus-r5), 2026-12-25 | [2026-12-25](https://github.com/mjbots/moteus#specifications) | 34 V is the very most. 15 A uncooled, 42 A cooled; at most 600 W, and less above 26 V. Developer kit $189 |
| moteus r4.11 | 10-44 | 1 | 12 | 100 | 14.2 | 46 × 53 | CAN | [$94](https://mjbots.com/products/moteus-r4-11), 2026-12-25 | [2026-12-25](https://github.com/mjbots/moteus#specifications) | 44 V is the very most. 12 A uncooled, 32 A cooled; at most 900 W, and less above 30 V. Developer kit $219 |
| moteus-c1 | 10-51 | 1 | 5 | 20 | 8.9 | 38 × 38 × 9 | CAN | [$69](https://mjbots.com/products/moteus-c1), 2026-12-25 | [2026-12-25](https://github.com/mjbots/moteus#specifications) | 51 V is the very most. 5 A uncooled, 14 A cooled; at most 250 W, and less above 28 V. Developer kit $149 |
| moteus-n1 | 10-54 | 1 | 9 | 100 | 14.6 | 46 × 46 × 8 | CAN | [$149](https://mjbots.com/products/moteus-n1), 2026-12-25 | [2026-12-25](https://github.com/mjbots/moteus#specifications) | Sold out on 2026-12-25. 54 V is the very most. 9 A uncooled, 26 A cooled; at most 1333 W, and less above 36 V. Developer kit $284 |
| moteus-x1 | 10-54 | 1 | 25 | 120 | 23.8 | 56 × 56 × 10 | CAN | [$175](https://mjbots.com/products/moteus-x1), 2026-12-25 | [2026-12-25](https://github.com/mjbots/moteus#specifications) | 54 V is the very most. 25 A uncooled, 62 A cooled; at most 1000 W, and less above 36 V. Developer kit $306 |

**To draw a case or a mount**

A place such as (4.8, 2) is the middle of a hole, in millimetres from the left and from the lower edge of the board, seen from the side with the higher parts. Nobody held these numbers against a real part: measure yours before you print.

| Model | CAD file | Board (mm) | Holes (mm) | Parts (mm) | What stands out (mm), and notes |
|---|---|---|---|---|---|
| moteus-c1 | [STEP](https://github.com/mjbots/moteus/blob/main/hw/c1/r1.2/20240305-moteus-c1-r1_2.step), licence Apache-2.0 | 38 × 38 × 1.6 | 4 × Ø2.5, 32 × 32 apart, the first at (3, 3) | 5.6 above, 2.3 below | — |
| moteus-n1 | [STEP](https://github.com/mjbots/moteus/blob/main/hw/n1/r1.3/20230523-moteus-n1-r1_3-mechanical.step), licence Apache-2.0 | 46 × 46 × 1.6 | 4 × Ø2.6, 40 × 40 apart, the first at (3, 3) | 5.6 above, 5.6 below | — |
<!-- models:end -->

## Which one

- **r5, the newest:** for a robot on 24 V. It carries more without cooling than the r4.11 and is lighter and cheaper. It has the size of a NEMA 17 motor [9] and needs the program from 1.2.0 on [2].
  The maker allows eight lithium cells, but full they have 33.6 V, and 34 V is the board's end [3]: nothing is left for braking. Take six.
- **r4.11:** for seven or eight lithium cells. The maker allows ten [3], but advises eight at most where the robot brakes hard [4].
- **c1:** the cheapest, for small motors, where 5 A without cooling are enough.
- **n1 and x1:** for up to twelve cells, and for an encoder that sits elsewhere, over RS422 [8]. The x1 carries the most current.

Read the current **without cooling** first: a joint that stands and holds lives on that number, not on the peak of 100 A.

**For the first one take a developer kit:** the board comes with a motor on a stand, a 24 V supply, the USB adapter and the cables [10], and is usually calibrated [5]. Its price is in the notes of the table;
it holds for the first kit of an order only.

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
  full, stay at 8 cells or fewer, and set `servo.max_regen_power_W`, which is off at first [7], and a low acceleration limit [4].
- **When the commands stop, the joint gives way** after 0.1 seconds, in "mode 11" [6][7]. It only slows its own movement, so an arm under load sinks, and it hears nothing until it gets a stop command.
  You want that when a program dies. So send each command again, fifty times a second, and do not switch the watch off.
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
7. [moteus: the program's first settings](https://github.com/mjbots/moteus/blob/5d9c669/fw/bldc_servo_structs.h), accessed 2026-12-25; read, not compiled
8. [moteus: encoders](https://mjbots.github.io/moteus/reference/encoders/), accessed 2026-12-25
9. [moteus: the r5's first commit](https://github.com/mjbots/moteus/commits/main/hw/r5), 2026-10-29, accessed 2026-12-25
10. [mjbots: moteus-c1 developer kit](https://mjbots.com/products/moteus-c1-developer-kit), accessed 2026-12-25
