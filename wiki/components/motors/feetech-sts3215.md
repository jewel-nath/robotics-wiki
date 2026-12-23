---
type: part
name: Feetech STS3215
summary: Feetech's 55 g serial-bus servo with a 360° magnetic encoder, 2.9 N·m stall and 1.0 N·m rated torque in its 12 V version; the joint motor of most low-cost open arms, chained on one three-wire bus, with the stronger STS3250 in the same size.
tags: [feetech, sts3215, sts3250, sts3095, st-3215-c018, serial-bus-servo, smart-servo, ttl, half-duplex, lerobot, so-101]
category: actuator
subcategory: serial-bus-servo
maker: Feetech
model: STS3215
specs: {stall_torque_nm: 2.94, rated_torque_nm: 0.98, speed_rpm: 45, voltage_v: "4-14 (12 V version)", stall_current_a: 2.7, mass_g: 55, size_mm: "45.2 x 24.7 x 35", encoder_counts: 4096, baud: "38400 to 1000000", ids: "0-253"}
interfaces: [ttl-bus]
cost: {usd: 16.99, qty: 1, as_of: 2026-12-23, source: "https://www.waveshare.com/st3215-servo.htm"}
where_to_buy:
  - {seller: Waveshare, url: "https://www.waveshare.com/st3215-servo.htm", as_of: 2026-12-23}
datasheet: "https://www.feetechrc.com/525603.html"
alternatives: [robotis-dynamixel-x, damiao-dm-j, pwm-servo]
evidence: researched
last_verified: 2026-12-23
---

# Feetech STS3215

A smart servo: motor, steel gears, driver and a 12-bit absolute encoder in one 55 g case [1]. Many of them share one
three-wire bus, and each reports its position, speed, load, voltage and current. It suits arms that lift up to about half a
kilogram, and the wheels of light robots.

## Specs

Feetech sells one case in several strengths. Order by the full code, because "STS3215" alone does not say which one you get.

| Figure | STS3215, 12 V (ST-3215-C018) | STS3215, 7.4 V | STS3250 (ST-3250-C001) |
|---|---|---|---|
| Stall torque | 2.94 N·m, 30 kg·cm [1] | 1.91 N·m, 19.5 kg·cm at 7.4 V [2]; 1.62 N·m at 6 V [3] | 4.90 N·m, 50 kg·cm [4] |
| Rated torque | 0.98 N·m, 10 kg·cm [1] | not given | 1.57 N·m, 16 kg·cm [4] |
| Speed, no load | 45 rpm [2] | 52 rpm [2] | 75 rpm (0.133 s for 60°) [4] |
| Stall current | 2.7 A [1] | 2.5 A [2] | 4.2 A [4] |
| Supply | 4 to 14 V [1]; Waveshare says 6 to 12.6 V [2] | 4 to 7.4 V [2] | 6 to 12 V [4] |
| Mass, case, motor | 55 g, plastic, iron core [1] | not given | 74.5 g, aluminium, coreless [4] |

All have 4,096 counts a turn, no end stop, and a bus speed of 38,400 baud to 1 Mbaud [1][4]. Waveshare sells the STS3215 from
$16.99 to $21.99 [2]; the SO-101's parts list has the 7.4 V one at $13.89 each [3].

## Using it

- **Wiring:** one half-duplex serial wire, power and ground, from servo to servo. A PC needs a bus adapter, about $11 [3].
- **Give each servo its own number first.** They all leave the factory as ID 1, so connect one at a time while you set it [5].
- **Modes:** a position within one turn (0 to 4095, middle 2047), steps over many turns, and continuous speed for a wheel [1][5].
- **Gears for a leader arm:** the 7.4 V version comes with 1/345, 1/191 and 1/147 gears. The SO-101's leader mixes them, so that a
  hand can move it [3].
- **Software:** [LeRobot](../../robot-learning/frameworks/lerobot.md) drives it directly.

**What it holds.** Plan with the rated torque, a third of stall. 0.98 N·m holds 0.25 kg at 0.4 m (computed), and the arm's own weight
counts. [Choose a low-cost arm](../../guides/choose-a-low-cost-arm.md) has a table for whole arms.

## Traps

- **The supply collapses when several joints work.** Six stalled servos ask for 16 A (computed). One team watched
  [XLeRobot's](../../robots/xlerobot.md) servo supply fall from 12.2 V to 0.3 V. Feed each arm from its own supply, and give the
  computer another one.
- **A 7.4 V servo on a 12 V supply** is over its range [2]. Label the plugs when a leader and a follower stand side by side.
- **Wheels turn slowly.** At 45 rpm a 100 mm wheel does 0.24 m/s with no load (computed). For more, see
  [Choose a base and its motors](../../guides/choose-a-base-and-its-motors.md).
- **Play in the gears adds up along an arm.** [AhaRobot](../../robots/aharobot.md) puts two servos against each other in every joint
  to take it out.
- **No brake.** The arm sinks when the power goes.

## Alternatives

- [Dynamixel X](robotis-dynamixel-x.md): torque control on most models and better documents, from $27 for a small plastic one to $310 for one
  that is stronger than this.
- [Damiao DM-J](damiao-dm-j.md): the next step up, for joints that need more than about 2 N·m all day.
- [Hobby PWM servo](pwm-servo.md): cheaper, but it reports nothing.
- Compared in [Choose a joint motor](../../guides/choose-a-joint-motor.md).

## Sources

1. [Feetech: ST-3215-C018, 12 V 30 kg·cm servo](https://www.feetechrc.com/525603.html), accessed 2026-12-23
2. [Waveshare: ST3215 servo, both versions](https://www.waveshare.com/st3215-servo.htm), accessed 2026-12-23
3. [SO-ARM100 README: parts lists and notes on the servo versions](https://github.com/TheRobotStudio/SO-ARM100), accessed 2026-12-23
4. [Feetech: ST-3250-C001, 12 V 50 kg·cm servo](https://www.feetechrc.com/562636.html), accessed 2026-12-23
5. [Waveshare wiki: ST3215 servo](https://www.waveshare.com/wiki/ST3215_Servo), accessed 2026-12-23
