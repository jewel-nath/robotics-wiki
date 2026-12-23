---
type: part
name: ODrive motor controllers (S1, Pro, Micro)
summary: A credit-card-sized controller that turns one bare brushless motor into a servo, 12 to 48 V and 40 A with a heat spreader, with CAN, USB and a magnet encoder on the board, for $149; the way to use a hoverboard wheel or a motor nobody sells as a joint.
tags: [odrive, odrive-s1, odrive-pro, odrive-micro, foc, bldc, motor-controller, can, usb, hoverboard, brake-resistor]
category: driver
subcategory: bldc-driver
maker: ODrive Robotics
model: S1
specs: {supply_v: "12-50.5", current_a: "20 in free air, 40 on a heat spreader, up to 80 peak", channels: 1, can: "up to 8 Mbit/s", mounting: "on the motor, over a magnet, or beside it"}
interfaces: [can, usb, uart, step-dir, rs485-encoder, spi-encoder, hall]
cost: {usd: 149, qty: 1, as_of: 2026-12-23, source: "https://shop.odriverobotics.com/products/odrive-s1"}
where_to_buy:
  - {seller: ODrive, url: "https://shop.odriverobotics.com/products/odrive-s1", as_of: 2026-12-23}
datasheet: "https://docs.odriverobotics.com/v/latest/hardware/s1-datasheet.html"
alternatives: [zltech-zlac8015d, damiao-dm-j, dc-motor-driver]
evidence: researched
last_verified: 2026-12-23
---

# ODrive motor controllers (S1, Pro, Micro)

A driver for one brushless motor, in three sizes; the S1 is the usual one. It measures the motor, runs it smoothly at any speed and takes position, speed or torque commands over
CAN or USB [1]. You need it when you have a bare motor: a hoverboard wheel, a drone motor for a joint, a wheel with its own encoder.

## The family

| Figure | S1 | Pro | Micro | 3.6 (old) |
|---|---|---|---|---|
| Supply | 12 to 48 V, 50.5 V at most [1] | 15 to 58 V [2] | 12 to 24 V, 31 V at most [3] | 24 or 56 V version |
| Current | 20 A free, 40 A on a heat spreader, 40 to 80 A peak by voltage [1] | 20 A free, 80 A with a fan, 100 A for 3 s [2] | 3.5 A, 7 A peak [3] | two motors on one board |
| Price, 2026-12-23 | $149, sold out that day [4] | $229 [5] | $89 [6] | no longer made; clones are sold |

[AhaRobot](../../robots/aharobot.md) and the brushless [XLeRobot](../../robots/xlerobot.md) use the old two-motor 3.6 or its copies.

## Using it

- **Encoder:** the S1 can sit behind the motor and read a magnet on the shaft. It also takes Hall sensors and SPI or RS485 encoders, but
  not an RS485 and an SPI encoder together [1].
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
- [Damiao DM-J](../actuators/damiao-dm-j.md): motor, gears and driver in one, with nothing to tune, for joints.
- mjbots moteus (10 to 54 V by model, CAN FD) and VESC (from electric skateboards) do the same job; [Upkie](../../robots/upkie.md) and
  [F1TENTH](../../robots/f1tenth.md) use them.

## Sources

1. [ODrive docs: S1 datasheet](https://docs.odriverobotics.com/v/latest/hardware/s1-datasheet.html), accessed 2026-12-23
2. [ODrive docs: Pro datasheet](https://docs.odriverobotics.com/v/latest/hardware/pro-datasheet.html), accessed 2026-12-23
3. [ODrive docs: Micro datasheet](https://docs.odriverobotics.com/v/latest/hardware/micro-datasheet.html), accessed 2026-12-23
4. [ODrive shop: S1](https://shop.odriverobotics.com/products/odrive-s1), accessed 2026-12-23
5. [ODrive shop: Pro](https://shop.odriverobotics.com/products/odrive-pro), accessed 2026-12-23
6. [ODrive shop: Micro](https://shop.odriverobotics.com/products/odrive-micro), accessed 2026-12-23
