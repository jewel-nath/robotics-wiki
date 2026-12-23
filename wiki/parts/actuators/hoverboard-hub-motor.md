---
type: part
name: Hoverboard hub motor
summary: The 6.5 inch brushless wheel of a hoverboard, new for about $30 in China or free from a broken board; strong enough for a 50 kg robot, but sold with no torque figure and with only 90 counts a turn from its Hall sensors.
tags: [hoverboard, hub-motor, brushless, hall-sensor, 6.5-inch, odrive, foc, mobile-base, second-hand]
category: actuator
subcategory: hub-motor
maker: many
model: 6.5 inch hoverboard wheel
specs: {rated_torque_nm: "not published", voltage_v: "36 in a hoverboard, runs on 24", wheel_diameter_in: 6.5, pole_pairs: 15, hall_counts: 90, speed_constant_rpm_per_v: "about 16"}
interfaces: [hall]
cost: {usd: , qty: 1, as_of: 2026-11-05, source: "https://aharobot.readthedocs.io/en/latest/get_parts.html"}
where_to_buy: []
datasheet:
alternatives: [zltech-zllg65, waveshare-ddsm115]
evidence: researched
last_verified: 2026-12-23
---

# Hoverboard hub motor

The cheapest strong wheel there is. Two of them carry [AhaRobot](../../robots/aharobot.md), 51 kg, and the brushless version of
[XLeRobot](../../robots/xlerobot.md) is built on them. Take them when money is short and you like to tune a motor controller.

## Specs

| Spec | Value | Source |
|---|---|---|
| Motor | 30 magnets, so 15 pole pairs; high resistance and inductance for its size | [1] |
| Speed constant | about 16 rpm per volt, so about 0.52 N·m per amp | [1] |
| Sensors | three Hall sensors, 90 counts a turn | [1] |
| Wheel | 6.5 inches with a solid tyre, five thin wires and three thick ones | [1] |
| Price | ¥218 each, about $30, in AhaRobot's parts list | [2] |
| Rated torque | nobody publishes it | |

From that constant, 10 A gives about 5 N·m (computed), near a [ZLTECH ZLLG65](zltech-zllg65.md). How long it can hold that without
overheating is not published.

## Two ways to drive it

1. **An ODrive.** Its guide has every setting for this motor [1]. Put a 22 nF capacitor from each Hall wire to ground, or noise makes the
   wheel jerk [1]. Newer boards such as the [ODrive S1](../drivers/odrive-s1.md) can read a magnet encoder instead.
2. **The hoverboard's own board with free firmware.** hoverboard-firmware-hack-FOC runs both wheels with smooth field-oriented control
   and takes speed, voltage or torque commands over a serial wire [3]. It costs nothing if you have the board. Its licence is GPL-3.0,
   and flashing needs an ST-Link.

## Traps

- **It jerks at a crawl.** With 90 counts a turn on a 6.5 inch wheel, one count is 5.8 mm of floor (computed). Slow driving needs a
  better encoder, and so does odometry.
- **Not every board can be flashed.** The firmware is for single boards with an STM32F103 or GD32F103 chip, not for the split ones [3].
- **Two "same" motors can differ.** Buy or salvage a pair from one board, and measure the speed constant with the drill test the guide
  describes [1].
- **No brake and no stop input.** The safety functions of a base are yours to write.

## Alternatives

- [ZLTECH ZLLG65](zltech-zllg65.md): published torque, an encoder and a driver with an emergency-stop input, for about $110 a wheel.
- [Waveshare DDSM115](waveshare-ddsm115.md): no tuning at all, for robots up to 10 kg.
- Compared in [Choose a base and its motors](../../guides/choose-a-base-and-its-motors.md).

## Sources

1. [ODrive 0.5.6 docs: hoverboard motor guide](https://docs.odriverobotics.com/v/0.5.6/hoverboard.html), accessed 2026-12-23
2. [AhaRobot docs: parts list](https://aharobot.readthedocs.io/en/latest/get_parts.html), accessed 2026-11-05
3. [hoverboard-firmware-hack-FOC README](https://github.com/EFeru/hoverboard-firmware-hack-FOC), accessed 2026-12-23
