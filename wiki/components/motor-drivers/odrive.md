---
type: part
name: ODrive motor controllers (S1, Pro, Micro)
summary: A credit-card-sized controller that turns one bare brushless motor into a servo, 12 to 48 V and 40 A with a heat spreader, with CAN, USB and a magnet encoder on the board; the way to use a hoverboard wheel or a motor nobody sells as a joint.
tags: [can-bus, torque-control]
keywords: [odrive, odrive-s1, odrive-pro, odrive-micro, foc, bldc, motor-controller, can, usb, hoverboard, brake-resistor]
kind: bldc-driver
alternatives: [mjbots-moteus, vesc, zltech-zlac8015d, damiao-dm-j]
evidence: researched
last_verified: 2026-12-23
---

# ODrive motor controllers (S1, Pro, Micro)

A driver for one brushless motor, in three sizes; the S1 is the usual one. It measures the motor, runs it smoothly at any speed and takes position, speed or torque commands over
CAN or USB [1]. You need it when you have a bare motor: a hoverboard wheel, a drone motor for a joint, a wheel with its own encoder.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Supply (V) | Channels | Rated current (A) | Peak current (A) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|
| ODrive S1 | 12-48 | 1 | 20 | 40-80 | CAN, USB, UART, step dir, RS485 encoder, SPI encoder, hall | [$149](https://shop.odriverobotics.com/products/odrive-s1), 2026-12-23 | [2026-12-23](https://docs.odriverobotics.com/v/latest/hardware/s1-datasheet.html) | Supply 50.5 V at the very most. 20 A in free air, 40 A on a heat spreader; the peak depends on the voltage |
| ODrive Pro | 15-58 | 1 | 20 | 100 | — | [$229](https://shop.odriverobotics.com/products/odrive-pro), 2026-12-23 | [2026-12-23](https://docs.odriverobotics.com/v/latest/hardware/pro-datasheet.html) | 20 A in free air, 80 A with a fan; the peak is for 3 s |
| ODrive Micro | 12-24 | 1 | 3.5 | 7 | — | [$89](https://shop.odriverobotics.com/products/odrive-micro), 2026-12-23 | [2026-12-23](https://docs.odriverobotics.com/v/latest/hardware/micro-datasheet.html) | Supply 31 V at the very most |

**To draw a case or a mount**

Measure your own part before you print.

| Model | CAD file |
|---|---|
| ODrive S1 | [Onshape](https://cad.onshape.com/publications/d61684a8cd0c0848f0c660b9/w/9fb04f3e2ffe0be9953745b3/e/a98f0abafcf2c8c0a8ef6451) |
| ODrive Pro | [Onshape](https://cad.onshape.com/publications/8e024cf145f0e7e97234f804/w/9a9f2a4ac68a3942d1ebf4ef/e/576547725f6b08c07c34e6bf) |
| ODrive Micro | [Onshape](https://cad.onshape.com/publications/96e856d2859eb1a3d0c34bcb/w/17dff6bd4845a1c0e7fb787d/e/2e92b6a416c70ff49616c668) |
<!-- models:end -->

## The family

- **S1:** the usual one. It gives its 40 A only on a heat spreader [1]. It was sold out on 2026-12-23 [4].
- **Pro:** the same current in free air, four times as much with a fan [2].
- **Micro:** for small motors, on 24 V at most in normal use [3].
- **3.6, the old one:** two motors on one board, in a 24 V and a 56 V version. No longer made; clones are sold.

[AhaRobot](../../robots/aharobot.md) and the brushless [XLeRobot](../../robots/xlerobot.md) use the old two-motor 3.6 or its copies.

## Using it

- **Encoder:** the S1 can sit behind the motor and read a magnet on the shaft. It also takes Hall sensors and SPI or RS485 encoders, but
  not an RS485 and an SPI encoder together [1].
- **Bus:** CAN at up to 8 Mbit/s [1].
- **Brake resistor:** each S1 needs its own; never share one between two boards [1]. Without one, braking energy goes into the battery.
- **Set up** over USB in the browser or with `odrivetool`: supply limits first, then motor and encoder calibration, then the control mode.
- **Emergency stop:** cut the motor supply with a contactor. A separate 12 V input keeps the logic, and so the CAN link, alive [1].

## Traps

- **The supply pads have no protection against reversed wires** [1]. Check with a meter before the first power-up.
- **40 A needs metal.** In free air it is 20 A [1]. A closed plastic body has less.
- **It is a component, not a safety device.** Stall stop, limits on a slope and a dead-man timeout are settings that you make and test.
- **Often sold out.** Check the stock before you design around it.

## Alternatives

- [ZLTECH ZLAC8015D](zltech-zlac8015d.md): two wheels from one box, with an emergency-stop input, if you take ZLTECH's motors.
- [Damiao DM-J](../motors/damiao-dm-j.md): motor, gears and driver in one, with nothing to tune, for joints.
- [mjbots moteus](mjbots-moteus.md): smaller and lighter, for the joints of legs and arms, on CAN-FD.
- [VESC](vesc.md): from electric skateboards, for wheels that run fast.

## Sources

1. [ODrive docs: S1 datasheet](https://docs.odriverobotics.com/v/latest/hardware/s1-datasheet.html), accessed 2026-12-23
2. [ODrive docs: Pro datasheet](https://docs.odriverobotics.com/v/latest/hardware/pro-datasheet.html), accessed 2026-12-23
3. [ODrive docs: Micro datasheet](https://docs.odriverobotics.com/v/latest/hardware/micro-datasheet.html), accessed 2026-12-23
4. [ODrive shop: S1](https://shop.odriverobotics.com/products/odrive-s1), accessed 2026-12-23
